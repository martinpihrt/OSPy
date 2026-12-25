"""Administrator setup guides. Reading a guide never changes controller settings."""
from pathlib import Path
from urllib.parse import urlsplit


GUIDES = {
    'access': ('security', 'domain', 'tunnel', 'access-check'),
    'chatgpt': ('security', 'mcp', 'routing', 'chatgpt', 'ai-check'),
    'codex': ('security', 'mcp', 'codex', 'ai-check'),
    'shelly': ('shelly-plugin', 'shelly-devices', 'shelly-check'),
}


def _public_endpoint(value):
    """Display only an HTTPS endpoint without credentials, queries or fragments."""
    if not isinstance(value, str) or len(value) > 1024:
        return ''
    try:
        parsed = urlsplit(value)
        if (parsed.scheme != 'https' or not parsed.hostname or parsed.username
                or parsed.password or parsed.query or parsed.fragment
                or parsed.path not in ('', '/', '/mcp') or parsed.port == 0):
            return ''
        if any(c.isspace() or c in '<>"\\' for c in value):
            return ''
        return value.rstrip('/')
    except ValueError:
        return ''


def _saved_plugin(module_id, options, plugins):
    """Inspect persisted settings and already loaded modules; never import a plugin."""
    saved = getattr(options, 'plugin_' + module_id, {})
    if not isinstance(saved, dict):
        saved = {}
    module = None
    if module_id in plugins.running():
        try:
            module = plugins.get(module_id)
        except Exception:
            pass  # Plugin can stop while this request is being rendered.
    settings = getattr(module, 'plugin_options', saved) if module is not None else saved
    if not isinstance(settings, dict):
        settings = saved
    return settings, module, bool(plugins.plugin_manifest(module_id))


def read_state():
    from ospy.options import options
    from ospy import remote_access
    import plugins

    remote = remote_access.get_cloudflare_remote_access()
    # An inactive managed tunnel is still configured and must not be recreated.
    managed_url = remote_access._read_cloudflare_managed_url()
    public_url = _public_endpoint(managed_url or (remote or {}).get('url', ''))
    mcp, mcp_module, mcp_installed = _saved_plugin('mcp_server', options, plugins)
    shelly, shelly_module, shelly_installed = _saved_plugin('shelly_cloud_integrator', options, plugins)
    devices = shelly.get('sensor_id', [])
    device_count = len(devices) if isinstance(devices, list) else 0
    listener_state = getattr(mcp_module, '_state', '') if mcp_module is not None else ''
    worker = getattr(mcp_module, '_worker', None) if mcp_module is not None else None
    thread = getattr(worker, 'thread', None)
    mcp_endpoint = _public_endpoint(mcp.get('oauth_resource', ''))
    if not public_url and mcp_endpoint:
        parsed = urlsplit(mcp_endpoint)
        public_url = '{}://{}'.format(parsed.scheme, parsed.netloc)
    return {
        'secured': not options.no_password and not options.first_installation,
        'web_port': getattr(options, 'web_port', 8080),
        'remote_configured': bool(public_url),
        'domain_configured': bool(public_url) and (remote or {}).get('mode') != 'quick',
        'remote_active': bool(remote),
        'cloudflare_configured': bool(managed_url or remote),
        'remote_temporary': (remote or {}).get('mode') == 'quick',
        'public_url': public_url,
        'mcp_installed': mcp_installed,
        'mcp_loaded': mcp_module is not None,
        'mcp_configured': bool(mcp.get('enabled') or mcp_endpoint or mcp.get('oauth_enabled')),
        'mcp_enabled': mcp.get('enabled') is True,
        'mcp_running': listener_state == 'running' and thread is not None and thread.is_alive(),
        'mcp_port': mcp.get('port') if type(mcp.get('port')) is int and 1 <= mcp['port'] <= 65535 else None,
        'oauth_enabled': mcp.get('oauth_enabled') is True,
        'mcp_endpoint': mcp_endpoint,
        'shelly_installed': shelly_installed,
        'shelly_loaded': shelly_module is not None,
        'shelly_configured': device_count > 0,
        'shelly_devices': device_count,
    }


