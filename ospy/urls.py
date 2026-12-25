# !/usr/bin/env python
# -*- coding: utf-8 -*-

# urls is used by web.py. When a GET request is received, the corresponding class is executed.

import api
import api.v1
import plugins

urls = [
    '/mcp_authorize', 'ospy.mcp_bridge.consent_page',
    r'/\.well-known/oauth-(authorization-server|protected-resource)/(mcp(?:/oauth)?)', 'ospy.mcp_bridge.metadata_page',
    '/login', 'ospy.webpages.login_page',
    '/twofactor', 'ospy.webpages.twofactor_page',
    '/twofactor_qr', 'ospy.webpages.twofactor_qr_page',
    '/logout', 'ospy.webpages.logout_page',
    '/',  'ospy.webpages.home_page',
    '/action', 'ospy.webpages.action_page',
    '/programs', 'ospy.webpages.programs_page',
    '/program/(new|[0-9]+)', 'ospy.webpages.program_page',
    '/plugins_manage', 'ospy.webpages.plugins_manage_page',
    '/plugins_updates.json', 'ospy.webpages.api_plugin_updates_json',
    '/plugins_install', 'ospy.webpages.plugins_install_page',
    '/runonce', 'ospy.webpages.runonce_page',
    '/log', 'ospy.webpages.log_page',
    '/options', 'ospy.webpages.options_page',
    '/stations', 'ospy.webpages.stations_page',
    '/help', 'ospy.webpages.help_page',
    '/wizard', 'ospy.webpages.wizard_page',
    '/feedback', 'ospy.webpages.feedback_page',
    '/status.json', 'ospy.webpages.api_status_json',
    '/log.json', 'ospy.webpages.api_log_json',
    '/balance.json', 'ospy.webpages.api_balance_json',
    '/api/v1', api.v1.get_app(),
    '/api', api.get_app(),     # Existing API remains available for backwards compatibility.
    '/plugins', plugins.get_app(),
    '/plugindata', 'ospy.webpages.api_plugin_data',
    '/update_status', 'ospy.webpages.api_update_status',
    '/update_footer', 'ospy.webpages.api_update_footer',
    '/update_search', 'ospy.webpages.api_search_sensors',
    '/download', 'ospy.webpages.download_page',
    '/upload', 'ospy.webpages.upload_page',
    '/diagnostics', 'ospy.webpages.diagnostics_page',
    '/diagnostics.json', 'ospy.webpages.api_diagnostics_json',
    '/diagnostics_history.json', 'ospy.webpages.api_diagnostics_history_json',
    '/system_health.json', 'ospy.webpages.api_system_health_json',
    '/security_health.json', 'ospy.webpages.api_security_health_json',
    '/diagnostics_incidents.json', 'ospy.webpages.api_diagnostics_incidents_json',
    '/db_unreachable', 'ospy.webpages.db_unreachable_page',
    '/uploadSSL', 'ospy.webpages.upload_page_SSL',
    '/images', 'ospy.webpages.images_page',
    '/img_edit/(new|[0-9]+)', 'ospy.webpages.image_edit_page',
    '/img_view/(new|[0-9]+)', 'ospy.webpages.image_view_page',
    '/users', 'ospy.webpages.users_page',
    '/user/(new|[0-9]+)', 'ospy.webpages.user_page',
    '/mobile_devices', 'ospy.webpages.mobile_devices_page',
    '/mobile_diagnostics', 'ospy.webpages.mobile_diagnostics_page',
    '/sensors', 'ospy.webpages.sensors_page',
    '/sensor/(new|[0-9]+)', 'ospy.webpages.sensor_page',
    '/firmware', 'ospy.webpages.sensors_firmware',
]
