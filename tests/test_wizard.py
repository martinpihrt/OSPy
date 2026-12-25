import builtins
import copy
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest import mock

from tests.test_support import TEST_DATA_DIR  # noqa: F401 - isolate before stateful imports
from ospy import i18n  # noqa: F401
from ospy import wizard, webpages, server, options as options_module, remote_access
from ospy.helpers import template_globals
from ospy.urls import urls
from tests.test_web_routes import FakeSession
import plugins
import web

ROOT = Path(__file__).resolve().parents[1]


def empty_state():
    return dict(secured=False, web_port=8080, mcp_port=None, remote_configured=False, domain_configured=False,
                remote_active=False, cloudflare_configured=False, remote_temporary=False, public_url='',
                mcp_installed=False, mcp_loaded=False, mcp_configured=False,
                mcp_enabled=False, mcp_running=False, oauth_enabled=False,
                mcp_endpoint='', shelly_installed=False, shelly_loaded=False,
                shelly_configured=False, shelly_devices=0)


class WizardStateTests(unittest.TestCase):
    def test_inactive_saved_settings_are_detected_without_importing_plugins_or_credentials(self):
        saved = SimpleNamespace(no_password=False, first_installation=False,
            plugin_mcp_server={'enabled': True, 'oauth_resource': 'https://ospy.example/mcp', 'client_secret': 'PRIVATE-MCP'},
            plugin_shelly_cloud_integrator={'sensor_id': ['private-device'], 'auth_key': 'PRIVATE-SHELLY'})
        before = copy.deepcopy(vars(saved))
        with mock.patch.object(options_module, 'options', saved), \
                mock.patch.object(plugins, 'running', return_value=[]), \
                mock.patch.object(plugins, 'get') as load, \
                mock.patch.object(plugins, 'plugin_manifest', return_value={}), \
                mock.patch.object(remote_access, 'get_cloudflare_remote_access', return_value=None), \
                mock.patch.object(remote_access, '_read_cloudflare_managed_url', return_value='https://ospy.example'):
            result = wizard.read_state()
        load.assert_not_called()
        self.assertEqual(before, vars(saved))
        self.assertTrue(result['remote_configured'])
        self.assertFalse(result['remote_active'])
        self.assertTrue(result['mcp_configured'])
        self.assertFalse(result['mcp_running'])
        self.assertTrue(result['shelly_configured'])
        self.assertEqual(result['shelly_devices'], 1)
        self.assertNotIn('PRIVATE', json.dumps(result))
        self.assertNotIn('private-device', json.dumps(result))

    def test_existing_https_endpoint_preserves_non_cloudflare_access(self):
        saved = SimpleNamespace(no_password=False, first_installation=False,
            plugin_mcp_server={'oauth_resource': 'https://ospy.example:8443/mcp'})
        with mock.patch.object(options_module, 'options', saved), \
                mock.patch.object(plugins, 'running', return_value=[]), \
                mock.patch.object(plugins, 'plugin_manifest', return_value={}), \
                mock.patch.object(remote_access, 'get_cloudflare_remote_access', return_value=None), \
                mock.patch.object(remote_access, '_read_cloudflare_managed_url', return_value=''):
            result = wizard.read_state()
        self.assertTrue(result['remote_configured'])
        self.assertEqual(result['public_url'], 'https://ospy.example:8443')
        self.assertFalse(result['remote_active'])

    def test_endpoint_excludes_secrets_and_unsafe_urls(self):
        for value in ('javascript:alert(1)', 'https://user:secret@example.com/mcp',
                      'https://example.com/mcp?token=SECRET', 'https://example.com/#SECRET',
                      'https://example.com:99999', 'https://example.com/other',
                      'https://example.com/<script>', None):
            with self.subTest(value=value):
                self.assertEqual('', wizard._public_endpoint(value))

    def test_session_progress_is_bounded_and_preserves_existing_confirmation(self):
        session = {'wizard_progress': {'evil': {'x': 'existing'}, 'access': {'domain': 'existing', 'bad': 'existing'}}}
        wizard.record_progress(session, 'access', 'domain', 'reviewed')
        self.assertEqual({'domain': 'existing'}, session['wizard_progress']['access'])
        self.assertNotIn('evil', session['wizard_progress'])
        for guide, step, action in [('bad', 'domain', 'existing'), ('access', 'bad', 'existing'), ('access', 'domain', 'reset')]:
            with self.assertRaises(ValueError):
                wizard.record_progress(session, guide, step, action)
        self.assertEqual({}, wizard.progress_for({'wizard_progress': []}))

    def test_screenshot_paths_are_local_and_locale_specific(self):
        self.assertEqual('', wizard.screenshot('../../secret', 'cs_CZ'))
        self.assertEqual('', wizard.screenshot('domain', '../../secret'))
        with mock.patch.object(wizard.Path, 'is_file', return_value=False):
            self.assertEqual('', wizard.screenshot('domain', 'cs_CZ'))
        with mock.patch.object(wizard.Path, 'is_file', return_value=True):
            self.assertEqual('/static/images/wizard/cs_CZ/domain.png', wizard.screenshot('domain', 'cs_CZ'))

    def test_shelly_links_follow_real_plugin_routing(self):
        _, steps = wizard.content()
        self.assertEqual(plugins.plugin_url('shelly_cloud_integrator.sensors_page'), steps['shelly-devices']['link'])
        self.assertEqual(plugins.plugin_url('shelly_cloud_integrator.status_page'), steps['shelly-check']['link'])


class WizardRoutesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.old_session = server.session
        cls.old_base = webpages.WebPage.base_render
        cls.old_render = webpages.WebPage.core_render
        cls.session = FakeSession()
        server.session = cls.session
        globals_ = template_globals()
        globals_.update(get_cloudflare_remote_access=lambda: None,
                        get_ip=lambda: '192.0.2.10', get_external_ip=lambda: '',
                        get_cpu_temp=lambda unused=None: 42, get_cpu_usage=lambda: 5,
                        uptime=lambda: '1 day')
        render = web.template.render(str(ROOT / 'ospy/templates'), globals=globals_, cache=False)
        webpages.WebPage.base_render = render.base
        webpages.WebPage.core_render = web.template.render(str(ROOT / 'ospy/templates'), globals=globals_, cache=False, base=render.base)
        cls.app = web.application(urls, {})

    @classmethod
    def tearDownClass(cls):
        server.session = cls.old_session
        webpages.WebPage.base_render = cls.old_base
        webpages.WebPage.core_render = cls.old_render

    def setUp(self):
        self.session.clear()
        self.session.update(validated=True, pages=[], category='admin', visitor='Test administrator', ip='192.0.2.10', csrf_token='wizard-csrf')
        self.state = empty_state()
        patcher = mock.patch.object(wizard, 'read_state', side_effect=lambda: dict(self.state))
        patcher.start()
        self.addCleanup(patcher.stop)

    def post(self, **changes):
        data = dict(guide='access', step='security', action='reviewed', csrf='wizard-csrf')
        data.update(changes)
        return self.app.request('/wizard', method='POST', data=data)

    def test_home_and_every_step_render_in_the_real_base(self):
        response = self.app.request('/wizard')
        self.assertEqual('200 OK', response.status)
        self.assertEqual('no-store', response.headers['Cache-Control'])
        self.assertLess(response.data.index(b'href="/wizard"'), response.data.index(b'href="/feedback"'))
        for guide, steps in wizard.GUIDES.items():
            for step in steps:
                with self.subTest(guide=guide, step=step):
                    response = self.app.request('/wizard?guide=' + guide + '&step=' + step)
                    self.assertEqual('200 OK', response.status)
                    self.assertIn(b'id="wizardStepTitle"', response.data)
                    self.assertNotIn(b'<img src=""', response.data)

    def test_existing_setup_hides_creation_and_shows_current_values(self):
        self.state.update(remote_configured=True, domain_configured=True, public_url='https://existing.example')
        response = self.app.request('/wizard?guide=access&step=domain')
        self.assertEqual('200 OK', response.status)
        self.assertIn(b'https://existing.example', response.data)
        self.assertIn(builtins._('Existing configuration found').encode(), response.data)
        self.assertNotIn(builtins._('Add your domain to Cloudflare and first copy all existing DNS records, including mail records.').encode(), response.data)
        self.assertNotIn(b'value="existing"', response.data)

    def test_confirmed_external_configuration_is_not_presented_as_automatic_detection(self):
        response = self.post(step='domain', action='existing')
        self.assertEqual('303 See Other', response.status)
        response = self.app.request('/wizard?guide=access&step=domain')
        self.assertIn(builtins._('Confirmed by you').encode(), response.data)
        self.assertFalse(self.state['remote_configured'])
        self.post(step='domain')
        self.assertEqual('existing', self.session['wizard_progress']['access']['domain'])

    def test_review_advances_and_does_not_change_controller_options(self):
        with mock.patch.object(webpages.options, 'save_now') as save:
            response = self.post()
        self.assertEqual('303 See Other', response.status)
        self.assertEqual('reviewed', self.session['wizard_progress']['access']['security'])
        response = self.app.request('/wizard?guide=access')
        self.assertIn(b'name="step" value="domain"', response.data)
        save.assert_not_called()

    def test_post_requires_csrf_and_rejects_unknown_navigation(self):
        self.assertEqual('403 Forbidden', self.post(csrf='wrong').status)
        self.assertNotIn('wizard_progress', self.session)
        self.assertEqual('400 Bad Request', self.post(guide='https://evil.example').status)
        self.assertEqual('404 Not Found', self.app.request('/wizard?guide=access&step=../../secret').status)

    def test_non_administrators_cannot_read_or_change_progress(self):
        for category in ('user', 'guest', 'public'):
            self.session['category'] = category
            self.assertEqual('403 Forbidden', self.app.request('/wizard').status)
            self.assertEqual('403 Forbidden', self.post().status)
        self.assertNotIn('wizard_progress', self.session)

    def test_rendered_state_is_escaped(self):
        self.state['public_url'] = '<script>alert(1)</script>'
        response = self.app.request('/wizard?guide=access&step=domain')
        self.assertNotIn(b'<script>alert(1)</script>', response.data)
        self.assertIn(b'&lt;script&gt;', response.data)

