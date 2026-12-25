"""Reviewed real screenshots with localized captions and fixed local asset paths."""
from pathlib import Path

LANGUAGES = ('en_US', 'cs_CZ', 'sk_SK', 'de_DE', 'pl_PL', 'ru_RU', 'sr_RS')
STEP_IMAGES = {
    'domain': ('wedos-nameservers', 'cloudflare-nameservers', 'cloudflare-dns-records'),
    'tunnel': ('cloudflare-tunnels', 'cloudflare-web-route'),
    'routing': ('cloudflare-route-order', 'cloudflare-mcp-route', 'cloudflare-web-route'),
    'mcp': ('mcp-before-dependencies', 'mcp-dependency-error', 'mcp-venv-installing', 'mcp-dependencies-installed'),
}


def gallery(step, lang):
    """Use only reviewed registry assets; absent files produce no broken image."""
    if lang == 'default':
        lang = 'en_US'
    if lang not in LANGUAGES or step not in STEP_IMAGES:
        return []
    captions = {
        'wedos-nameservers': _('WEDOS: Domains → select the domain → Change DNS servers. The table shows the current nameservers. Use the pair assigned to your domain by Cloudflare; keep an existing correct pair. The selected default WEDOS option below the table is a form choice, not the current configuration.'),
        'cloudflare-nameservers': _('Cloudflare: select the domain → DNS → Settings → Cloudflare Nameservers. Compare both assigned names with your registrar. Nameservers differ between domains. DNSSEC must be coordinated with the registrar; do not copy its state from this example.'),
        'cloudflare-dns-records': _('Cloudflare DNS → Records: the example OSPy hostname points to an existing tunnel. Keep unrelated web and mail records. A DNS record alone does not confirm that the connector or OSPy is reachable.'),
        'cloudflare-tunnels': _('Cloudflare: Networking → Tunnels. Open the existing OSPy tunnel and check its status. Healthy confirms the connector connection to Cloudflare; check the local OSPy service separately. Reuse an existing tunnel instead of creating a duplicate.'),
        'cloudflare-route-order': _('Tunnel → Routes: place the specific MCP path before the general OSPy web route. Published applications are matched from top to bottom. In this example MCP uses port 8765 and the web uses port 8080; use your configured ports.'),
        'cloudflare-mcp-route': _('MCP route form: use your OSPy subdomain and domain, the complete MCP path from the connection guide, and the MCP listener address. The loopback service address works when cloudflared and MCP run on the same computer.'),
        'cloudflare-web-route': _('OSPy web route form: use the same hostname, leave Path empty and enter the web service address. The grey path example is a placeholder. This captured installation has a TLS customization; an HTTP origin does not need disabled certificate verification. Keep verification enabled for HTTPS origins.'),
        'mcp-before-dependencies': _('MCP before setup: the listener is disabled, no clients exist and dependencies are missing. Install the dependencies into the Python environment running OSPy before enabling the listener or configuring client access.'),
        'mcp-dependency-error': _('Installation error example: externally-managed-environment means OSPy is using the operating-system Python. In the OSPy installer choose Prepare or repair the existing OSPy virtual environment, verify the service uses its virtual Python, then retry plugin dependency installation. This screenshot shows a failure, not a completed installation.'),
        'mcp-venv-installing': _('Retry after preparing the virtual environment: the installation log now uses the Python executable inside the OSPy .venv directory. Keep this page open until installation finishes.'),
        'mcp-dependencies-installed': _('Dependencies installed successfully. Messages about packages outside the environment mean distribution packages were retained. Restart OSPy outside irrigation before using MCP, then refresh the page and check the dependency status.'),
    }
    root = Path(__file__).resolve().parents[1]
    result = []
    for name in STEP_IMAGES[step]:
        relative = 'static/images/wizard/{}/{}.png'.format(lang, name)
        if not (root / relative).is_file():
            relative = 'static/images/wizard/shared/{}.png'.format(name)
        if (root / relative).is_file():
            result.append({'src': '/' + relative, 'caption': captions[name]})
    return result
