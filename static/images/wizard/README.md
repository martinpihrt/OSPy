# Real setup screenshots

Capture screenshots with the installation owner. Review each image before publication and remove credentials, QR codes, account identifiers, private hostnames and personal/device information. Use real provider and OSPy screens; do not generate or reconstruct account screenshots.

Place reviewed PNG files under `<locale>/<step>.png` in this directory. Supported locales are `en_US`, `cs_CZ`, `sk_SK`, `de_DE`, `pl_PL`, `ru_RU` and `sr_RS`. A screenshot is shown only when the exact locale file exists; missing screenshots produce no broken image or placeholder. Alt text and captions use the translated step title.

Step IDs are `security`, `domain`, `tunnel`, `access-check`, `mcp`, `routing`, `chatgpt`, `codex`, `ai-check`, `shelly-plugin`, `shelly-devices` and `shelly-check`. For example, a Czech Cloudflare screenshot belongs at `cs_CZ/tunnel.png`. Keep the instructions usable without images and review them when the external service changes its interface.