class WizardGalleryTests(unittest.TestCase):
    def test_registered_originals_are_packaged_for_every_language(self):
        from ospy import wizard_screenshots
        for language in wizard_screenshots.LANGUAGES:
            for step, names in wizard_screenshots.STEP_IMAGES.items():
                images = wizard_screenshots.gallery(step, language)
                self.assertEqual(len(names), len(images), (language, step))
                for image in images:
                    path = ROOT / image['src'].lstrip('/')
                    self.assertTrue(path.is_file())
                    self.assertTrue(path.read_bytes().startswith(b'\x89PNG\r\n\x1a\n'))
                    self.assertNotIn('@', path.name)
                    self.assertTrue(image['caption'])

    def test_unknown_gallery_paths_are_rejected_before_filesystem_access(self):
        from ospy import wizard_screenshots
        with mock.patch.object(wizard_screenshots.Path, 'is_file') as probe:
            self.assertEqual([], wizard_screenshots.gallery('../../secret', 'cs_CZ'))
            self.assertEqual([], wizard_screenshots.gallery('domain', '../../secret'))
        probe.assert_not_called()

    def test_locale_override_default_language_and_missing_assets(self):
        from ospy import wizard_screenshots
        with mock.patch.object(wizard_screenshots.Path, 'is_file', return_value=True):
            self.assertTrue(all('/cs_CZ/' in x['src'] for x in wizard_screenshots.gallery('domain', 'cs_CZ')))
        with mock.patch.object(wizard_screenshots.Path, 'is_file', return_value=False):
            self.assertEqual([], wizard_screenshots.gallery('domain', 'cs_CZ'))
        self.assertEqual(wizard_screenshots.gallery('domain', 'en_US'), wizard_screenshots.gallery('domain', 'default'))

    def test_existing_configuration_keeps_reference_examples_collapsed(self):
        template = web.template.render(str(ROOT / 'ospy/templates'), globals=template_globals(), cache=False).wizard
        state = empty_state()
        state['domain_configured'] = True
        model = wizard.view_model({}, 'access', 'domain', state=state, lang='cs_CZ')
        with mock.patch.object(server, 'session', FakeSession(csrf_token='gallery-test')):
            rendered = str(template(model))
        self.assertIn('<details class="wizardExamples">', rendered)
        self.assertNotIn('<details class="wizardExamples" open>', rendered)
        self.assertIn('/static/images/wizard/shared/wedos-nameservers.png', rendered)
        self.assertIn('target="_blank"', rendered)
        self.assertNotIn('src=""', rendered)
