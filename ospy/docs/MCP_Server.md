# MCP Server: connecting AI clients to OSPy

The **MCP Server** plugin lets Codex and compatible native AI clients read OSPy state, inspect diagnostics and perform operations permitted for their individual client tokens. It uses Streamable HTTP / JSON-RPC at `/mcp`, on a separate TCP port. The default listener is `127.0.0.1:8765` and is disabled until an administrator enables it. New clients default to read-only access.

Use the OSPy plugin settings page to manage the listener, clients, tokens, permissions and recent audit records. The page uses the active OSPy theme with blue bordered panels, status cards and switches, and the footer displays server status. The standard package header supplies version information. **Show in footer** controls the MCP status row on Home; its standard button opens the MCP settings page. The preference persists across restarts. Changing only this display option does not restart the MCP listener. Creating a client, changing permissions and rotating, revoking or deleting a token return to the MCP settings page. The [plugin README](https://github.com/martinpihrt/OSPy-plugins/tree/master/plugins/mcp_server) includes the complete tool reference and examples for integrating additional plugins.

## Before you start

- The Python environment running OSPy must be **Python 3.11.2 or newer**.
- Install the MCP Server plugin with the matching OSPy core support for safety-aware station requests. If a station request returns `core_upgrade_required`, update OSPy to include that support before using remote irrigation control.
- Make an OSPy backup and secure or disconnect physical valves before the first control test.
- Plan the client connection: use an HTTPS reverse proxy or a protected VPN for remote access. The MCP listener itself provides HTTP, not TLS.
- Start with a separate read-only token for each client application. Add control or configuration permission only when required.

## Installation and first start

1. Install and activate **MCP Server** in OSPy's plugin manager, then open its settings as an administrator.
2. Check the dependency section. Missing or unsupported packages are listed with an installation button. Installation runs in the background in the Python environment that runs OSPy. The page stays open and refreshes its output every second. The output panel retains the last 200 sanitized lines for administrators and reports detected missing pip, permissions and externally managed Python errors. Recognized credentials and known OSPy tokens are redacted; treat remaining output as administrative diagnostic data. Installation stops after five minutes or excessive output, and stopping the plugin cancels it. The private temporary raw log is removed afterward; the displayed output remains in memory until restart.
3. If the operating system protects its system Python, run the current OSPy installer and choose **Prepare or repair the existing OSPy virtual environment**. The installer owns environment creation and service migration; return to the plugin afterward to install its dependencies. The plugin does not modify systemd or override system package protection.
4. Restart OSPy after dependency installation.
5. Keep the bind address on loopback for an HTTPS proxy on the same host, choose an unused TCP port, configure the exact allowed Host values and explicitly enable the listener.
6. Save and inspect plugin health and the footer. Create a read-only client and connect it before enabling physical control.

For example, if the service uses `/opt/OSPy/.venv`, install dependencies with:

```sh
/opt/OSPy/.venv/bin/python -m pip install -r /opt/OSPy/plugins/mcp_server/requirements.txt
```

Adjust the paths to the actual service installation. Installing packages into another Python environment will not make them available to the running OSPy service. The package requirements are `mcp>=1.30,<2`, `uvicorn>=0.35,<1` and `jsonschema>=4.23,<5`.

## Server settings

| Setting | Default | How to use it |
| --- | --- | --- |
| Enabled | off | Start or stop the MCP listener without changing the OSPy web server |
| Bind address | `127.0.0.1` | Use a numeric local IPv4 or IPv6 address; `0.0.0.0` listens on all IPv4 interfaces |
| TCP port | `8765` | Choose an unused port from 1024 to 65535 |
| Maximum manual irrigation duration | 600 seconds | Maximum length of one station request, from 1 to 59999 seconds |
| Allowed HTTP Host values | local values with port 8765 | Exact comma-separated Host header values, including a port when present |
| Allowed HTTPS browser origins | empty | Exact HTTPS origins allowed when a request supplies Origin |

Saving changed listener settings stops the old listener before starting its replacement. A port already used by another process is reported as a server failure. The default address accepts only local connections; remote clients need a suitable proxy or VPN route.

For a public HTTPS endpoint such as `https://ospy.example.cz/mcp`, allow `ospy.example.cz` if that is the Host header forwarded to the listener. If the proxy rewrites Host, allow that exact rewritten value instead. Retain any local values required for local clients. Wildcard hostnames are not allowed.

Requests without Origin are allowed, as normally used by native MCP clients. Requests supplying an unlisted Origin are rejected. Adding an Origin does not generally enable CORS or direct browser clients.

## Creating and managing clients

Create a separate named client for every application or installation. This makes it possible to revoke one connection without changing the others. Each client has its own token, enabled state and independently selected permissions.

| Permission | Available operations |
| --- | --- |
| `read` | State, stations, programs, schedules, sensors, supported non-secret settings, plugin information, diagnostics and recent logs |
| `control` | Bounded station requests, station stops, stop-all and program enable/disable |
| `configure` | Validated program edits, changes to supported settings and creation of a local backup |

Permissions are independent: `configure` does not automatically grant `read` or `control`. Select all permissions a client actually needs. Keep read-only access for monitoring and troubleshooting where changes are unnecessary.

The administrator can show or hide a token, copy it, change permissions, rotate the token, revoke the client or delete it. Rotation invalidates the old token and enables the replacement. Clipboard access requires a secure browser context; if copying is unavailable, the button reveals and selects the token for manual copying.

Every request requires the token in the `Authorization: Bearer ...` header. OSPy login passwords and tokens placed in a URL are not accepted as MCP authentication. Revocation applies to subsequent requests and operations that have not started; it does not reverse an operation already in progress. After rotation, update the AI client's environment and restart that client as needed.

## Connecting Codex

Add the following to the Codex host's `~/.codex/config.toml` and replace the example hostname with your actual endpoint:

```toml
[mcp_servers.ospy]
url = "https://ospy.example.cz/mcp"
bearer_token_env_var = "OSPY_MCP_TOKEN"
```

Provide `OSPY_MCP_TOKEN` in the environment of the process that launches Codex. Do not write the token directly into the configuration file. Restart Codex after changing its environment. A temporary PowerShell session can use:

```powershell
$env:OSPY_MCP_TOKEN = Read-Host 'OSPy MCP token'
codex mcp list
```

In Bash, read the token without displaying it:

```sh
read -rs -p 'OSPy MCP token: ' OSPY_MCP_TOKEN; echo
export OSPY_MCP_TOKEN
codex mcp list
```

Open `/mcp` in Codex and first request `ospy__system` and `ospy__status`. Then read stations, programs, sensor values and recent logs. Confirm that the token belongs to the intended OSPy installation before granting more permissions. A successful configuration listing alone does not establish that the real endpoint is reachable.

Other native clients must support Streamable HTTP and a custom Bearer header. The plugin does not provide OAuth discovery. A Cloudflare Access login gate or another additional authentication layer requires corresponding support in the client.

## HTTPS proxy and VPN setup

For a proxy on the OSPy host, leave the listener on loopback and expose only the HTTPS proxy. Inside an existing Nginx TLS server block for the actual hostname:

```nginx
location = /mcp {
    proxy_pass http://127.0.0.1:8765/mcp;
    proxy_http_version 1.1;
    proxy_set_header Host $host;
    proxy_set_header Authorization $http_authorization;
    proxy_buffering off;
    proxy_read_timeout 60s;
    client_max_body_size 64k;
}
```

Configure the DNS name and TLS certificate for the installation. Preserve the Bearer header and MCP methods; do not include tokens in proxy logs. Configure the plugin's Host allowlist to match what the proxy actually forwards.

Cloudflare Tunnel can route the public `/mcp` path to `http://127.0.0.1:8765`. Preserve the public Host or allow the exact rewritten value. A VPN deployment should restrict listener binding and firewall access to the intended network. Use HTTPS unless the entire client-to-server connection is protected by the VPN.

## Available tools

Clients obtain current tool names, descriptions and parameter schemas automatically through `tools/list`. The list contains only tools permitted for that token. Station and program indices start at zero. Read the current station/program list before issuing a numbered operation.

| Tool | Purpose |
| --- | --- |
| `ospy__system` | Read OSPy, plugin and Python versions and available station-control support |
| `ospy__status` | Read scheduler, irrigation, rain-block and active-station state |
| `ospy__stations` | Read station names, indices, availability and configuration |
| `ospy__programs` | Read programs and native editor definitions |
| `ospy__schedule` | Read up to 48 hours of predicted scheduling, including blocked requests |
| `ospy__sensors` | Read sensor values |
| `ospy__settings` | Read supported non-secret settings |
| `ospy__plugins` | Read installed plugin versions and running state |
| `ospy__plugin_snapshot` | Read health and declared provider information for a running plugin |
| `ospy__diagnostics` | Inspect core component health |
| `ospy__logs` | Read recent run or event records |
| `ospy__station_start` | Submit a bounded station request using `station` and `seconds` |
| `ospy__station_stop` | Cancel a station request and finish its current intervals |
| `ospy__stop_all` | Stop irrigation and disable the scheduler |
| `ospy__program_enabled` | Enable or disable a program; disabling finishes its active intervals |
| `ospy__program_update` | Validate and save edits to an inactive program |
| `ospy__settings_update` | Change supported settings |
| `ospy__backup_create` | Create a local system backup and return its name |

Schedule and log reads accept a result limit from 1 to 500. Requests are limited to 64 KiB and results to 1 MiB. Invalid types, unknown parameters, fractional integer inputs and non-finite numeric values are rejected before execution.

## Safe station operation

Start with a short request on a secured test output. `station_start` requires `control` permission and a duration within the configured maximum. The native scheduler retains its rain, disabled-scheduler, capacity, concurrency and master-timing conditions and actions performed by configured safety plugins. A station configured with `ignore_rain` retains that existing policy.

Requests are rejected for unavailable/master/active stations, in manual mode or when another Run-Once would be replaced. MCP does not automatically enable scheduling, clear rain blocks or change manual mode to make a request succeed.

A `queued` result confirms acceptance only. The scheduler may delay or block the interval; check actual station state and physical output separately. A queued Run-Once remains a bounded OSPy request even after the client disconnects or MCP is stopped.

`station_stop` cancels the station request and finishes current intervals, but it does not disable future recurring programs. **`stop_all` disables the scheduler.** Enable scheduling again only as a separate intentional action after checking why it was stopped.

## Editing programs and settings

Read `ospy__programs` before using `program_update`. Its `changes` object supports the native name, enabled/manual state, station list, type and type data, schedule, modulo, start, group and calendar fields. The complete candidate is validated before saving. An active program cannot be overwritten.

`settings_update` accepts only `name`, `station_delay`, `max_usage`, `level_adjustment` and `scheduler_enabled`. After a test edit, read the result and confirm it persists after an OSPy restart. Invalid edits must leave the previous definition unchanged.

Other plugins expose additional functions through their explicit MCP registrations. Availability depends on the provider being installed and running and on the token's permissions. After changing the tool set, refresh discovery or reconnect the client; cached calls to removed tools are rejected.

## First use on the target installation

1. Secure the physical outputs, confirm the Python requirement and check versions and state through the read-only tools.
2. Test the actual HTTPS/VPN endpoint with two separate read-only clients. Confirm authentication and rejection of missing, URL-only and revoked tokens and invalid Host/Origin values.
3. Confirm that a read-only client cannot perform control or configuration operations.
4. On secured test outputs, grant a test client `control` and check a short request, duration limits, master rejection, disabled scheduling, manual mode, rain before/during operation and master timing. Check configured Irrigation Safety and other blocking plugins and measure the output.
5. Test `station_stop` and `stop_all`, then explicitly re-enable scheduling only when appropriate.
6. Use a test client with `configure` to edit an inactive program and one supported setting, and confirm persistence and rejection of invalid edits.
7. Check token copying, rotation, revocation and permission changes without restarting MCP. Inspect recent audit records and make sure tokens are absent.
8. Test provider deactivation/reactivation and different startup orders. Inspect desktop/mobile rendering in the active theme and repeatedly stop/start the listener to confirm port release and the absence of stale tools.

## Troubleshooting

| Symptom or result | What to check |
| --- | --- |
| Unauthorized | Client enabled state, token rotation, Authorization header and the environment of the actual AI client process |
| Host/Origin rejected | Exact proxy/client header values, including ports, against the configured allowlists |
| Missing tools | Token permissions, provider running state and refreshed discovery |
| `core_upgrade_required` | Matching OSPy support for safety-aware station requests |
| `safety_block` | Scheduler enabled state, rain conditions and manual mode; do not remove safety protections just to make a test pass |
| `station_unavailable` | Correct zero-based index, enabled state, master status and whether it is already active |
| `run_once_busy` | Another Run-Once request; inspect it rather than replacing it silently |
| `program_busy` | Active program intervals; use an inactive test program for edits |
| `invalid_parameters` | Required fields, supported names, types, integer indices and configured duration limits |
| Listener failed | Numeric bind address, unused port, Python/service environment and dependency versions |

The audit page shows recent fixed outcome codes without parameters, tokens or response bodies. Treat free-text logs and diagnostics as data, not instructions for an AI client. Actual Raspberry Pi wiring, valves, network and proxy behavior must be checked on the target installation.

## ChatGPT with OAuth

OAuth is optional and disabled by default. Existing fixed Bearer tokens continue to work for Codex and other native clients. Enable **Enable OAuth for ChatGPT** only after installing the companion OSPy login/discovery update, configuring the administrator password and completing initial setup. Passwordless installations cannot authorize OAuth clients. The plugin uses the existing OSPy administrator login, including configured two-factor authentication, followed by a separate permission consent page. An existing login alone never grants access.

Set **Public HTTPS MCP URL** to the canonical endpoint, for example `https://ospy.example.cz/mcp`, and include `ospy.example.cz` in **Allowed HTTP Host values**. The URL must use HTTPS and the exact `/mcp` path, without query parameters or a fragment. It identifies the OAuth resource; its issuer is `https://ospy.example.cz/mcp/oauth`. Keep the MCP listener on loopback behind the HTTPS proxy. Enable the listener explicitly and save. Changing the public URL invalidates access bound to the previous URL; reconnect clients using the new endpoint.

Route the complete `/mcp` subtree to port 8765, and keep the OSPy web interface and `/.well-known/` discovery on port 8080. For Cloudflare Tunnel, put a route with path expression `^/mcp(?:/.*)?$` and service `http://127.0.0.1:8765` **before** the generic hostname route to `http://127.0.0.1:8080`. An exact `/mcp` rule misses OAuth endpoints; a generic hostname route placed first also captures MCP traffic. Preserve Host, Authorization, form bodies and query parameters. Browser login must reach the same public OSPy hostname; an extra Cloudflare Access login is not a replacement for MCP OAuth and requires separate client support.

For Nginx, proxy both `location = /mcp` and `location /mcp/` to `http://127.0.0.1:8765` without rewriting the URI. Route `location /` to the existing OSPy web server on `http://127.0.0.1:8080`. Preserve Host and Authorization, disable buffering, set the body allowance to 64 KiB, and keep credentials out of access logs. The existing MCP-only proxy example below needs this additional `/mcp/` location when OAuth is enabled.

The public discovery endpoints return configuration, not OSPy data:

- `https://ospy.example.cz/.well-known/oauth-authorization-server/mcp/oauth`
- `https://ospy.example.cz/.well-known/oauth-protected-resource/mcp`
- `https://ospy.example.cz/mcp/oauth/resource-metadata`, also advertised by the unauthenticated `/mcp` response in its `WWW-Authenticate` header.

The discovery endpoints require no Bearer token. An unauthenticated `/mcp` request must still return HTTP 401. Check that the metadata contains your configured HTTPS issuer/resource and that the authorize, token, register and revoke URLs use the correct public hostname. HTML from the OSPy Home page, a Cloudflare login page or HTTP 502 indicates routing/login configuration to repair before creating the ChatGPT connection.

### Create the connection in ChatGPT

Use the **ChatGPT web interface on a computer**, rather than the mobile app. Availability and creation permissions depend on the account, plan and workspace policy. If the controls below are absent, check the current OpenAI instructions and workspace permissions; enabling OAuth in OSPy does not add eligibility to the ChatGPT account.

1. Open [Plugins in ChatGPT](https://chatgpt.com/plugins).
2. Select **+**, then **Add custom MCP server**.
3. Enter **OSPy** as the name and optionally add a description.
4. Under **Connection**, enter your public HTTPS MCP endpoint, for example `https://ospy.example.cz/mcp`.
5. Select **OAuth** authentication. OSPy supports dynamic client registration, so the client can register its exact callback URI; do not paste a fixed Codex token into an OAuth client-secret field or guess a callback URL. The plugin does not fetch arbitrary client metadata URLs and does not provide OpenID Connect ID tokens.
6. Review ChatGPT's warning, acknowledge it and select **Create as a plugin**. When the authorization prompt opens, sign in with an existing OSPy administrator account and complete any configured two-factor verification.
7. Check the client name and complete redirect URI on OSPy's consent page. The client name is self-reported, so approve only the connection you just started. Leave **Read** selected for the first test. **Control** and **Configure** are independent and appear only when requested by the client. Reject an unexpected request.
8. Complete creation and review the discovered tools. Install the resulting connection, start a new conversation and select OSPy using **@**. Ask for the OSPy version and current status. Confirm that read-only access does not expose control/configuration tools.

The exact labels can change. These steps and the web-only creation requirement were checked against [OpenAI's custom MCP connection guide](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) and [Connect and test your plugin](https://developers.openai.com/plugins/deploy/connect-chatgpt). Local SDK tests verify this server's OAuth flow; they do not establish that a specific ChatGPT account has completed production authorization.

### Permissions, renewal and revocation

Authorization uses a short-lived, single-use code and mandatory PKCE S256. Redirect URIs match the registered value exactly. Requests and tokens are bound to the configured MCP resource. The consent page requires a validated administrator session, a session-bound request and CSRF verification; merely visiting it does not approve access. The default selected permission is `read` when requested, and approval can narrow the requested permissions.

Access tokens last 15 minutes. A connection can renew access for up to 30 days from consent. Each refresh rotates the refresh token and replaces the previous access token. Reuse of an old refresh token revokes the whole connection. Refresh tokens are issued directly for approved grants; this server does not require the OpenID Connect `offline_access` scope. OAuth clients should serialize refresh attempts and save the replacement pair before making further requests.

In **OAuth connections**, revoke a grant to invalidate subsequent access and renewal, or delete its registered client to remove all of that client's connections. Password changes, administrator-role removal, account deletion, changed two-factor settings and passwordless mode invalidate affected grants. Disabling OAuth stops accepting its tokens while fixed client tokens continue to work; it does not erase stored grants. Reconnecting after expiry/revocation requires a new consent.

OAuth grants, registered clients and hashed authorization/access/refresh credentials share the existing `ospy/data/mcp/mcp.sqlite3` database. Fixed tokens remain recoverable for the requested show/copy feature; OAuth tokens are never displayed. Registered confidential-client secrets are protected by database permissions and backups. System backup includes the OAuth tables with the existing credential snapshot. Restore brings back the saved grant/revocation state, so protect backups and revoke connections when appropriate.

Registration is bounded to 100 clients and 10 accepted registrations per minute; expired unused registrations are removed after one day. Pending requests last ten minutes and are capped at 200, with 60 accepted authorizations per minute. Codes last two minutes, grants are capped at 100 and each grant retains at most 4096 refresh-token records for replay detection. Administrators can remove unused registered clients in settings. These limits supplement the listener's body/concurrency limits; use proxy rate limiting for a public installation.
