"""OSPy lifecycle, UI and model integration for the optional MCP plugin."""
from contextlib import ExitStack, contextmanager
import importlib.util
import os
from pathlib import Path
import unittest
from unittest.mock import patch

from tests.test_support import TEST_DATA_DIR
from ospy import i18n  # noqa: F401
from ospy.options import options
from ospy import server
import plugins


class MCPPluginIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        roots = [Path(p) for p in os.environ.get('OSPY_PLUGIN_ROOTS', '').split(os.pathsep) if p]
        cls.root = next((p for p in roots if (p / 'mcp_server' / 'plugin.json').exists()), None)
        if cls.root is None or importlib.util.find_spec('mcp') is None:
            raise unittest.SkipTest('Configure OSPY_PLUGIN_ROOTS and install MCP dependencies')
        cls.saved_enabled = list(options.enabled_plugins)
        cls.stack = ExitStack()
        cls.stack.enter_context(patch.object(plugins, '__file__', str(cls.root / '__init__.py')))
        cls.stack.enter_context(patch.object(plugins, '__path__', list(plugins.__path__) + [str(cls.root)]))
        cls.stack.enter_context(patch.object(plugins, 'plugin_dir',
            lambda module=None: str(cls.root / (module or '').removeprefix('plugins.'))))
        cls.stack.enter_context(patch.object(plugins, 'plugin_data_dir',
            lambda module=None: os.path.join(TEST_DATA_DIR, 'mcp-integration-data')))
        cls.stack.enter_context(patch.object(plugins, 'plugin_docs_dir',
            lambda module=None: os.path.join(TEST_DATA_DIR, 'mcp-integration-docs')))
        options.enabled_plugins = cls.saved_enabled + ['mcp_server']
        plugins.approve_plugin_permissions('mcp_server')
        if not plugins.start_plugin('mcp_server'):
            cls.stack.close()
            options.enabled_plugins = cls.saved_enabled
            raise AssertionError('MCP plugin failed its standard startup checks')
        cls.m = plugins.get('mcp_server')

    @classmethod
    def tearDownClass(cls):
        try:
            plugins.stop_plugin('mcp_server')
            options.enabled_plugins = cls.saved_enabled
        finally:
            cls.stack.close()

    def setUp(self):
        self.m.stop()
        self.m.plugin_options['enabled'] = False
        self.m.plugin_options['use_footer'] = True

    def test_native_reads_and_versions(self):
        tools = self.m.tools()
        self.assertEqual(len(tools.entries), 18)
        for name in ('status', 'stations', 'programs', 'sensors', 'settings', 'plugins', 'system', 'logs', 'diagnostics'):
            with self.subTest(tool=name):
                result = tools.execute('ospy__' + name, {}, lambda p: True)
                self.assertIsInstance(result, (dict, list))
        system = tools.execute('ospy__system', {}, lambda p: True)
        self.assertTrue(system['safe_run_once'])
        self.assertEqual(system['plugin'], self.m.VERSION)

    def test_credentials_live_under_the_configured_core_data_directory(self):
        expected = Path(TEST_DATA_DIR) / 'mcp/mcp.sqlite3'
        self.assertEqual(Path(self.m.store().path), expected)

    def test_safe_station_request_and_duration_limit_without_hardware(self):
        from ospy.stations import stations
        from ospy.runonce import run_once
        from ospy.inputs import inputs
        from ospy.options import rain_blocks
        station = next(s for s in stations.get() if not s.is_master and not s.is_master_two and not s.is_master_by_program)
        previous = {k: getattr(options, k) for k in ('scheduler_enabled', 'manual_mode')}
        enabled = station.enabled
        try:
            station.enabled = True
            options.scheduler_enabled = True
            options.manual_mode = False
            run_once.clear()
            tools = self.m.tools()
            with patch.object(inputs, 'rain_sensed', return_value=False), patch.object(rain_blocks, 'seconds_left', return_value=0):
                result = tools.execute('ospy__station_start', {'station': station.index, 'seconds': 10}, lambda p: True)
                self.assertEqual(result['status'], 'queued')
                self.assertTrue(run_once.respect_safety)
                self.assertEqual(run_once._station_seconds[station.index], 10)
                with self.assertRaises(ValueError):
                    tools.execute('ospy__station_start', {'station': station.index, 'seconds': 601}, lambda p: True)
                run_once.clear()
                options.scheduler_enabled = False
                with self.assertRaisesRegex(ValueError, 'safety_block'):
                    tools.execute('ospy__station_start', {'station': station.index, 'seconds': 10}, lambda p: True)
        finally:
            run_once.clear()
            station.enabled = enabled
            for key, value in previous.items():
                setattr(options, key, value)

    def test_reject_invalid_settings_before_mutation(self):
        tools = self.m.tools()
        original = options.name
        with self.assertRaises(ValueError):
            tools.execute('ospy__settings_update', {'changes': {'name': 'changed', 'admin_password': 'secret'}}, lambda p: True)
        self.assertEqual(options.name, original)

    def test_program_edit_uses_validated_candidate_and_persists(self):
        from ospy.programs import programs
        candidate = programs.create_program()
        programs.add_program(candidate)
        try:
            index = candidate.index
            with patch.object(type(options), 'save', autospec=True) as save:
                self.m.tools().execute('ospy__program_update',
                    {'program': index, 'changes': {'enabled': False}}, lambda p: True)
                self.assertFalse(candidate.enabled)
                save.assert_called_with(options, candidate, index)
            with self.assertRaises(ValueError):
                self.m.tools().execute('ospy__program_update',
                    {'program': index, 'changes': {'name': 'bad', 'unknown': 1}}, lambda p: True)
            self.assertNotEqual(candidate.name, 'bad')
        finally:
            programs.remove_program(candidate.index)

    def test_redaction_and_rendering_escape_client_names(self):
        import web
        from ospy.helpers import template_globals
        cid = self.m.store().create('<script>alert(1)</script>')
        client = next(c for c in self.m.store().clients(True) if c['id'] == cid)
        try:
            sanitized = self.m.sanitize({'token': client['token'], 'message': 'Bearer ' + client['token']})
            self.assertNotIn(client['token'], str(sanitized))
            with patch.object(server, 'session', {'category': 'admin', 'csrf_token': 'test-csrf'}):
                template = web.template.Template((self.root / 'mcp_server/templates/mcp_server.html').read_text(encoding='utf-8'), filename='mcp_server.html', globals=template_globals())
                rendered = str(template(self.m.plugin_options, [client], self.m.store().history(), self.m.health(), '', ['mcp'], '1.0.0'))
                self.assertNotIn('<script>alert(1)</script>', rendered)
                self.assertIn('&lt;script&gt;', rendered)
                self.assertIn('test-csrf', rendered)
                help_template = web.template.Template((self.root / 'mcp_server/templates/mcp_server_help.html').read_text(encoding='utf-8'), filename='mcp_server_help.html', globals=template_globals())
                self.assertIn('bearer_token_env_var', str(help_template()))
        finally:
            self.m.store().update(cid, 'delete')

    def test_admin_only_and_csrf_checks(self):
        import web
        web.ctx.headers = []
        with patch.object(self.m.ProtectedPage, '__init__', return_value=None), patch.object(web, 'header'):
            with patch.object(server, 'session', {'category': 'user'}):
                with self.assertRaises(web.forbidden):
                    self.m.AdminPage()
            with patch.object(server, 'session', {'category': 'admin'}):
                page = self.m.settings_page()
        with patch.object(web, 'input', return_value=web.storage(action='create', name='bad')), patch.object(self.m, 'verify_csrf', side_effect=web.forbidden()):
            with self.assertRaises(web.forbidden):
                page.POST()

    def test_discovery_replaces_owner_and_hides_stopped_plugin(self):
        from types import SimpleNamespace
        def hook(register):
            register('status', 'Read monitor state', lambda: {'ok': True},
                     {'type': 'object', 'properties': {}})
        owner = SimpleNamespace(mcp_register=hook)
        with patch.object(plugins, 'running', return_value=['monitor']), patch.object(plugins, 'get', return_value=owner):
            self.m.discover()
            self.assertIn('monitor__status', self.m.tools().entries)
            self.assertTrue(self.m.owner_active('monitor'))
        with patch.object(plugins, 'running', return_value=[]):
            self.assertFalse(self.m.owner_active('monitor'))
            self.m.discover()
            self.assertNotIn('monitor__status', self.m.tools().entries)

    def test_dependency_install_is_fixed_and_never_uses_shell(self):
        from unittest.mock import Mock
        process = Mock(returncode=0)
        process.poll.return_value = 0
        with patch.object(self.m.dependencies.subprocess, 'Popen', return_value=process) as popen, patch.object(self.m, 'missing_dependencies', return_value=[]):
            self.m.install_dependencies()
            self.m._installer.join(2)
            self.assertFalse(self.m._installer.is_alive())
            command = popen.call_args.args[0]
            self.assertEqual(command[1:4], ['-m', 'pip', 'install'])
            self.assertEqual(tuple(command[-len(self.m.REQUIREMENTS):]), self.m.REQUIREMENTS)
            self.assertNotIn('shell', popen.call_args.kwargs)

    def test_footer_status_has_standard_settings_button_and_no_duplicates(self):
        import json
        from ospy import webpages
        with patch.object(webpages, 'pluginFtr', []), patch.object(options, 'show_plugin_data', True):
            self.m.plugin_options['use_footer'] = True
            self.m.report('running')
            self.m.report('installed')
            entries = [e for e in webpages.pluginFtr if e.get('plugin') == 'mcp_server']
            self.assertEqual(len(entries), 1)
            self.assertEqual(entries[0]['button'], 'mcp_server/settings')
            self.assertEqual(entries[0]['val'], self.m.state_text('installed'))
            import web
            web.ctx.headers = []
            api = webpages.api_plugin_data.__new__(webpages.api_plugin_data)
            data = json.loads(api.GET())
            self.assertEqual(data['fdata'][0]['button'], 'mcp_server/settings')

    def test_footer_hidden_state_survives_reports_and_disabled_start(self):
        from ospy import webpages
        other = {'plugin': 'another_monitor', 'label': 'Other', 'val': 'OK'}
        with patch.object(webpages, 'pluginFtr', [other]):
            self.m.plugin_options['use_footer'] = True
            self.m.report('running')
            self.assertEqual(len(webpages.pluginFtr), 2)
            self.m.plugin_options['use_footer'] = False
            self.m.start()
            self.assertEqual(webpages.pluginFtr, [other])
            self.m.report('installed')
            self.assertEqual(webpages.pluginFtr, [other])
            self.m.plugin_options['use_footer'] = True
            self.m.start()
            entries = [e for e in webpages.pluginFtr if e.get('plugin') == 'mcp_server']
            self.assertEqual(len(entries), 1)
            self.assertEqual(entries[0]['val'], self.m.state_text('installed'))

    def test_footer_only_save_keeps_listener_and_updates_home_immediately(self):
        from urllib.parse import urlencode
        from ospy import webpages
        from types import SimpleNamespace
        worker = SimpleNamespace()
        original_enabled = self.m.plugin_options['enabled']
        try:
            self.m.plugin_options['enabled'] = True
            self.m.plugin_options['use_footer'] = True
            with patch.object(webpages, 'pluginFtr', []), patch.object(self.m, '_worker', worker), \
                    patch.object(self.m, 'stop') as stop, patch.object(self.m, 'start') as start:
                self.m.report('running')
                with self.route_app() as (app, session):
                    for visible in (False, True, False):
                        settings = dict(self.m.plugin_options, action='save', csrf='route-csrf', enabled='on')
                        if visible:
                            settings['use_footer'] = 'on'
                        else:
                            settings.pop('use_footer', None)
                        response = app.request('/plugins/mcp_server/settings', method='POST', data=urlencode(settings))
                        self.assert_settings_redirect(response)
                        self.assertEqual(self.m.plugin_options['use_footer'], visible)
                        self.assertEqual(bool(webpages.pluginFtr), visible)
                        self.assertIs(self.m._worker, worker)
                        self.assertEqual(self.m._state, 'running')
                        self.assertEqual(options[self.m.plugin_options._plugin]['use_footer'], visible)
                stop.assert_not_called()
                start.assert_not_called()
        finally:
            self.m.plugin_options['enabled'] = original_enabled

    def test_footer_visibility_persists_through_standard_plugin_restart(self):
        from urllib.parse import urlencode
        from ospy import webpages
        with patch.object(webpages, 'pluginFtr', []):
            self.m.plugin_options['use_footer'] = True
            with self.route_app() as (app, session):
                settings = dict(self.m.plugin_options, action='save', csrf='route-csrf')
                settings.pop('enabled', None)
                settings.pop('use_footer', None)
                self.assert_settings_redirect(app.request('/plugins/mcp_server/settings',
                    method='POST', data=urlencode(settings)))
                rendered = app.request('/plugins/mcp_server/settings').data.decode('utf-8')
                self.assertIn('name="use_footer"', rendered)
                self.assertIn('id="mcpUseFooter"', rendered)
                self.assertNotIn('name="use_footer" aria-label="' + _('Show in footer') + '" checked', rendered)
            self.assertFalse(self.m.plugin_options['use_footer'])
            self.assertTrue(self.m.plugin_options._defaults['use_footer'])
            plugins.stop_plugin('mcp_server')
            self.assertFalse(webpages.pluginFtr)
            self.assertTrue(plugins.start_plugin('mcp_server'))
            self.__class__.m = plugins.get('mcp_server')
            self.assertFalse(self.m.plugin_options['use_footer'])
            self.assertFalse(webpages.pluginFtr)


    @contextmanager
    def route_app(self):
        import web
        from ospy.helpers import template_globals
        from tests.test_web_routes import FakeSession
        session = FakeSession(validated=True, pages=[], category='admin',
                              visitor='MCP test administrator', ip='192.0.2.10', csrf_token='route-csrf')
        renderer = web.template.render(str(self.root / 'mcp_server/templates'),
                                       globals=template_globals(), cache=False)
        with ExitStack() as stack:
            stack.enter_context(patch.object(server, 'session', session))
            for page in (self.m.settings_page, self.m.status_json, self.m.install_json, self.m.help_page):
                stack.enter_context(patch.object(page, 'plugin_render', renderer, create=True))
            app = web.application(('/plugins', plugins.get_app()), {})
            yield app, session

    def assert_settings_redirect(self, response):
        from urllib.parse import urlsplit
        self.assertEqual(response.status, '303 See Other')
        self.assertEqual(urlsplit(response.headers['Location']).path, '/plugins/mcp_server/settings')

    def test_client_actions_redirect_to_the_mounted_settings_page_once(self):
        from urllib.parse import urlencode
        url = '/plugins/mcp_server/settings'
        name = 'Mounted redirect regression client'
        identifier = None
        try:
            with self.route_app() as (app, session):
                response = app.request(url, method='POST', data=urlencode({
                    'action': 'create', 'name': name, 'read': 'on', 'csrf': 'route-csrf'}))
                self.assert_settings_redirect(response)
                identifier = next(c['id'] for c in self.m.store().clients() if c['name'] == name)
                rendered = app.request(url)
                self.assertEqual(rendered.status, '200 OK')
                self.assertIn(name.encode(), rendered.data)
                self.assertNotIn(b'Plugin version:', rendered.data)
                self.assertNotIn(b'OSPy:', rendered.data)
                for action in ('permissions', 'rotate', 'revoke', 'delete'):
                    with self.subTest(action=action):
                        response = app.request(url, method='POST', data=urlencode({
                            'action': action, 'client': identifier, 'read': 'on', 'csrf': 'route-csrf'}))
                        self.assert_settings_redirect(response)
                identifier = None
        finally:
            if identifier is not None:
                self.m.store().update(identifier, 'delete')

    def test_save_and_non_javascript_install_stay_on_settings(self):
        from urllib.parse import urlencode
        with self.route_app() as (app, session):
            settings = dict(self.m.plugin_options, action='save', csrf='route-csrf')
            settings.pop('enabled', None)
            self.assert_settings_redirect(app.request('/plugins/mcp_server/settings',
                method='POST', data=urlencode(settings)))
            with patch.object(self.m, 'install_dependencies') as install:
                response = app.request('/plugins/mcp_server/settings', method='POST',
                    data='action=install&csrf=route-csrf')
                self.assert_settings_redirect(response)
                install.assert_called_once()

    def test_ajax_install_returns_progress_without_redirect_and_requires_csrf(self):
        import json
        with self.route_app() as (app, session), patch.object(self.m, 'install_dependencies') as install:
            response = app.request('/plugins/mcp_server/install.json', method='POST',
                                   data='action=install&csrf=route-csrf')
            self.assertEqual(response.status, '202 Accepted')
            self.assertNotIn('Location', response.headers)
            self.assertIn('installation', json.loads(response.data))
            install.assert_called_once()
            install.reset_mock()
            response = app.request('/plugins/mcp_server/install.json', method='POST',
                                   data='action=install&csrf=wrong')
            self.assertEqual(response.status, '403 Forbidden')
            install.assert_not_called()

    def test_status_progress_redacts_client_tokens_and_index_credentials(self):
        import json
        identifier = self.m.store().create('Progress redaction test')
        client = next(c for c in self.m.store().clients(True) if c['id'] == identifier)
        previous = self.m._installer
        try:
            installer = self.m.DependencyInstaller(self.m.runtime, self.m.REQUIREMENTS,
                lambda: [], lambda state: None, redact=self.m.sanitize)
            installer._append('https://index-user:index-password@example.org/simple?token=index-secret ' + client['token'])
            self.m._installer = installer
            with self.route_app() as (app, session):
                response = app.request('/plugins/mcp_server/status.json')
            self.assertEqual(response.status, '200 OK')
            payload = response.data.decode('utf-8')
            self.assertIn('installation', json.loads(payload))
            for secret in ('index-password', 'index-secret', client['token']):
                self.assertNotIn(secret, payload)
            self.assertEqual(response.headers['Cache-Control'], 'no-store')
        finally:
            self.m._installer = previous
            self.m.store().update(identifier, 'delete')



if __name__ == '__main__':
    unittest.main()
