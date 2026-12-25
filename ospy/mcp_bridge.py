"""Narrow optional discovery/login integration for the installed MCP plugin."""

import json

import web


def active_plugin():
    import plugins

    if "mcp_server" not in plugins.running():
        return None
    plugin = plugins.get("mcp_server")
    if not getattr(plugin, "plugin_options", {}).get("enabled"):
        return None
    provider = getattr(plugin, "get_oauth_provider", lambda: None)()
    return plugin if provider else None


class metadata_page:
    def GET(self, kind, suffix):
        plugin = active_plugin()
        if plugin is None:
            raise web.notfound()
        provider = plugin.get_oauth_provider()
        if kind == "authorization-server" and suffix == "mcp/oauth":
            result = provider.metadata()
        elif kind == "protected-resource" and suffix == "mcp":
            result = provider.resource_metadata()
        else:
            raise web.notfound()
        web.header("Content-Type", "application/json; charset=utf-8")
        web.header("Cache-Control", "no-store")
        return json.dumps(result, allow_nan=False)


def continue_login():
    from ospy.server import session

    if session.get("validated") is not True:
        return
    identifier = session.pop("mcp_oauth_return", None)
    if not identifier:
        return
    plugin = active_plugin()
    if plugin and plugin.get_oauth_provider().store.pending(identifier):
        from urllib.parse import urlencode

        # Never accept a client supplied return URL.
        raise web.seeother(
            "/mcp_authorize" + "?" + urlencode({"request": identifier}), True
        )


class consent_page:
    def GET(self):
        plugin = active_plugin()
        if plugin is None:
            raise web.notfound()
        return plugin.consent_page().GET()

    def POST(self):
        plugin = active_plugin()
        if plugin is None:
            raise web.notfound()
        return plugin.consent_page().POST()
