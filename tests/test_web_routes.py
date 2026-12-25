import datetime
import json
import os
import builtins
from types import SimpleNamespace
import unittest
from unittest import mock

import web

from tests.test_support import TEST_DATA_DIR  # noqa: F401 - initializes isolation
from ospy import i18n  # noqa: F401 - installs gettext
from ospy import helpers
from ospy import server
from ospy import sensors as sensors_module
from ospy import webpages
from ospy.weather import weather
from ospy.helpers import template_globals
from ospy.urls import urls


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE_ROOT = os.path.join(ROOT, "ospy", "templates")


class FakeSession(dict):
    def __getattr__(self, name):
        try:
            return self[name]
        except KeyError as error:
            raise AttributeError(name) from error

    def __setattr__(self, name, value):
        self[name] = value

    def regenerate_id(self):
        return None

    def kill(self):
        self["_killed"] = True


class WebRouteIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original_session = server.session
        cls.original_base_render = webpages.WebPage.base_render
        cls.original_core_render = webpages.WebPage.core_render
        cls.session = FakeSession()
        server.session = cls.session

        render_globals = template_globals()
        render_globals.update({
            "get_cpu_temp": lambda unused_unit=None: 42,
            "get_cpu_usage": lambda: 5,
            "get_external_ip": lambda: "198.51.100.10",
            "get_ip": lambda: "192.0.2.10",
            "uptime": lambda: "1 day",
        })
        base_render = web.template.render(
            TEMPLATE_ROOT, globals=render_globals, cache=False
        ).base
        webpages.WebPage.base_render = base_render
        webpages.WebPage.core_render = web.template.render(
            TEMPLATE_ROOT, globals=render_globals, cache=False, base=base_render
        )
        cls.app = web.application(urls, {})

    @classmethod
    def tearDownClass(cls):
        webpages.WebPage.base_render = cls.original_base_render
        webpages.WebPage.core_render = cls.original_core_render
        server.session = cls.original_session

    def setUp(self):
        self.session.clear()
        self.session.update({
            "validated": True,
            "pages": [],
            "category": "admin",
            "visitor": "Test administrator",
            "ip": "192.0.2.10",
            "csrf_token": "test-csrf-token",
        })

    def test_balance_api_reports_and_logs_serialization_failure(self):
        with mock.patch.object(
                webpages.stations, "get", side_effect=RuntimeError("changed during iteration")
        ), mock.patch.object(webpages.logging, "error") as log_error:
            response = self.app.request("/balance.json")

        self.assertEqual(response.status, "500 Internal Server Error")
        self.assertEqual(response.headers["Content-Type"], "application/json")
        self.assertEqual(
            json.loads(response.data.decode("utf-8")),
            {"error": builtins._(
                "Could not load water balance data. Please try again.")},
        )
        log_error.assert_called_once()

    def test_all_home_pages_show_balance_request_errors(self):
        for template_name in ("home_admin.html", "home_user.html", "home_public.html"):
            with self.subTest(template=template_name):
                with open(
                        os.path.join(TEMPLATE_ROOT, template_name),
                        "r", encoding="utf-8"
                ) as template_file:
                    source = template_file.read()
                self.assertIn("function load_balance_graph()", source)
                self.assertIn("#graph-error", source)
                self.assertIn(".fail(function(xhr)", source)

    def test_restore_invalidates_session_before_server_shutdown(self):
        upload = SimpleNamespace(
            filename="backup.zip",
            file=SimpleNamespace(read=lambda unused_size=-1: b"backup"),
        )
        handler = object.__new__(webpages.upload_page)
        handler.core_render = SimpleNamespace(
            notice=lambda unused_path, message: message,
            options=lambda unused_error: unused_error,
        )
        restore_options = SimpleNamespace(
            run_logEV=False,
            save_now=mock.Mock(),
            suspend_writes=mock.Mock(return_value=True),
        )
        restore_stations = SimpleNamespace(clear=mock.Mock())

        def assert_session_invalidated():
            self.assertTrue(self.session.get("_killed"))

        with mock.patch.object(webpages.web, "input", return_value=SimpleNamespace(uploadfile=upload)), \
                mock.patch.object(webpages.os.path, "exists", return_value=False), \
                mock.patch("builtins.open", mock.mock_open()), \
                mock.patch.object(webpages, "read_limited_upload", return_value=b"backup"), \
                mock.patch.object(webpages.system_backup, "stage_restore", return_value=("staging", {"legacy": False})), \
                mock.patch.object(webpages.system_backup, "create_system_backup", return_value="safety.zip"), \
                mock.patch.object(webpages.system_backup, "apply_staged_restore") as apply_restore, \
                mock.patch.object(webpages, "options", restore_options), \
                mock.patch.object(webpages, "report_restarted"), \
                mock.patch.object(webpages, "stations", restore_stations), \
                mock.patch.object(server, "stop", side_effect=assert_session_invalidated), \
                mock.patch.object(webpages, "restart"):
            result = handler.POST()

        self.assertTrue(self.session.get("_killed"))
        restore_options.suspend_writes.assert_called_once_with()
        apply_restore.assert_called_once_with("staging")
        self.assertIsInstance(result, str)

    def test_main_admin_pages_render_through_routes(self):
        paths_and_markers = {
            "/": b"<!doctype html>",
            "/programs": b"<!doctype html>",
            "/program/new": b'id="calendar_controls"',
            "/runonce": b"<!doctype html>",
            "/log": b"<!doctype html>",
            "/options": b"<!doctype html>",
            "/stations": b"<!doctype html>",
            "/help": b"<!doctype html>",
            "/diagnostics": b"<!doctype html>",
            "/users": b"<!doctype html>",
            "/user/new": b"<!doctype html>",
        }

        for path, marker in paths_and_markers.items():
            with self.subTest(path=path):
                response = self.app.request(path)
                self.assertEqual(response.status, "200 OK")
                self.assertIn(marker, response.data)

    def test_passwordless_options_explain_first_password_setup(self):
        original_no_password = webpages.options.no_password
        webpages.options._values["no_password"] = True
        try:
            response = self.app.request("/options")
        finally:
            webpages.options._values["no_password"] = original_no_password

        self.assertEqual(response.status, "200 OK")
        self.assertIn(
            builtins._(
                "Set an administrator password to disable passwordless access."
            ).encode("utf-8"),
            response.data,
        )
        self.assertNotIn(b'name="old_password"', response.data)

    def test_passwordless_setup_sets_password_and_disables_anonymous_access(self):
        original_values = {
            key: webpages.options._values.get(key)
            for key in ("no_password", "password_hash", "password_salt", "first_installation")
        }
        webpages.options._values["no_password"] = True
        webpages.options._values["first_installation"] = False
        try:
            response = self.app.request(
                "/options?csrf=test-csrf-token",
                method="POST",
                data={
                    "csrf": "test-csrf-token",
                    "new_password": "a-new-password",
                    "check_password": "a-new-password",
                },
            )
        finally:
            webpages.options._values.update(original_values)

        self.assertEqual(response.status, "303 See Other")
        self.assertTrue(response.headers["Location"].endswith("/login"))
        self.assertFalse(webpages.options.no_password)
        self.assertTrue(self.session.get("_killed"))

    def test_main_administrator_two_factor_page_renders(self):
        self.session['visitor'] = webpages.options.admin_user
        response = self.app.request('/twofactor')

        self.assertEqual(response.status, '200 OK')
        self.assertIn(b'class="panel twoFactorPanel"', response.data)
        self.assertIn(webpages.options.admin_user.encode('utf-8'), response.data)

    def test_program_editor_includes_hover_help_for_all_rule_groups(self):
        response = self.app.request('/program/new')

        self.assertEqual(response.status, '200 OK')
        self.assertIn(b'var programHelpItems = [', response.data)
        self.assertIn(b'input[name=\'sun_offset_minutes\']', response.data)
        self.assertIn(b'button.calendarMonth', response.data)
        self.assertIn(b'textarea[name=\'excluded_periods\']', response.data)
        self.assertIn(b'jQuery("#advanced_controls").attr("title"', response.data)
        self.assertIn(b'class="programStationOption"', response.data)

    def test_additional_user_two_factor_page_uses_own_account(self):
        account = webpages.users.create_users()
        account.name = 'route-operator'
        account.category = '1'
        account.two_factor_method = 'none'
        webpages.users.add_users(account)
        try:
            self.session['visitor'] = account.name
            self.session['category'] = 'user'
            response = self.app.request('/twofactor')
        finally:
            index = next(
                item.index for item in webpages.users.get()
                if item.name == 'route-operator'
            )
            webpages.users.remove_users(index)

        self.assertEqual(response.status, '200 OK')
        self.assertIn(b'route-operator', response.data)
        self.assertIn(b'class="panel twoFactorPanel"', response.data)

    def test_users_page_labels_legacy_numeric_public_role(self):
        account = webpages.users.create_users()
        account.name = 'legacy-public'
        account.category = 0
        account.two_factor_method = 'none'
        webpages.users.add_users(account)
        try:
            response = self.app.request('/users')
        finally:
            index = next(
                item.index for item in webpages.users.get()
                if item.name == 'legacy-public'
            )
            webpages.users.remove_users(index)

        self.assertEqual(response.status, '200 OK')
        self.assertIn(b'legacy-public', response.data)
        self.assertIn(b'userBadgeRole0', response.data)
        self.assertNotIn(b'Unknown', response.data)

    def test_mcp_help_article_and_pdf_render_without_template_evaluation(self):
        index = next(index for index, entry in enumerate(webpages.get_help_files())
                     if len(entry) > 2 and entry[2].replace('\\', '/').endswith('/MCP_Server.md'))
        for query in ('id', 'pdf'):
            with self.subTest(query=query):
                response = self.app.request('/help?{}={}'.format(query, index))
                self.assertEqual(response.status, '200 OK')
                self.assertIn(b'connecting AI clients', response.data)
                self.assertIn(b'$http_authorization', response.data)

    def test_help_pdf_renders_only_the_selected_article(self):
        with mock.patch.object(
                webpages, 'get_help_file',
                return_value='<h1>Selected article</h1>'):
            response = self.app.request('/help?pdf=1')

        self.assertEqual(response.status, '200 OK')
        self.assertIn(b'id="helpPrintDocument"', response.data)
        self.assertIn(b'Selected article', response.data)
        self.assertNotIn(b'id="help_menu"', response.data)

    def test_run_once_audit_lists_selected_station_names_not_their_count(self):
        first = SimpleNamespace(index=0, name="01. Front lawn")
        ninth = SimpleNamespace(index=8, name="09. Hand hose")
        test_stations = mock.Mock()
        test_stations.enabled_stations.return_value = [first, ninth]
        handler = object.__new__(webpages.runonce_page)

        with mock.patch.object(
                webpages.web, "input",
                return_value={"mm0": "0", "ss0": "0", "mm8": "0", "ss8": "19"}), \
                mock.patch.object(webpages, "stations", test_stations), \
                mock.patch.object(webpages.run_once, "set") as set_run_once, \
                mock.patch.object(webpages, "report_program_toggle"), \
                mock.patch.object(webpages.logEV, "save_events_log") as save_event, \
                mock.patch.object(
                    webpages.web, "seeother", side_effect=RuntimeError("redirect")
                ):
            with self.assertRaisesRegex(RuntimeError, "redirect"):
                handler.POST()

        set_run_once.assert_called_once_with({0: 0, 8: 19})
        message = save_event.call_args.args[1]
        self.assertIn("09. Hand hose", message)
        self.assertNotIn("for 1 stations", message)

    def test_weather_provider_selector_and_cached_forecast_render(self):
        options_response = self.app.request("/options")
        self.assertEqual(options_response.status, "200 OK")
        self.assertIn(b"name='weather_provider'", options_response.data)
        self.assertIn(b"value='open_meteo'", options_response.data)
        self.assertIn(b"value='chmi'", options_response.data)
        self.assertIn(b"value='stormglass'", options_response.data)

        original = {
            key: webpages.options._values[key]
            for key in (
                "use_weather", "weather_status", "weather_lat", "weather_lon",
                "weather_location_mode", "location", "weather_country_code",
                "weather_region",
            )
        }
        webpages.options._values.update({
            "use_weather": True,
            "weather_status": 1,
            "weather_lat": "50.0",
            "weather_lon": "14.0",
            "weather_location_mode": "coordinates",
            "location": "Test location",
            "weather_country_code": "CZ",
            "weather_region": "Plzeňský kraj",
        })
        forecast = {
            "cards": [{
                "time": "15:00",
                "temperature": "22.0 °C",
                "precipitation": "0.2 mm · 30%",
                "icon": "partly-cloudy",
                "description": "Partly cloudy",
            }],
            "provider": "Open-Meteo automatic model",
            "provider_url": "https://open-meteo.com/",
            "updated": "2026-07-21 14:00",
        }
        try:
            with mock.patch.object(weather, "get_home_forecast", return_value=forecast):
                home_response = self.app.request("/")
        finally:
            webpages.options._values.update(original)

        self.assertEqual(home_response.status, "200 OK")
        self.assertIn(b'class="weatherForecast"', home_response.data)
        self.assertIn(b"/static/images/weather/partly-cloudy.svg", home_response.data)
        self.assertIn(b'width="42" height="42"', home_response.data)
        self.assertIn(b"/theme.css?v=", home_response.data)
        self.assertIn(b"Open-Meteo automatic model", home_response.data)
        self.assertIn(b"CZ", home_response.data)
        self.assertIn("Plzeňský kraj".encode("utf-8"), home_response.data)

    def test_log_json_includes_localized_blocked_reasons(self):
        start = datetime.datetime(2027, 1, 1, 8, 0)
        for reason in ("service_outage", "disabled scheduler"):
            with self.subTest(reason=reason):
                interval = {
                    "program": 0,
                    "program_name": "Garden",
                    "active": None,
                    "manual": False,
                    "cut_off": 0,
                    "blocked": reason,
                    "station": 0,
                    "start": start,
                    "end": start + datetime.timedelta(minutes=30),
                }

                result = webpages.api_log_json._convert(None, interval)

                self.assertEqual(reason, result["blocked"])
                self.assertEqual(
                    webpages.scheduler.blocked_reason_text(reason),
                    result["blocked_text"],
                )
                self.assertNotEqual(reason, result["blocked_text"])
                self.assertEqual(
                    _('Blocked') + ': ' + result["blocked_text"],
                    result["blocked_label"],
                )

    def test_settings_storage_mode_selector_renders_safe_profiles(self):
        verification = webpages.options._sqlite_mirror_verification
        original = dict(verification)
        verification["primary_readiness"] = {"state": "blocked"}
        try:
            response = self.app.request("/options")
        finally:
            verification.clear()
            verification.update(original)

        self.assertEqual(response.status, "200 OK")
        self.assertIn(b"name='settings_storage_mode'", response.data)
        self.assertIn(b"value='compatible'", response.data)
        self.assertIn(b"value='verification'", response.data)
        self.assertIn(b"value='sqlite_primary'", response.data)
        self.assertIn(
            b"value='sqlite_primary' disabled='disabled'", response.data
        )
        self.assertIn(b"value='custom'", response.data)

    def test_sqlite_primary_transition_creates_backup_saves_and_restarts(self):
        calls = []
        transition_options = SimpleNamespace(
            settings_storage_mode="verification",
            location="",
            weather_location_mode="search",
            apply_settings_storage_mode=lambda mode: calls.append(("mode", mode)),
            save_now=lambda: calls.append(("save", None)) or True,
            _sqlite_primary_marker_enabled=lambda: True,
        )
        handler = object.__new__(webpages.options_page)
        handler.core_render = SimpleNamespace(
            notice=lambda path, message: (path, message),
        )

        def create_backup(reason):
            calls.append(("backup", reason))
            return "C:/backup/safety.zip"

        with mock.patch.object(webpages.web, "input", return_value={
                "settings_storage_mode": "sqlite_primary",
            }), \
                mock.patch.object(webpages, "options", transition_options), \
                mock.patch.object(webpages, "save_to_options"), \
                mock.patch.object(webpages.system_backup, "create_system_backup", side_effect=create_backup), \
                mock.patch.object(webpages.logEV, "save_events_log"), \
                mock.patch.object(webpages, "report_restarted"), \
                mock.patch.object(webpages, "restart") as restart:
            result = handler.POST()

        self.assertEqual([
            ("backup", "before settings storage transition"),
            ("mode", "sqlite_primary"),
            ("save", None),
        ], calls)
        restart.assert_called_once_with(wait=3)
        self.assertEqual("/", result[0])

    def test_rejected_sqlite_primary_transition_keeps_ospy_running(self):
        modes = []

        def apply_mode(mode):
            modes.append(mode)
            if mode == "sqlite_primary":
                raise ValueError("not ready")

        transition_options = SimpleNamespace(
            settings_storage_mode="verification",
            location="",
            weather_location_mode="search",
            apply_settings_storage_mode=apply_mode,
            save_now=mock.Mock(return_value=True),
            _sqlite_primary_marker_enabled=lambda: False,
        )
        handler = object.__new__(webpages.options_page)
        handler.core_render = SimpleNamespace(
            notice=lambda path, message: (path, message),
        )

        with mock.patch.object(webpages.web, "input", return_value={
                "settings_storage_mode": "sqlite_primary",
            }), \
                mock.patch.object(webpages, "options", transition_options), \
                mock.patch.object(webpages, "save_to_options"), \
                mock.patch.object(webpages.system_backup, "create_system_backup", return_value="safety.zip"), \
                mock.patch.object(webpages, "restart") as restart:
            result = handler.POST()

        self.assertEqual(["sqlite_primary", "verification"], modes)
        restart.assert_not_called()
        self.assertEqual("/options", result[0])
        self.assertIn("not ready", result[1])

    def test_invalid_sqlite_primary_marker_can_fall_back_to_compatible_mode(self):
        calls = []
        transition_options = SimpleNamespace(
            settings_storage_mode="sqlite_primary",
            location="",
            weather_location_mode="search",
            apply_settings_storage_mode=lambda mode: calls.append(("mode", mode)),
            save_now=lambda: calls.append(("save", None)) or True,
            _sqlite_primary_marker_enabled=lambda: False,
        )
        handler = object.__new__(webpages.options_page)
        handler.core_render = SimpleNamespace(
            notice=lambda path, message: (path, message),
        )

        with mock.patch.object(webpages.web, "input", return_value={
                "settings_storage_mode": "compatible",
            }), \
                mock.patch.object(webpages, "options", transition_options), \
                mock.patch.object(webpages, "save_to_options"), \
                mock.patch.object(
                    webpages.system_backup, "create_system_backup",
                    side_effect=lambda reason: calls.append(("backup", reason)) or "safety.zip",
                ), \
                mock.patch.object(webpages.logEV, "save_events_log") as event_log, \
                mock.patch.object(webpages, "report_restarted"), \
                mock.patch.object(webpages, "restart") as restart:
            result = handler.POST()

        self.assertEqual([
            ("mode", "compatible"),
            ("save", None),
            ("backup", "after invalid SQLite-primary fallback"),
        ], calls)
        event_log.assert_called_once()
        restart.assert_called_once_with(wait=3)
        self.assertEqual("/", result[0])
        self.assertEqual(
            builtins._('The settings storage mode was changed safely. OSPy is restarting.'),
            result[1],
        )

    def test_invalid_sqlite_primary_fallback_is_not_rolled_back_when_backup_fails(self):
        calls = []
        transition_options = SimpleNamespace(
            settings_storage_mode="sqlite_primary",
            location="",
            weather_location_mode="search",
            apply_settings_storage_mode=lambda mode: calls.append(("mode", mode)),
            save_now=lambda: calls.append(("save", None)) or True,
            _sqlite_primary_marker_enabled=lambda: False,
        )
        handler = object.__new__(webpages.options_page)
        handler.core_render = SimpleNamespace(
            notice=lambda path, message: (path, message),
        )

        with mock.patch.object(webpages.web, "input", return_value={
                "settings_storage_mode": "compatible",
            }), \
                mock.patch.object(webpages, "options", transition_options), \
                mock.patch.object(webpages, "save_to_options"), \
                mock.patch.object(
                    webpages.system_backup, "create_system_backup",
                    side_effect=OSError("backup disk unavailable"),
                ), \
                mock.patch.object(webpages.log, "error") as log_error, \
                mock.patch.object(webpages.logEV, "save_events_log") as event_log, \
                mock.patch.object(webpages, "report_restarted"), \
                mock.patch.object(webpages, "restart") as restart:
            result = handler.POST()

        self.assertEqual([
            ("mode", "compatible"),
            ("save", None),
        ], calls)
        log_error.assert_called_once()
        event_log.assert_called_once()
        restart.assert_called_once_with(wait=3)
        self.assertEqual("/", result[0])
        self.assertEqual(
            builtins._('The settings storage mode was changed safely. OSPy is restarting.'),
            result[1],
        )

    def test_sensors_page_renders_numeric_regulation_output(self):
        sensor_collection = SimpleNamespace(get=lambda: [])
        options_type = type(sensors_module.options)
        with mock.patch.object(options_type, "load"), \
                mock.patch.object(options_type, "save"):
            sensor = sensors_module._Sensor(sensor_collection, 0)
        object.__setattr__(sensor, "enabled", True)
        object.__setattr__(sensor, "sens_type", 6)
        object.__setattr__(sensor, "multi_type", 8)
        object.__setattr__(sensor, "reg_output", 0)

        with mock.patch.object(webpages.sensors, "get", return_value=[sensor]):
            response = self.app.request("/sensors")

        self.assertEqual(response.status, "200 OK")
        self.assertIn(b"<!doctype html>", response.data)

    def test_anonymous_user_is_redirected_to_login(self):
        self.session["validated"] = False
        self.session["category"] = "public"

        response = self.app.request("/diagnostics")

        self.assertEqual(response.status, "303 See Other")
        self.assertTrue(response.headers["Location"].endswith("/login"))

    def test_mobile_devices_page_renders_for_admin_and_rejects_user(self):
        response = self.app.request("/mobile_devices")
        self.assertEqual(response.status, "200 OK")
        self.assertIn(b'id="mobile-devices"', response.data)
        self.assertIn(b'name="relay_url"', response.data)

        self.session["category"] = "user"
        response = self.app.request("/mobile_devices")
        self.assertEqual(response.status, "200 OK")
        self.assertNotIn(b'id="mobile-devices"', response.data)

    def test_mobile_diagnostics_page_renders_for_admin_and_rejects_user(self):
        response = self.app.request("/mobile_diagnostics")
        self.assertEqual(response.status, "200 OK")
        self.assertIn(b'id="mobile-diagnostics"', response.data)
        self.assertIn(b'class="mobile-diagnostics-toolbar"', response.data)
        self.assertIn(b'#mobile-diagnostics-records tr', response.data)
        self.assertIn(b'name="history_limit"', response.data)
        self.assertIn(
            builtins._('Mobile application communication log').encode('utf-8'),
            response.data,
        )
        self.assertIn(builtins._('Search').encode('utf-8'), response.data)
        self.assertNotIn(b'id="mobile-diagnostics-copy"', response.data)

        self.session["category"] = "user"
        response = self.app.request("/mobile_diagnostics")
        self.assertEqual(response.status, "200 OK")
        self.assertNotIn(b'id="mobile-diagnostics"', response.data)

    def test_mobile_diagnostics_records_show_localized_severity_and_message(self):
        from api.v1.store import mobile_store

        mobile_store.clear_mobile_diagnostics()
        self.addCleanup(mobile_store.clear_mobile_diagnostics)
        with mock.patch('api.v1.store.web') as store_web:
            store_web.ctx.api_v1_request_id = 'mobile_test-request'
            mobile_store.mobile_diagnostic(
                'error', 'refresh_token_replayed',
                'The refresh token was rejected because it had already been replaced or revoked.',
                device_id='diagnostic-test', device_name='Test device', username='test-user',
            )
        mobile_store.mobile_diagnostic('info', 'other_event', 'Unrelated event')

        response = self.app.request('/mobile_diagnostics?search=mobile_test-request')

        self.assertEqual(response.status, '200 OK')
        self.assertIn(b'id="mobile-diagnostics-records"', response.data)
        self.assertIn(b'<th>X-Request-ID</th>', response.data)
        self.assertIn(b'>mobile_test-request</td>', response.data)
        self.assertNotIn(b'>other_event</strong>', response.data)
        self.assertIn(builtins._('Error').encode('utf-8'), response.data)
        source_message = (
            'The refresh token was rejected because it had already been replaced or revoked.'
        )
        displayed_message = builtins._(source_message).encode('utf-8')
        self.assertIn(displayed_message, response.data)
        if displayed_message != source_message.encode('utf-8'):
            self.assertNotIn(source_message.encode('utf-8'), response.data)

    def test_mobile_diagnostics_post_requires_csrf_before_handler(self):
        with mock.patch.object(helpers, "print_report"):
            response = self.app.request(
                "/mobile_diagnostics", method="POST", data={"action": "clear"},
            )

        self.assertEqual(response.status, "403 Forbidden")

    def test_mobile_device_times_are_local_and_human_readable(self):
        with mock.patch.object(webpages.options, "lang", "cs_CZ"), \
                mock.patch.object(webpages.options, "time_format", True):
            value = webpages._format_mobile_datetime(
                "2026-11-19T12:40:58.872605+00:00"
            )

        self.assertRegex(value, r"^\d{2}\. \d{2}\. 2026 \d{2}:40:58$")
        self.assertNotIn("T", value)
        self.assertNotIn("+00:00", value)
        self.assertNotIn("872605", value)

    def test_mobile_device_cleanup_requires_csrf_before_handler(self):
        with mock.patch.object(helpers, "print_report"):
            response = self.app.request(
                "/mobile_devices", method="POST",
                data={"action": "delete_all_revoked"},
            )

        self.assertEqual(response.status, "403 Forbidden")

    def test_login_page_renders_for_anonymous_user(self):
        self.session["validated"] = False
        self.session["category"] = "public"

        with mock.patch.object(webpages.autologin, "validate_cookie", return_value=None):
            response = self.app.request("/login")

        self.assertEqual(response.status, "200 OK")
        self.assertIn(b'id="password"', response.data)

    def test_non_admin_cannot_read_diagnostics_api(self):
        self.session["category"] = "user"

        for path in (
                "/system_health.json", "/security_health.json",
                "/diagnostics_incidents.json"):
            with self.subTest(path=path):
                response = self.app.request(path)
                self.assertEqual(response.status, "403 Forbidden")

    def test_admin_can_read_diagnostics_api(self):
        payload = {"ok": True, "items": []}
        with mock.patch.object(webpages, "_system_health_data", return_value=payload):
            response = self.app.request("/system_health.json")

        self.assertEqual(response.status, "200 OK")
        self.assertEqual(response.headers["Content-Type"], "application/json")
        self.assertIn("no-store", response.headers["Cache-Control"])
        self.assertIn(b'"ok": true', response.data)

        security_payload = {"items": [], "profiles": [], "status": {}}
        with mock.patch.object(
                webpages, "_security_health_data",
                return_value=security_payload):
            security_response = self.app.request("/security_health.json")

        self.assertEqual(security_response.status, "200 OK")
        self.assertEqual(
            security_response.headers["Content-Type"], "application/json"
        )
        self.assertIn("no-store", security_response.headers["Cache-Control"])
        self.assertIn(b'"profiles": []', security_response.data)

        incident_payload = {"incidents": [], "counts": {"all": 0}}
        with mock.patch.object(
                webpages, "_incident_history_data",
                return_value=incident_payload):
            incident_response = self.app.request("/diagnostics_incidents.json")

        self.assertEqual(incident_response.status, "200 OK")
        self.assertEqual(
            incident_response.headers["Content-Type"], "application/json"
        )
        self.assertIn("no-store", incident_response.headers["Cache-Control"])
        self.assertIn(b'"incidents": []', incident_response.data)

    def test_diagnostics_api_errors_stay_json_responses(self):
        endpoints = (
            ("/diagnostics.json", "_diagnostics_data"),
            ("/system_health.json", "_system_health_data"),
            ("/security_health.json", "_security_health_data"),
            ("/diagnostics_incidents.json", "_incident_history_data"),
        )

        for path, collector in endpoints:
            with self.subTest(path=path), \
                    mock.patch.object(webpages, collector, side_effect=RuntimeError("test")), \
                    mock.patch.object(webpages.log, "error"):
                response = self.app.request(path)

            payload = json.loads(response.data.decode("utf-8"))
            self.assertEqual(response.status, "200 OK")
            self.assertEqual(response.headers["Content-Type"], "application/json")
            self.assertIn("no-store", response.headers["Cache-Control"])
            self.assertFalse(payload["ok"])
            self.assertTrue(payload["error"])

    def test_unknown_plugin_history_returns_empty_json_history(self):
        response = self.app.request(
            "/diagnostics_history.json?plugin=missing_plugin&range=invalid"
        )

        payload = json.loads(response.data.decode("utf-8"))
        self.assertEqual(response.status, "200 OK")
        self.assertIn("no-store", response.headers["Cache-Control"])
        self.assertEqual(payload["plugin"], "missing_plugin")
        self.assertEqual(payload["history"], [])

    def test_plugin_management_and_install_pages_render_without_network(self):
        repository_plugin = {
            "name": "Test plug-in",
            "version": "1.0.0",
            "read_me": "",
            "compatibility": {
                "compatible": True,
                "status": "ok",
                "summary": "Compatible.",
                "errors": [],
                "warnings": [],
                "permissions": [],
            },
        }
        with mock.patch.object(webpages.plugins, "available", return_value=[]), \
                mock.patch.object(webpages.plugins, "REPOS", ["test-repository"]), \
                mock.patch.object(
                    webpages.plugins.checker, "sync_installed_statuses"
                ) as blocking_sync, \
                mock.patch.object(webpages.plugins.checker, "update"), \
                mock.patch.object(
                    webpages.plugins.checker,
                    "get_repo_contents",
                    return_value={"test_plugin": repository_plugin},
                ):
            manage_response = self.app.request("/plugins_manage")
            install_response = self.app.request("/plugins_install")

        self.assertEqual(manage_response.status, "200 OK")
        self.assertIn(b'id="pluginRefreshButton"', manage_response.data)
        self.assertIn(b'id="pluginUpdateSummary"', manage_response.data)
        self.assertIn(
            b'name="action" value="approve_all_permissions"',
            manage_response.data,
        )
        self.assertIn(
            b'name="action" value="update_all"', manage_response.data
        )
        self.assertIn(b"initialRepositoryLoaded", manage_response.data)
        blocking_sync.assert_not_called()
        self.assertIn(b'id="updateWarningClose"', manage_response.data)
        self.assertIn(b'event.target === this', manage_response.data)
        self.assertIn(b'name="channel"', manage_response.data)
        self.assertIn(b'value="master"', manage_response.data)
        self.assertIn(b'value="beta"', manage_response.data)
        self.assertEqual(install_response.status, "200 OK")
        self.assertIn(b"test_plugin", install_response.data)

    def test_plugin_manager_bulk_actions_use_safe_helpers(self):
        original_status = webpages.options.plugin_status
        webpages.options.plugin_status = {}
        try:
            with mock.patch.object(
                webpages.plugins, "approve_all_plugin_permissions",
                return_value=["first_plugin"],
            ) as approve_all:
                approval_response = self.app.request(
                    "/plugins_manage",
                    method="POST",
                    data={
                        "action": "approve_all_permissions",
                        "csrf": self.session["csrf_token"],
                    },
                )

            update_result = {
                "installed": ["first_plugin"],
                "blocked": {},
                "warnings": {},
                "permissions_approved": [],
            }
            with mock.patch.object(
                webpages.plugins.checker, "install_available_updates",
                return_value=update_result,
            ) as update_all, mock.patch.object(
                webpages.plugins, "plugin_repositories",
                return_value=["test-repository"],
            ):
                update_response = self.app.request(
                    "/plugins_manage",
                    method="POST",
                    data={
                        "action": "update_all",
                        "csrf": self.session["csrf_token"],
                    },
                )
        finally:
            webpages.options.plugin_status = original_status

        self.assertEqual(approval_response.status, "303 See Other")
        approve_all.assert_called_once()
        self.assertEqual(update_response.status, "200 OK")
        update_all.assert_called_once_with(
            approve_permissions=True,
            approved_by="Test administrator",
        )

    def test_plugin_update_api_queues_background_refresh(self):
        original = webpages.options.use_plugin_update
        webpages.options.use_plugin_update = True
        try:
            with mock.patch.object(
                    webpages.plugins, "available", return_value=[]), \
                    mock.patch.object(
                        webpages.plugins.checker,
                        "cached_available_versions",
                        return_value={},
                    ), mock.patch.object(
                        webpages.plugins.checker,
                        "refresh_status",
                        return_value={
                            "checking": False,
                            "queued": False,
                            "generation": 4,
                            "last_success": 100,
                            "last_error": "",
                        },
                    ), mock.patch.object(
                        webpages.plugins.checker, "update"
                    ) as queue_refresh:
                response = self.app.request(
                    "/plugins_updates.json",
                    method="POST",
                    data={"csrf": self.session["csrf_token"]},
                )
        finally:
            webpages.options.use_plugin_update = original

        self.assertEqual(response.status, "200 OK")
        payload = json.loads(response.data.decode("utf-8"))
        self.assertTrue(payload["enabled"])
        self.assertEqual(payload["generation"], 4)
        queue_refresh.assert_called_once_with()

    def test_admin_can_select_beta_plugin_update_channel(self):
        original_channel = webpages.options.plugin_update_channel
        try:
            webpages.options.plugin_update_channel = "master"
            with mock.patch.object(
                webpages.plugins.checker, "clear_repository_cache"
            ) as clear_cache, mock.patch.object(
                webpages.plugins.checker, "update"
            ) as wake_checker:
                response = self.app.request(
                    "/plugins_manage",
                    method="POST",
                    data={
                        "action": "update_channel",
                        "channel": "beta",
                        "csrf": self.session["csrf_token"],
                    },
                )

            self.assertEqual(response.status, "303 See Other")
            self.assertEqual(webpages.options.plugin_update_channel, "beta")
            clear_cache.assert_called_once_with()
            wake_checker.assert_called_once_with()
        finally:
            webpages.options.plugin_update_channel = original_channel

    def test_admin_post_without_csrf_is_rejected_before_handler(self):
        with mock.patch.object(helpers, "print_report"):
            response = self.app.request(
                "/diagnostics", method="POST", data={"action": "restart"}
            )

        self.assertEqual(response.status, "403 Forbidden")

    def test_admin_post_with_csrf_reaches_handler(self):
        response = self.app.request(
            "/diagnostics",
            method="POST",
            data={
                "action": "restart",
                "plugin": "missing_plugin",
                "csrf": self.session["csrf_token"],
            },
        )

        self.assertEqual(response.status, "200 OK")
        self.assertEqual(response.headers["Content-Type"], "application/json")
        self.assertIn(b'"ok": false', response.data)

    def test_non_admin_cannot_restart_plugin(self):
        self.session["category"] = "user"

        with mock.patch.object(webpages.plugins, "reload_plugin") as reload_plugin:
            response = self.app.request(
                "/diagnostics",
                method="POST",
                data={
                    "action": "restart",
                    "plugin": "test_plugin",
                    "csrf": self.session["csrf_token"],
                },
            )

        self.assertEqual(response.status, "403 Forbidden")
        reload_plugin.assert_not_called()

    def test_stop_all_immediately_clears_stations_and_master_relay(self):
        test_options = mock.Mock(manual_mode=True)
        test_stations = mock.MagicMock()
        test_stations.count.return_value = 1
        test_outputs = SimpleNamespace(relay_output=True)

        with mock.patch.multiple(
                webpages,
                options=test_options,
                stations=test_stations,
                outputs=test_outputs,
        ), mock.patch.object(webpages.log, "finish_run") as finish_run, \
                mock.patch.object(webpages.logEV, "save_events_log"):
            response = self.app.request(
                "/action?stop_all=&csrf={}".format(
                    self.session["csrf_token"]
                )
            )

        self.assertEqual(response.status, "303 See Other")
        finish_run.assert_called_once_with(None)
        test_stations.clear.assert_called_once_with()
        self.assertFalse(test_outputs.relay_output)

    def test_passwordless_home_action_accepts_post_with_csrf(self):
        test_options = mock.Mock(manual_mode=True, no_password=True)
        test_stations = mock.MagicMock()
        test_stations.count.return_value = 1
        test_outputs = SimpleNamespace(relay_output=True)

        with mock.patch.multiple(
                webpages,
                options=test_options,
                stations=test_stations,
                outputs=test_outputs,
        ), mock.patch.object(webpages.log, "finish_run") as finish_run, \
                mock.patch.object(webpages.logEV, "save_events_log"):
            response = self.app.request(
                "/action",
                method="POST",
                data={"stop_all": "", "csrf": self.session["csrf_token"]},
            )

        self.assertEqual(response.status, "303 See Other")
        finish_run.assert_called_once_with(None)
        test_stations.clear.assert_called_once_with()
        self.assertFalse(test_outputs.relay_output)

    def test_stop_all_clears_automatic_run_state(self):
        test_options = mock.Mock(manual_mode=False, scheduler_enabled=True)
        test_stations = mock.MagicMock()
        test_stations.count.return_value = 1
        test_programs = SimpleNamespace(run_now_program="active")
        test_run_once = mock.Mock()

        with mock.patch.multiple(
                webpages,
                options=test_options,
                stations=test_stations,
                outputs=SimpleNamespace(relay_output=True),
                programs=test_programs,
                run_once=test_run_once,
        ), mock.patch.object(webpages.log, "finish_run"), \
                mock.patch.object(webpages.logEV, "save_events_log"):
            response = self.app.request(
                "/action?stop_all=&csrf={}".format(
                    self.session["csrf_token"]
                )
            )

        self.assertEqual(response.status, "303 See Other")
        self.assertFalse(test_options.scheduler_enabled)
        self.assertIsNone(test_programs.run_now_program)
        test_run_once.clear.assert_called_once_with()

    def test_disabled_station_cannot_be_started_from_home(self):
        station = SimpleNamespace(
            enabled=False,
            is_master=False,
            is_master_two=False,
            is_master_by_program=False,
        )
        test_stations = mock.MagicMock()
        test_stations.count.return_value = 1
        test_stations.get.return_value = station

        with mock.patch.multiple(
                webpages,
                options=mock.Mock(manual_mode=True),
                stations=test_stations,
        ), mock.patch.object(webpages.log, "start_run") as start_run, \
                mock.patch.object(webpages.logEV, "save_events_log"):
            response = self.app.request(
                "/action?sid=1&set_to=1&csrf={}".format(
                    self.session["csrf_token"]
                )
            )

        self.assertEqual(response.status, "303 See Other")
        start_run.assert_not_called()
        test_stations.activate.assert_not_called()


if __name__ == "__main__":
    unittest.main()