def content():
    """Translate on each request, after the current user's language is selected."""
    guides = {
        'access': (_('Remote access and domain'), _('Connect OSPy through Cloudflare Tunnel and review DNS at WEDOS or another registrar.')),
        'chatgpt': (_('OSPy in ChatGPT'), _('Connect ChatGPT with OAuth and start by reading OSPy state.')),
        'codex': (_('OSPy in Codex'), _('Connect Codex with an individual token and read current sensor values.')),
        'shelly': (_('Shelly devices'), _('Connect local or cloud Shelly devices and check their readings.')),
    }
    # Instructions are shown only when no existing configuration was detected
    # or explicitly reported by the administrator for this step.
    steps = {
        'security': dict(title=_('Secure OSPy'), instructions=[
            _('Open Options, set your administrator password and finish the first-login setup before enabling remote access.'),
            _('Keep password protection enabled. Account security lets you add two-factor authentication.')],
            check=_('Check that OSPy asks you to sign in in a private browser window.'), link='/options', label=_('Options'), detected='secured'),
        'domain': dict(title=_('Domain and DNS'), instructions=[
            _('Add your domain to Cloudflare and first copy all existing DNS records, including mail records.'),
            _('At WEDOS or your registrar, use the nameservers assigned to this domain by Cloudflare. Review DNSSEC with both providers before changing nameservers; wait until Cloudflare reports the domain active.')],
            check=_('Confirm the domain and existing web and mail services still work. OSPy cannot verify your registrar account.'),
            link='https://kb.vedos.cz/domeny/dns-servery/', label=_('Registrar instructions'), detected='domain_configured'),
        'tunnel': dict(title=_('Cloudflare Tunnel'), instructions=[
            _('Create a managed tunnel in Cloudflare, install its connector on the OSPy computer and publish your chosen hostname to the local OSPy web service.'),
            _('Use the actual OSPy web port from Options. With the default setup on the same computer, the service is http://127.0.0.1:8080. Keep tunnel credentials private.')],
            check=_('Check the connector is connected and your hostname opens OSPy. A temporary Quick Tunnel address is not a permanent domain.'),
            link='https://developers.cloudflare.com/tunnel/get-started/', label=_('Cloudflare instructions'), detected='remote_configured'),
        'access-check': dict(title=_('Check remote access'), instructions=[
            _('Open the public HTTPS address from a different network, sign in and compare the installation name with this OSPy.')],
            check=_('Confirm remote sign-in yourself. A detected local tunnel does not prove public reachability.'), link='/options', label=_('Options'), detected=None),
        'mcp': dict(title=_('Prepare MCP Server'), instructions=[
            _('Install and enable MCP Server in Manage plug-ins. Open its settings, install missing dependencies and create access with read permission first.'),
            _('For ChatGPT enable OAuth and set the canonical public HTTPS address ending in /mcp. For Codex create an individual Bearer token. Copy credentials only into the intended client.')],
            check=_('Check the listener is running. Keep control and configure permissions off until you intentionally need them.'),
            link='/plugins/mcp_server/settings', label=_('MCP Server settings'), detected='mcp_configured'),
        'routing': dict(title=_('Route MCP and OAuth'), instructions=[
            _('Use your existing public HTTPS hostname. Route /mcp and its complete subtree to the MCP listener; keep OSPy login, consent and discovery on the web service.'),
            _('For Cloudflare put the MCP path rule before the general web rule. Use the actual configured ports. Follow the MCP guide for the exact path and proxy configuration.')],
            check=_('Check that unauthenticated MCP access returns 401, discovery returns metadata and OSPy login opens normally. OSPy cannot inspect proxy rules in your Cloudflare account.'),
            link='https://github.com/martinpihrt/OSPy/blob/beta/ospy/docs/MCP_Server.md', label=_('MCP connection guide'), detected=None),
        'chatgpt': dict(title=_('Connect ChatGPT'), instructions=[
            _('Open ChatGPT on the web and add a custom MCP connection with your public HTTPS /mcp address and OAuth. Availability depends on your account and workspace policy.'),
            _('Sign in to this OSPy in the authorization window, review the requested permissions and approve read access. Select the connection in your conversation.')],
            check=_('If this connection already exists, use it and review its permissions instead of creating another one.'),
            link='https://developers.openai.com/api/docs/guides/custom-mcp-server', label=_('ChatGPT connection instructions'), detected=None),
        'codex': dict(title=_('Connect Codex'), instructions=[
            _('Add the OSPy Streamable HTTP endpoint to Codex MCP settings. Store the individual Bearer token in the configured environment variable, not in this guide or a screenshot.'),
            _('Use your existing connection if present. The MCP connection guide contains the exact client configuration.')],
            check=_('Confirm Codex connects to this installation with read access.'),
            link='https://github.com/martinpihrt/OSPy/blob/beta/ospy/docs/MCP_Server.md', label=_('MCP connection guide'), detected=None),
        'ai-check': dict(title=_('Read OSPy with your assistant'), instructions=[
            _('Ask the assistant to read the installation name, irrigation state and sensor values with timestamps. Compare them with OSPy in your browser.')],
            check=_('Confirm values belong to this installation. Missing or stale measurements must remain unavailable; do not test irrigation control as part of this guide.'),
            link='/', label=_('Home'), detected=None),
        'shelly-plugin': dict(title=_('Prepare Shelly integration'), instructions=[
            _('Install and enable Shelly Cloud Integration in Manage plug-ins, then open its device settings. Choose local access or Shelly Cloud for each device.')],
            check=_('Check the integration is enabled. Local access needs a reachable device address; cloud access needs the correct account server and authorization key.'),
            link='/plugins_manage', label=_('Manage plug-ins'), detected='shelly_installed'),
        'shelly-devices': dict(title=_('Add Shelly devices'), instructions=[
            _('In Shelly integration add your device type and local address or cloud device ID. For cloud access obtain the server and authorization key from your Shelly account; keep the key private.')],
            check=_('Check device type and measurement channels. Use existing devices instead of adding duplicates.'),
            link='/plugins/shelly_cloud_integrator/sensors', label=_('Shelly device settings'), detected='shelly_configured'),
        'shelly-check': dict(title=_('Check Shelly readings'), instructions=[
            _('Open the Shelly status page and compare fresh readings with the device. Check units, channel names and availability before using values in automation.')],
            check=_('A saved device is not proof of connectivity. An offline device must not be treated as a current measurement.'),
            link='/plugins/shelly_cloud_integrator/status', label=_('Shelly status'), detected=None),
    }
    return guides, steps


