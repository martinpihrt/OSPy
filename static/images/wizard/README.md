# Real setup screenshots

Capture screenshots with the installation owner. Review each image before publication and remove credentials, QR codes, account identifiers, private hostnames and personal/device information. Use real provider and OSPy screens; do not generate or reconstruct account screenshots.

Place reviewed PNG files under `<locale>/<step>.png` in this directory. Supported locales are `en_US`, `cs_CZ`, `sk_SK`, `de_DE`, `pl_PL`, `ru_RU` and `sr_RS`. A legacy step image is shown when its exact locale file exists. Reviewed named examples in `ospy/wizard_screenshots.py` use a locale-specific asset when available and otherwise the unchanged shared original in `shared/`; missing assets produce no broken image or placeholder. Alt text and captions use the translated step title.

Step IDs are `security`, `domain`, `tunnel`, `access-check`, `mcp`, `routing`, `chatgpt`, `codex`, `ai-check`, `shelly-plugin`, `shelly-devices` and `shelly-check`. For example, a Czech Cloudflare screenshot belongs at `cs_CZ/tunnel.png`. Keep the instructions usable without images and review them when the external service changes its interface.

## First real screenshot set, 25 December 2026

Eleven owner-provided original PNGs are published under neutral filenames in `shared/`. Nine initial screenshots received explicit approval to retain the visible example domain, tunnel name and partly masked IP prefixes. Two later installation-log examples show only generic Linux paths and public package-install details. Do not copy the omitted detailed tunnel overview containing a private IP, partial IDs and a token panel into the public tree. Never regenerate provider screens or treat an error-state screenshot as the recommended completed setup. Captions describe the WEDOS default-selection trap, current Cloudflare DNS → Settings location, per-domain nameservers, tunnel health scope, MCP-first route order, loopback placement and TLS verification. The local HTTP example does not require disabling certificate verification; preserve verification when configuring an HTTPS origin.
