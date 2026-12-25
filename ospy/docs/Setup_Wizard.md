# Setup Wizard

## English

Administrators can open **Wizard** immediately before **Feedback** in the top navigation. Its amber button uses the same navigation style in the basic, blue and dark themes. Choose one of four guides: remote access and domain/DNS, ChatGPT, Codex, or Shelly. Each guide has linked steps, current local state, instructions for missing setup, a check and a confirmation that moves to the next unreviewed step. Settings open in another tab so the guide stays available.

Existing setup is retained. The guide recognizes managed or temporary Cloudflare access, an existing public MCP endpoint, password protection, saved MCP settings and Shelly devices. A stopped service is distinct from a saved configuration. It does not start disabled plugins, call device APIs, read credential databases or modify settings. DNS and registrar accounts, Cloudflare routing, ChatGPT/Codex connections and live device reachability cannot be established from local configuration alone. **This is already configured** records the administrator's own confirmation and hides the creation instructions; it does not pretend an automatic test succeeded. An existing public MCP endpoint also prevents suggesting replacement of a different remote-access solution with Cloudflare.

Progress belongs to the current signed-in browser session, independently for each guide. Confirmations are review records, not permanent installation status. Logging out or expiring the session can discard progress. Actual settings remain authoritative and are read again when the guide opens. The wizard is administrator-only, requires CSRF for progress submissions and does not display tokens, passwords, device IDs or authorization keys. Complete connection or device changes only in the existing settings pages.

All interface text uses gettext and ships in English, Czech, Slovak, German, Polish, Russian and Serbian. New translations were machine-assisted with reviewed Czech wording and corrected technical terms; this is not a full linguistic review of every locale.

Real screenshots will be captured with the user later. No invented provider screens or broken image placeholders are shown. The guide already supports locale-specific PNG screenshots; see [screenshot contribution instructions](../../static/images/wizard/README.md).

Provider instructions were checked against [Cloudflare Tunnel setup](https://developers.cloudflare.com/tunnel/get-started/), [WEDOS/ VEDOS DNS administration](https://kb.vedos.cz/domeny/dns-servery/), [OpenAI custom MCP setup](https://developers.openai.com/api/docs/guides/custom-mcp-server) and [Shelly Cloud API](https://shelly-api-docs.shelly.cloud/cloud-control-api/). Consult the [MCP guide](MCP_Server.md) for exact proxy paths and client configuration. Existing domain and e-mail records must be reviewed before a nameserver change; creating a tunnel does not require transferring domain registration.

## Česky

Správce otevře **Wizard** tlačítkem před **Zpětnou vazbou** v horní liště. Tlačítko má odlišnou barvu a stejný styl jako sousední tlačítka. K dispozici jsou čtyři průvodce: vzdálený přístup a doména/DNS, ChatGPT, Codex a Shelly. Kroky obsahují aktuální místní stav, postup pro chybějící nastavení, kontrolu a potvrzení pro přechod na další nezkontrolovaný krok. Nastavení se otevírá v nové kartě, takže průvodce zůstane otevřený.

Nalezená konfigurace se nepředělává. Průvodce rozpoznává tunel Cloudflare, veřejnou adresu MCP, ochranu heslem, nastavení MCP a zařízení Shelly. Uložené nastavení rozlišuje od běžící služby. U údajů mimo OSPy může správce zvolit **Toto je již nakonfigurováno**; průvodce pak nabídne kontrolu stávajícího řešení a vynechá postup založení. Toto potvrzení je údaj uživatele, nikoli výsledek automatického ověření. Průvodce nemění DNS, tunely, přístupová oprávnění ani zařízení a nečte hesla či tokeny. Pro změny používá odkazy na existující nastavení.

Postup se pamatuje v aktuální přihlášené relaci a pro každého průvodce samostatně. Po odhlášení nebo vypršení relace může být zapomenut. Skutečné nastavení zůstává zdrojem stavu. Nové texty jsou ve všech sedmi jazycích i18n; čeština a vybrané technické výrazy byly upraveny po strojovém překladu. Nejde o úplnou jazykovou kontrolu všech lokalizací.

Skutečné obrázky z OSPy, WEDOS, Cloudflare, ChatGPT a Shelly doplníme společně. Do té doby se zobrazují funkční kroky a stavové panely bez smyšlených snímků. Před změnou DNS serverů je nutné zkontrolovat také stávající webové a poštovní záznamy. Založení tunelu nevyžaduje převod registrace domény.