def progress_for(session):
    raw = session.get('wizard_progress', {})
    if not isinstance(raw, dict):
        return {}
    result = {}
    for guide, ids in GUIDES.items():
        entries = raw.get(guide, {})
        if isinstance(entries, dict):
            result[guide] = {key: value for key, value in entries.items()
                             if key in ids and value in ('reviewed', 'existing')}
    return result


def record_progress(session, guide, step, action):
    if guide not in GUIDES or step not in GUIDES[guide] or action not in ('reviewed', 'existing'):
        raise ValueError('Invalid wizard action')
    progress = progress_for(session)
    entries = progress.setdefault(guide, {})
    if entries.get(step) != 'existing' or action == 'existing':
        entries[step] = action
    session['wizard_progress'] = progress


def screenshot(step, lang):
    """Only checked-in, locale-specific screenshots may appear in the guide."""
    if step not in {s for ids in GUIDES.values() for s in ids}:
        return ''
    if lang not in ('en_US', 'cs_CZ', 'sk_SK', 'de_DE', 'pl_PL', 'ru_RU', 'sr_RS'):
        return ''
    relative = 'static/images/wizard/{}/{}.png'.format(lang, step)
    return '/' + relative if (Path(__file__).resolve().parents[1] / relative).is_file() else ''


def view_model(session, guide='', step='', state=None, lang='en_US'):
    from ospy.wizard_screenshots import gallery
    guides, definitions = content()
    state = read_state() if state is None else state
    progress = progress_for(session)
    cards = [dict(id=key, title=value[0], description=value[1],
                  reviewed=len(progress.get(key, {})), total=len(GUIDES[key]))
             for key, value in guides.items()]
    if not guide:
        return dict(cards=cards, guide='', steps=[], current=None, state=state)
    if guide not in GUIDES or (step and step not in GUIDES[guide]):
        raise ValueError('Unknown wizard step')
    steps = []
    for key in GUIDES[guide]:
        item = dict(definitions[key], id=key)
        item['reviewed'] = key in progress.get(guide, {})
        item['existing'] = bool(state.get(item['detected'])) or progress.get(guide, {}).get(key) == 'existing'
        item['reported'] = progress.get(guide, {}).get(key) == 'existing'
        # A recorded review does not conceal setup instructions on a later visit.
        item['image'] = screenshot(key, lang)
        item['examples'] = gallery(key, lang)
        if item['image']:
            item['examples'].insert(0, {'src': item['image'], 'caption': item['title']})
        if key == 'mcp' and not state['mcp_loaded']:
            item.update(link='/plugins_manage', label=_('Manage plug-ins'))
        if key.startswith('shelly-') and not state['shelly_loaded']:
            item.update(link='/plugins_manage', label=_('Manage plug-ins'))
        steps.append(item)
    current = next((s for s in steps if s['id'] == step), None) if step else next((s for s in steps if not s['reviewed']), steps[-1])
    index = steps.index(current)
    return dict(cards=cards, guide=guide, title=guides[guide][0], steps=steps,
                current=current, index=index, previous=steps[index - 1]['id'] if index else '',
                next=steps[index + 1]['id'] if index + 1 < len(steps) else '',
                complete=all(s['reviewed'] for s in steps), state=state)
