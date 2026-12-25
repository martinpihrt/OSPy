OSPy Changelog
====

Older changelog entries are archived in [Changelog old to 2026-07-02.md](https://github.com/martinpihrt/OSPy/blob/master/ospy/docs/Changelog_old_to_2026-07-02.md).<br/>
OSPy mobile application for remote monitoring and control of OSPy irrigation systems [Google store](https://play.google.com/store/apps/details?id=com.pihrt.ospy.mobile).<br/>

December 25 2026
----------------
(Martin Pihrt) - Individual OAuth connection cleanup and client identification (beta)<br/>
Document MCP Server 1.1.9 per-connection deletion, separate access revocation and matching public client IDs in both OAuth sections. Preserve unrelated grants and registered clients, require administrator/CSRF checks and translate the five new UI messages in all seven catalogs.

(Martin Pihrt) - MCP OAuth registration capabilities (beta)<br/>
Document MCP Server 1.1.8 automatic registration capabilities separately from administrator-approved token permissions. Keep Read selected by default, preserve explicit read-only requests and existing grants, and explain client-side cached scopes. Add the help sentence to all seven packaged catalogs.

(Martin Pihrt) - Real Wizard screenshots and missing MCP translations (beta)<br/>
Add eleven unchanged owner-provided WEDOS, Cloudflare and MCP installation screenshots with localized captions, full-size views and locale overrides. Keep examples collapsed for existing configuration. Explain route order, actual form fields, TLS defaults and recovery from externally managed Python. Add four missing OAuth permission/reauthorization messages to all seven catalogs; audit all 172 translated MCP source messages. The user confirmed navigation through all four guides on a live Raspberry Pi and completed runtime migration and dependency installation on another unit; live MCP/OAuth configuration on that unit is not yet verified.

(Martin Pihrt) - Guided setup Wizard (beta)<br/>
Add the administrator Wizard button before Feedback, using a distinct color in all three themes. Four session-based guides connect security, domain/DNS and Cloudflare Tunnel, ChatGPT OAuth, Codex tokens and Shelly configuration with review steps. Detect existing local settings without loading disabled plugins, reading credentials or changing controller settings; user confirmations of external setup remain distinct from automatic detection. Add all seven language catalogs, responsive navigation and locale-specific slots for real screenshots to be captured with the user later.

(Martin Pihrt) - OSPy 3.0.378 stable release<br/>
Promote the validated OSPy and official plugin beta branches to stable. The optional MCP Server 1.1.6 connects AI clients such as Codex and ChatGPT to authenticated OSPy diagnostics, cached readings from all 66 plugins and explicitly permitted scheduler-aware irrigation operations. ChatGPT uses administrator-approved OAuth and Codex can retain individual Bearer tokens. Independent read, control and configure permissions, token revocation and verified credential backups remain enforced. The generic snapshot also supplies cached readings to clients with an older tool list, including individually validated DS18B20 channels. This release includes installer-owned Python environments, corrected MCP help/PDF rendering, refreshed language catalogs and the mobile-session recovery improvements since 3.0.376. Linux System Updater provides scheduled or manual operating-system package updates and now exposes its cached state through MCP. The setup Wizard remains planned for a later version and is not included.

- MCP help and integrated command reference<br/>
Render Markdown as document content without evaluating shell variables or regex dollar signs as web.py template code. The MCP help article and PDF now load correctly. Documented all 67 plugin read commands and 18 core commands with permissions and arguments.

- CI regression checks<br/>
Aligned the required Python matrix test and test documentation with the existing Python 3.11/3.15 workflow.

December 24 2026
----------------
(Martin Pihrt) - Optional MCP OAuth integration<br/>
Added fixed public discovery and consent routes for the optional MCP plugin and a local return to explicit consent after the existing administrator login. The plugin owns OAuth credentials and authorization. Updated the MCP guide and all seven PO/MO language catalogs with the shared POT.
- MCP test ownership<br/>
Moved the complete MCP plugin integration suite into OSPy-plugins, including help navigation and footer tests. Plugin CI runs the cases in an isolated process against the selected OSPy checkout. OSPy retains tests of its own scheduler, Run-Once and backup implementation.
- MCP Home status<br/>
Documented MCP Server 1.0.3 footer visibility and the standard settings-link button. Added integration tests for footer updates, removal, unrelated plugin preservation, listener continuity and saved visibility across the normal plugin lifecycle.
- Language catalogs and MCP documentation<br/>
Refreshed the shared template and completed all seven language catalogs, compiled their MO files and corrected six older Slovak formatting-field errors. Added packaged catalog coverage/format validation and MCP Server to every localized Web Interface Guide extension list. Missing translations use user-approved machine translation with selected Czech/Slovak wording reviewed manually.
- Python service environment<br/>
The installer now creates or reuses a verified Python 3.11.2+ virtual environment with access to distribution libraries. Added a runtime-only migration menu for existing native systemd installations, preserving the checkout, settings, login and tunnels. Existing units and unrelated drop-ins are retained. Failed startup restores the prior service configuration and running/stopped state. Added executable Bash regression tests for preparation, migration, repeated runs, conflicts, startup failures and recovery.
- MCP administrator page<br/>
Updated the operator guide for the MCP Server 1.0.1 interface and live dependency installation. Added actual nested web-route tests for correct redirects after client/token actions and settings, CSRF-protected background installation and sanitized status responses.
- MCP integration<br/>
Added an opt-in safety-aware Run-Once mode for the optional MCP Server plugin. The native scheduler carries the request's manual/automatic flag so configured scheduler and rain blocks remain effective. Existing callers retain legacy manual behavior. Added per-station cancellation and synchronized Run-Once snapshots, regression tests and a detailed MCP user guide. System backups now include an integrity-checked online SQLite snapshot of MCP clients, permissions and audit under ospy/data/mcp, with validation before restoration.

December 16 2026
----------------
(Martin Pihrt)<br>
Mobile API refresh recovery now survives a longer network outage when the replacement response was lost. One retry remains available until the original refresh token expires, but only while the replacement has not been used or rotated. Verification of an authenticated request with the replacement closes that allowance; logout, re-pairing and device revocation still prevent recovery. The database migration preserves existing sessions and retains the former five-minute policy for rotations made before the upgrade.

December 12 2026
----------------
(Martin Pihrt)<br>
The Mobile API communication log now displays, searches and copies the request ID for new API events, including failed token refreshes. The SQLite schema update preserves existing records. The README mobile badge follows stable releases in the OSPy Mobile repository directly.

(Martin Pihrt)<br>
Added a persistent Mobile API communication log in Options → Mobile applications. The local Mobile API SQLite database now retains redacted pairing, token refresh, token rejection, sign-out, device-revocation and push-delivery diagnostics through OSPy restarts. Administrators can filter by device and user, search and copy displayed records, clear history and configure circular retention; the default is 1,000 records and secrets are excluded. Added server-side regression coverage for rejected rotating tokens and circular history.

November 20 2026
----------------
(Martin Pihrt)<br>
Completed the Slovak translation catalog against the current English template and Czech meaning. All active strings are translated, fuzzy markers were removed, technical placeholders were preserved and the compiled MO catalog was regenerated.

(Martin Pihrt)<br>
Released OSPy 3.0.374. The release adds a persistent orange header warning while unrotated debug logging is enabled, human-readable local timestamps in mobile application administration, and the completed Slovak translation catalog. System Update 1.2.9 now recognizes when the exact `ospy/data/events.log` file prevents creation of the safety backup, explains the problem and can, after explicit confirmation, disable debug logging, delete only that file, retry the backup and continue the update; unattended updates never delete it automatically.

November 19 2026
----------------
(Martin Pihrt)<br>
New plugin: Linux System Updater v1.0.0
Added a Debian Linux operating-system updater with daily, weekly and monthly checks, manual and delayed automatic package installation, exact package exclusions, APT transaction simulation, live browser output, E-mail Notifications SSL integration using its global recipients, optional reboot and post-boot OSPy confirmation. The worker uses fixed argument lists without a shell, does not block the irrigation scheduler, persists pending automatic work and reboot confirmation, exposes diagnostics health, and includes in-app help, repository documentation and regression coverage. Machine-translated the German, Polish, Russian and Serbian language catalogs from English. This was only a bulk mechanical translation: the resulting wording was not linguistically or contextually reviewed and was not tested in a running OSPy interface. Catalog syntax and format placeholders were checked, but incorrect terminology, grammar or text placement may remain and should be reported or corrected by native speakers. Updated the Czech translation (mo, po, pot files). Added a persistent orange header warning whenever technical debug logging is enabled, because its unrotated `events.log` file can grow until it blocks verified backups and system updates.

Mobile application administration now displays pairing, activity and push-delivery timestamps in the local OSPy time using a concise human-readable format instead of raw ISO values.

## October 30 2026
-----------
(Martin Pihrt)<br/>
Added Android Restore Credentials support to Mobile API v1. An authenticated Play-signed OSPy application can register a WebAuthn restore key for `www.pihrt.com`; a replacement Android phone can verify that key and receive a newly issued token session without backing up a password, 2FA code, access token or refresh token. Registration accepts only the production Google Play signing origin, challenges expire and are consumed by the first verification attempt, and revoking a paired device also invalidates its restore keys. Added persistent schema migration, OpenAPI and API documentation, `setup.py` and CI dependencies, and regression coverage. The matching Android 0.3.36 release adds the Android 17 local-network permission, protects public-address use when permission is declined, backs up only non-secret connection metadata and includes the required production Digital Asset Links file.<br/>

## October 29 2026
-----------
(Martin Pihrt)<br/>
Anonymous usage statistics now include a stable SHA-256 pseudonym derived locally from the Raspberry Pi board serial. This lets the statistics server distinguish a new OSPy installation or SD card from genuinely new hardware without transmitting the raw board serial; systems without a trustworthy Raspberry Pi serial omit this field. Added regression coverage for device-tree and `/proc/cpuinfo` serial discovery, normalization, hashing and missing or invalid values.<br/>

(Martin Pihrt)<br/>
Updated the Czech translation (mo, po, pot files).
Added optional Database Connector storage for built-in OSPy sensor samples and events while preserving the existing local JSON logs and options as the default compatible behavior. Every sensor can select local JSON, the database, or both for writes and can independently select the source used by its log page, graph, and CSV exports. The database plug-in is not a required dependency; a saved database selection is retained during an outage, and sensor processing continues without waiting for database requests. Database operations use a stable sensor log identifier, the original measurement time and a Base64-encoded JSON payload, and are delivered in order by a bounded persistent OSPy queue through a separate background worker without handing them to the plug-in queue. Pending writes and remote deletion markers survive restart, database-only logging falls back to local JSON if the core queue cannot accept a record, retention follows the existing sensor-entry setting, clearing always removes local fallback history and queues remote cleanup when applicable, and sensor deletion is blocked if its durable remote deletion command cannot be queued safely. Added regression coverage for compatibility, queue processing, outages, graph and CSV reads, retention and deletion behavior, and updated the root README and all seven Web Interface Guides.<br/>

## October 11 2026
-----------
(Martin Pihrt)<br/>
Fixed additional user roles reverting to Public after an OSPy or hardware restart. Persisted roles are now validated in both the legacy numeric and current string representation, while values outside the four supported roles remain rejected.<br/>

## October 10 2026
-----------
(Martin Pihrt)<br/>
Added confirmation dialogs before enabling or disabling individual plug-ins and bulk actions, and preserved the plug-in manager scroll position after toggle actions. Deleting all plug-ins already required confirmation.<br/>
Plug-in: Database Connector v1.1.0<br/>
Added an optional durable SQLite-backed queue for database commands submitted by other plug-ins. Queued commands are replayed in order by a background worker, remain saved through database outages and OSPy restarts, and are visible and manually clearable from settings.

## October 9 2026
-----------
(Martin Pihrt)<br/>
When a previous experimental SQLite-primary configuration has an invalid activation marker, Settings can now safely leave SQLite primary instead of becoming locked before the required backup. OSPy first persists the selected non-primary mode from its verified shelve/DBM fallback, removes the invalid marker, then creates a new safety backup when possible and restarts. An unsuccessful post-fallback backup is recorded without restoring the unsafe SQLite-primary state.<br/>
(Martin Pihrt)<br/>
A passwordless LAN installation can now be secured from Options by setting the first administrator password without entering a nonexistent previous password. Saving it disables passwordless access, revokes remembered logins and starts a new authenticated session. The installer now also offers a confirmation-protected OSPy uninstall operation that removes only a selected standard installation and its matching OSPy service while keeping shared dependencies and remote-access services.<br/>
(Martin Pihrt)<br/>
A password-free option has been added to the clean installation process: "When Local network only is selected, it also offers a deliberate passwordless mode for a trusted, isolated LAN." A password display bug has been fixed: upon completion, the installation dialog stated that the "generated password" should be changed but failed to actually display it. By default, OSPy now only displays the password on the /login page.
(Tomas Szepesi)<br/>
Slovak translation update (not 100% complete yet).

## August 31 2026
-----------
(Martin Pihrt)<br/>
Documented the new optional Irrigation Safety 1.0.0 plug-in. It uses the existing read-only provider contract and actual OSPy output state for per-station flow profiles, robust one-station learning, combined simultaneous-station ranges, flow, pressure, tank and unavailable-data incidents, safe monitor-only commissioning, guarded output shutdown, scheduler disabling, persistent acknowledgement, bounded bypass, asynchronous e-mail and mobile push and a live page without manual refresh. Active protection remains off by default. Updated the root and plug-in documentation and regression coverage.

## August 30 2026
-----------
(Martin Pihrt)<br/>
Updated the bundled Wind Speed Monitor to v1.2.3 and Venetian Blind to v1.2.8. Wind Monitor now provides an independent safety program after a configurable number of consecutive measurement failures, starts it once per fault incident and rearms it only after a valid reading. Venetian Blind blocks pending automatic raising and lowering while wind measurement is unavailable, scanning or faulty, while allowing the safety program started by Wind Monitor to finish. Updated plug-in documentation and regression coverage.

(Martin Pihrt)<br/>
Updated the Czech gettext catalogue and compiled translation for the new Wind Monitor sensor-failure controls, validation, execution and error messages, and the Venetian Blind wind-measurement automation interlock.

## August 29 2026
-----------
(Martin Pihrt)<br/>
Updated the bundled RS485 Communication plug-in to v1.0.3 and Wind Speed Monitor to v1.2.2. Added background Modbus discovery across common speeds, addresses, framing and request variants with live progress, transmitted frames and received responses. Empty or partial fixed-length replies now report the real timeout instead of successful communication, and Wind Monitor handles a disabled, stopped or unavailable RS485 provider as a visible validation and health error. Updated plug-in documentation and regression coverage.

## August 25 2026
-----------
(Martin Pihrt)<br/>
Added a persistent global **Pause between programs** setting to the Programs page, with separate hours, minutes and seconds fields. The scheduler now keeps the configured idle window between different automatic program occurrences, using the actual scheduler-resolved end of the complete preceding program. Stations within one program and manual runs remain unaffected. Added the matching read/configure Mobile API endpoint, scheduler and API regression coverage, Czech web translation and program/API documentation.

(Martin Pihrt)<br/>
Extended Mobile API v1 with administrator create, update and delete operations for service outages, while retaining the existing read list and preserving the scope of targeted outages during edits. Added rain-sensor configured/current-state fields to Home and irrigation responses. Plug-in manifests can now declare guarded mobile downloads, plug-ins return a file descriptor through `mobile_download()`, and the scoped download endpoint validates that the selected file remains inside the plug-in directory before streaming it. Updated OpenAPI, the complete Mobile API reference and regression coverage.

## August 24 2026
-----------
(Tomas Szepesi)<br/>
Slovak translation update (not 100% complete yet).

## August 23 2026
-----------
(Martin Pihrt)<br/>
Expanded the Automation Rules overview in the root README and all seven Web Interface Guides with bounded output cycles, complete cycle-transition history and the first concrete provider action supplied by Water Meter 1.2.1.

Documented guarded Automation Rules actions supplied by Venetian Blind, Water Tank Monitor, Current Loop Tanks Monitor and OSPy Backup in the root README and all seven Web Interface Guides.

(Martin Pihrt)<br/>
Machine-translated the German, Polish, Russian and Serbian language catalogs from English. This was only a bulk mechanical translation: the resulting wording was not linguistically or contextually reviewed and was not syntax-checked or tested in a running OSPy interface. Incorrect terminology, grammar or text placement may therefore remain and should be reported or corrected by native speakers.

## August 22 2026
-----------
(Martin Pihrt)<br/>
Added a validated provider-action execution entry point for actions explicitly declared through `ospy.provider.v1`. Automation Rules 1.1 can use it without directly importing provider internals; undeclared actions, stopped providers, non-object parameters and non-JSON results are rejected. Updated the Automation Rules overview in the root README and all seven Web Interface Guides.

(Martin Pihrt)<br/>
Added a cached background **Operating system health** row at the bottom of Diagnostics → System status. The failure-contained Linux check verifies the root filesystem mount mode, disk space, inodes, a small synchronized write/read probe, accessible EXT4 metadata and SD identity, Raspberry Pi undervoltage and throttling, CPU temperature, memory, load, failed systemd services and bounded kernel evidence of MMC, I/O, EXT4, read-only remount, panic, lockup and out-of-memory failures. Missing commands, insufficient journal or device permissions, timeouts and unexpected exceptions are isolated and reported without blocking the web request or stopping OSPy. The check is read-only apart from its temporary write probe, never invokes sudo or filesystem repair, runs at most every ten minutes and documents safe offline fsck guidance. Added regression tests, root documentation and all seven Web Interface Guides.

## August 21 2026
-----------
(Martin Pihrt)<br/>
Added the internal read-only `ospy.provider.v1` contract for monitoring plug-ins. OSPy now validates stable JSON formats for values, events, actions and alerts, discovers declared providers, isolates provider failures and collects detached cached snapshots for future Automation Rules and Irrigation Safety stages. Added the contract reference and automated validation, type, timestamp and failure-isolation tests. Existing plug-in behavior is unchanged.

(Martin Pihrt)<br/>
Added a dedicated `automation` mobile push category and a read-only Mobile API endpoint for configured service outages. The native application can now filter and localize Automation Rules events independently, display the actual rule name and show active, scheduled and ended outages in its System tab. Added the Automation Rules overview to the root README and all seven Web Interface Guides. Existing `.pot`, `.po` and `.mo` files were not modified.

## August 17 2026
-----------
(Martin Pihrt)<br/>
Extended the existing program editor and scheduler with native calendar rules: allowed months and season shortcuts, odd/even calendar dates, selected days of month, exact and annual excluded periods, public-holiday exclusions and persistent global service outages. Weather location lookup now retains the detected country for the locally installed `holidays` library, with an optional administrator override. Added native sunrise and sunset program types that obtain astronomical values from the enabled Sunrise and Sunset plug-in, support signed offsets, earliest/latest start windows and clamp-or-skip behavior, and retain their saved definition when the provider is unavailable. Manual Run Now remains available during calendar blocks and service outages. Extended Mobile API v1, installer dependencies, regression tests, the program reference, root documentation and all seven Web Interface Guides. New interface text uses the existing gettext calls; `.pot`, `.po` and `.mo` files were intentionally left unchanged.

(Martin Pihrt)<br/>
Added compatibility with the `CountryHoliday` API provided by Debian's `python3-holidays` 0.10.1 package. Newer releases continue to use `country_holidays`; an unsupported or damaged holiday library now marks the calendar unavailable and logs the error instead of breaking the program editor.

(Martin Pihrt)<br/>
Localized blocked-run reasons on the Home timeline, including disabled scheduler and service outage, while retaining stable machine codes in the JSON response. Weather location details on the administrator and user Home pages now also show the detected country code and region when available.

(Martin Pihrt)<br/>
Added gettext-backed hover help throughout the program editor. Basic settings, station selection, recurrence, solar constraints, calendar rules, graphical interval grids and preferred weather execution moments now explain the expected value or interaction without changing saved program behavior.

(Daniel Hošek)<br/>
Fixed the Home water-balance calculation so enabled weather data from the selected Open-Meteo, CHMI or Stormglass provider is used without requiring the removed legacy Dark Sky API key. Daily evapotranspiration, recorded rain and forecast rain now reach station balances again; provider failures continue to use the existing logged fallback path. Balance API failures are now logged and returned as an explicit server error, and all Home page variants show an in-page error instead of silently leaving an empty chart. Updated the water-balance explanation in all seven Web Interface Guides.

(Martin Pihrt)<br/>
Extended the Mobile API run log with an OSPy-local calendar-date filter so the Android Home screen can show Yesterday from actual completed station history while Today and Tomorrow remain schedule views. The Android controls now use switch-style Scheduler and Operating mode selectors, and scheduler-disabled timeline reasons are localized instead of displaying the raw API value. Updated every supported Android language, Mobile API documentation and regression coverage.

## August 13 2026
-----------
(Martin Pihrt)<br/>
Extended Mobile API v1 and the Android client with the same user water-level adjustment and one-time program-group postponement controls as the OSPy web interface. Program responses and atomic create/update requests now preserve validated `group_id`, `/program-groups` exposes membership, next runs and active postponements, and dedicated control endpoints create or cancel postponements using the scheduler's existing safety rules. Fixed serialization of real scheduled group runs so `/program-groups` no longer returns an internal server error when a group has a forthcoming run. Fixed concurrent mobile authentication so normal refresh-token rotation no longer revokes short-lived access tokens already used by foreground, notification and push-registration requests, while logout, renewed pairing and device revocation still invalidate access immediately. Updated OpenAPI, the complete Mobile API reference, root/API documentation, Android README and all five Android translations, increased the Android application to 0.3.21 (28), and added server and client regression coverage.

Added an optional bounded duration to direct Mobile API station starts. Android can now start a station indefinitely with a short tap or open a localized minutes-and-seconds dialog with a long press; timed runs stop through the normal scheduler path and expose a live remaining-time countdown. Updated OpenAPI and the Mobile API reference and added duration validation regression tests.

## August 11 2026
-----------
(Martin Pihrt)<br/>
Modernized additional-user administration with a responsive account overview, role and 2FA badges, accessible account forms, safer destructive actions and a protected per-user security reset. Fixed existing-user password changes, optional password preservation during editing, duplicate-name validation, role validation, error reporting and partial writes after failed validation. The original built-in administrator and its global 2FA storage remain unchanged for backward compatibility; every additional user now has independent optional TOTP or e-mail verification and backup codes, while older records load with 2FA disabled without migration. The signed-in account can configure its own security from the common header, and additional administrators can no longer modify the built-in administrator's 2FA. Changing passwords, account identity or 2FA revokes remembered browser logins. Added regression coverage and updated all seven Web Interface Guides.

Expanded Diagnostics → **How OSPy works**. The login diagram now distinguishes the legacy built-in administrator settings from independent additional-user 2FA. Two new interactive diagrams explain direct Android communication with Mobile API v1 and the separate asynchronous push path from an OSPy event through the signed HTTPS relay, Firebase Cloud Messaging and Android background delivery. Updated the root documentation and all seven Web Interface Guides with both mobile paths.

Prepared duplicate-free mobile re-authentication for Android 0.3.18 (25). The Android client now sends the persistent identity of a saved installation when pairing again, reuses the same identity when the same normalized address and user are added again, and offers a localized **Sign in again** action. OSPy replaces the old token session and updates the existing paired-device row. Application updates and renewed login therefore keep one device record, while an application reinstall or a genuinely new phone creates a new identity.

Added a localized link to the official OSPy Android application in Google Play to the common footer on every authenticated OSPy page.

Added safe cleanup of paired-device history. Active devices still have to be revoked first so their refresh tokens and push subscription are invalidated. An administrator can then permanently delete one revoked record or all revoked records together; forged deletion requests cannot remove active devices. The push relay field is now prefilled with the official OSPy relay URL while push delivery remains disabled by default and the value remains editable. Added storage, API and template regression coverage and updated the root and API documentation. New gettext source calls are documented for translation and the existing `.pot`, `.po` and `.mo` catalogs are left unchanged.

## August 10 2026
-----------
(Martin Pihrt)<br/>
Added complete OSPy-side support for immediate native mobile push notifications. Options now contains a **Mobile applications** card between **Users** and **Security**, with an administrator page for the HTTPS relay, paired-device status, per-device notification categories, test delivery, push unregistration and full device revocation. Added installation-scoped subscriptions linked to the existing paired-device database, redacted administration/API responses, automatic cleanup on revocation and authenticated HMAC-SHA256 relay requests without storing Firebase credentials or FCM tokens in OSPy. Notification delivery uses a bounded daemon queue and records delivery results, so a relay or Internet outage cannot block irrigation scheduling or output control.

Added one-time refresh-token recovery for the short interruption window between server-side rotation and durable Android storage. A Google Play update or operating-system process termination in that window no longer leaves a visible saved installation with an unusable session; a replayed old token is accepted only once within five minutes, while logout, device revocation, expiry and later replay remain rejected.

Extended Mobile API v1 with push discovery, registration, preference, test and unregister endpoints and advertised the `push_notifications` capability. Documented the exact mobile/relay registration flow, category identifiers, signed Cloud Run relay contract and security boundaries. Added API, storage, signature, revocation and template regression tests and updated the root/API README files and all seven Web Interface Guides. Gettext source calls were added for the new interface; `.pot`, `.po` and `.mo` catalogs were intentionally left unchanged for the translation workflow.

System download backups now create and verify a transactionally consistent SQLite snapshot of the Mobile API database instead of copying a potentially active database file directly. The backup manifest records its schema and credential-bearing status. Restoring the backup therefore safely preserves mobile pairing, hashed refresh tokens, relay configuration and push signing secrets; downloaded backup archives must be protected as sensitive credentials.

Improved Cloudflare remote-access installation and footer discovery. Cloudflare Quick Tunnel now probes the running local OSPy service and selects `http://127.0.0.1:8080` or `https://127.0.0.1:8080 --no-tls-verify`, preventing a local HTTPS installation from producing a 502 response. Managed Cloudflare Tunnel setup requests and validates the user's public hostname, stores only its normalized HTTPS URL in `/etc/ospy/cloudflare_public_url`, never stores the Tunnel token in OSPy and preserves an already active `cloudflared.service`. The footer recognizes both managed and Quick services, gives a valid active managed URL priority and otherwise safely falls back to the current strict `https://*.trycloudflare.com` address. Updated the clean-installation guide and offline regression coverage; all hostnames in source and documentation remain generic user-supplied examples.

## August 9 2026
-----------
(Martin Pihrt)<br/>
Energy Meter v1.0.1 adds multi-meter electricity and photovoltaic monitoring with direct local Shelly RPC as the recommended source and Shelly Cloud Integration as an optional source. It records L1–L3 and total import/export, preserves counter baselines across restart and meter replacement, calculates daily/monthly/yearly energy, tariffs, cost, feed-in income, house consumption, self-consumption, independence and solar savings, and provides local JSON or optional SQL history, CSV, responsive graphs, Home data, diagnostics and mobile API cards. Version 1.0.1 also fixes web template block indentation so settings and empty history render completely, keeps the OSPy footer outside the history table and aligns the framing with Wind Speed Monitor. Shelly Cloud Integration v1.0.3 now exposes active returned-energy counters for three-phase meters. Updated the plug-in lists and Energy Meter behavior in all seven Web Interface Guides.


## August 8 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Extended the clean OSPy installer with selectable remote-access modes. The installer can now keep OSPy local-only, configure a managed Cloudflare Tunnel with a custom domain, create a temporary Cloudflare Quick Tunnel without a domain, provide private HTTPS access through Tailscale Serve, or publish OSPy through Tailscale Funnel. Each mode includes an interactive explanation of its security model, account/domain requirements, HTTPS termination and public/private exposure. Cloudflare and Tailscale act as reverse proxies to the local `http://127.0.0.1:8080` OSPy service, so OSPy does not require its own TLS certificate when a tunnel is used. Added automatic `cloudflared`/Tailscale installation, systemd startup, tunnel-status reporting and safe handling of existing configurations.

Updated the clean-installation documentation with detailed descriptions of all remote-access modes, HTTPS and certificate behavior, domain and account requirements, Cloudflare Access guidance, test-only Quick Tunnel behavior, Tailscale Serve/Funnel differences and a selection table for choosing the appropriate mode.

While `ospy-cloudflared-quick.service` is installed and active and a valid `https://*.trycloudflare.com` address is present in its journal, OSPy also shows the current Quick Tunnel address as a clickable **Cloudflare Quick Tunnel** link in the footer. If the service is missing, inactive, unreadable or no valid Quick Tunnel address is available, the footer does not show the link.

(Martin Pihrt)<br/>
Fixed the Mobile API v1 program enable/disable partial update so it changes only the boolean `enabled` field and never rebuilds or partially mutates the live schedule. Non-boolean values are rejected before any change. Added regression coverage for both the successful atomic update and rejected invalid input, and clarified program creation and partial-update behavior in the Mobile API reference.

Made all Mobile API v1 program creation and full updates atomic by validating and building the complete schedule on a detached program before changing the live configuration. Added strict validation for all seven supported scheduling types, stable type-specific editor kinds, detailed rejection reasons and regression coverage preventing failed edits from renaming or converting an existing program. Expanded the Mobile API reference with the exact `type_data` shape for every program type. The Android client now selects a type before creating a program, preserves the type of existing programs, presents a matching native form for each scheduling model, reports a localized reason when saving fails, and increases its version to 0.3.14 (21). Completed the schedule-type chapter in all seven Web Interface Guides with practical descriptions of every program type and field, graphical interval editing, repeated-cycle anchoring, custom schedules and weather-based execution priorities.

Updated the Android mobile client to preserve the newest rotating refresh token when installation metadata is edited, localize structured API, authentication and network failures, render server notifications from stable notification codes, probe saved installations concurrently at startup, create and configure new irrigation programs, and localize System Update plug-in metrics and state values.

Corrected missing, fuzzy or meaningfully incorrect irrigation-notification translations in the German, Polish, Russian, Slovak and Serbian source catalogs. Updated all seven Web Interface Guides to match the current plug-in directory structure, including `plugin.json`, static and script routes, Help discovery and legacy-manifest compatibility. Expanded the Mobile API reference with client-side error and notification localization guidance.


August 7 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Fixed legacy backup restoration where older backups storing weather_lat or weather_lon as empty dictionaries were rejected as invalid settings, causing OSPy to start as a clean installation after restore.

(Martin Pihrt)<br/>
Water Meter v1.1.1 fixes an enabled meter remaining at zero after a PCF8583 setup or block-read failure. It reads exactly three counter bytes from registers `0x01–0x03`, closes and retries the bus automatically, safely reinitializes after settings changes and displays the active I2C error on the overview. Updated both README files, in-app help and all seven Web Interface Guides.

(Martin Pihrt)<br/>
Water Meter v1.1.0 now uses uninterrupted one-second flow measurements and separates its responsive live overview from configuration. It adds current `l/s` and equivalent `l/min`, current-minute/current-hour/total consumption, local JSON and optional SQL logging, selectable history source, seconds-based interval, zero-flow filtering, bounded or unlimited retention, CSV download, a flow graph, an optional Home value and mobile API v1 cards with bounded history. Updated both README files, in-app help and all seven Web Interface Guides.

(Martin Pihrt)<br/>
Extended plug-in compatibility manifests with selectable I2C resources. Plug-ins that can use one of several addresses are now installed from the official repository or a custom ZIP when a distinct assignment exists, instead of being treated as if they occupied every alternative simultaneously. Added helpers that select a free address during activation and return a translated validation error before settings can assign an address already used by another enabled plug-in. Added manifest, allocation, stored-option and fallback regression coverage, updated the plug-in developer and test guides, and documented the behavior in all seven Web Interface Guides.

Wind Speed Monitor v1.1.8 and Water Meter v1.0.2 now display a selectable-I2C address conflict as a red status bar directly on the settings page instead of opening a standalone HTTP 400 error page. Rejected submissions keep all preceding settings and expose the message with alert semantics for assistive technology. Updated both plug-in README and in-app help documents, the plug-in changelog and all seven Web Interface Guides.

August 6 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Updated the Czech translation.

Expanded the documented Mobile API v1 plug-in telemetry contract for system, display, e-mail, MQTT, thermostat, statistics, backup and update plug-ins. Clarified that empty series are not charts, documented the exact backup-list and raw ZIP-download contract, and described safe installation of the already selected System Update channel for native clients.

Corrected the Home timeline status for a station started directly through Mobile API v1. A physically active station without a scheduler interval is now shown as **On** instead of the contradictory green **Off** row. Clarified the live plug-in mobile-data contract, current chart-point behavior and dynamic water-meter units in the Mobile API reference, and added regression coverage.

July 30 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Updated the Czech translation.

Corrected the Mobile API daily schedule so `date=today` returns only intervals overlapping the current local day and cannot include old completed scheduler history. Expanded the plug-in mobile-data contract with stable metric IDs, bounded current images, chart legends and time-range guidance, and added regression coverage for the daily timeline.

**First version mobile app (for OSPy ver 3.0.311+)**<br/>
The application communicates directly with your own OSPy installation via a secure and versioned JSON API. It does not use an intermediate server or cloud service.

Main functions:
• connection to multiple OSPy installations, such as Cottage, House or Greenhouse
• overview of the current status of the irrigation system
• start and stop individual stations
• immediate shutdown of all stations
• control of the scheduler, manual mode and rain delay
• display and launch of irrigation programs
• monitoring of sensors and their current values
• switching on and off of supported sensors
• overview of weather and forecasts
• display of system events and records
• overview of diagnostics and system status
• overview of installed extensions
• switching on and off of supported extensions
• notifications of important events
• support for HTTPS and two-step verification
• ability to connect to a local installation with its own certificate

To use the application, a compatible OSPy installation with an active **Mobile API v1 is required**.

July 29 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Extended Mobile API v1 and the Android client with a normalized scheduler timeline, richer program descriptions and native program editing, separate event and station logs, and optional read-only operating cards and charts for official plug-ins. Home now uses the live irrigation timeline instead of duplicating the Weather screen. Added live refresh hints, regression tests and the complete wire contract to the API reference.

Extended Mobile API v1 with a control-scoped global irrigation resource for the scheduler, manual mode and rain delay. Sensor responses now retain their legacy raw fields while adding a stable typed `display` contract containing the relevant reading, unit, connection, firmware, communication and address data. Updated the detailed API reference and regression coverage for both contracts. Made plug-in settings safe across live plug-in module replacement and serialized plug-in start, stop and reload operations within one OSPy process. This prevents stale `PluginOptions` instances from failing with `super(type, obj)` and prevents concurrent requests from starting the same plug-in twice.

Made the mobile API Home and Sensors resources resilient to optional subsystem failures. A weather-provider, water-level calculation, station-property or individual sensor-field error no longer discards the complete JSON response; valid data remains available and the affected resource reports a structured warning or field error. Added regression tests and documented the partial-response contract for native clients.

Corrected the mobile Home rain state to report only an active rain block and added its remaining seconds. Directly started stations now report an unknown remaining time instead of a misleading zero. Sensor enumeration uses a finite passive snapshot, preventing the legacy collection's non-terminating sequence behavior from freezing OSPy. Serialized plug-in import and protection so the background checker cannot replace a starting plug-in with a stopped proxy. Plugin Manager now accepts only valid Python package directories and ignores runtime data or rotated log files such as `diagnostic.log.1`.

Expanded the Mobile API v1 reference with exact current request and response examples for discovery, login, Home, stations, programs, run-once, sensors, weather, logs, diagnostics, plug-ins, notification cursors and asynchronous operations. Documented stable versus localized fields, the `remaining_seconds` states, pagination, partial sensor fields and validation errors.

July 28 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Updated the Czech translation.

Added the stable, versioned `/api/v1` JSON API for native mobile clients while preserving the existing `/api`. It provides capability discovery, short-lived signed access tokens, rotating and revocable refresh tokens, administrator 2FA, paired-device management and explicit read, control, configuration, plug-in, backup, update and system scopes. Native resources cover Home status, stations and masters, programs, run-once irrigation, sensors and history, weather, logs, diagnostics, notifications, plug-in health and optional JSON-only plug-in contributions, backups, System Update, restart/reboot/poweroff and persistent operation results. Replayable Server-Sent Events have a polling fallback, responses use consistent request IDs and error envelopes, and an OpenAPI description is built in. Added an API reference to Help and all seven Web Interface Guides plus isolated authentication, scope, rotation, notification, operation and plug-in-contract tests.

Expanded the Home forecast to use the provider's day/night value and the complete WMO weather-code set. Stormglass daylight is calculated from the configured coordinates and date instead of fixed clock hours. Added dedicated moon variants for clear, mainly clear and partly cloudy nights, plus separate icons and descriptions for drizzle, freezing drizzle, freezing rain, snow grains, rain showers, snow showers and thunderstorms with hail.

Made Plugin Manager open without waiting for a GitHub repository download. Repository checks are now queued to the existing background worker automatically when the page opens; a live summary at the top reports loading, failure, all-current state, or the number and directly linked names of available updates. Cached repository metadata remains readable while a new ZIP is downloading, the Home update-status API no longer waits for that download lock, repeated plug-in pre-activation scans are cached until installation or update, and the manual check action is asynchronous. Added day/night and complete WMO mapping tests, non-blocking repository and worker-wakeup tests, web-route coverage, and updated all seven Web Interface Guides.

Compacted each Plugin Manager row by placing manifest metadata, compatibility, permission approval and the pre-activation test inside one collapsed technical-details section with a concise status summary. Returning to the manager after enabling, disabling or approving a plug-in no longer starts another repository download when cached data already exists. Added bulk approval of all currently declared permissions and a source-confirmed Update All action that updates only installed plug-ins with detected changes, reuses the downloaded repository archive, and never installs unrelated repository plug-ins. Added bulk-selection, update filtering and web-route regression tests and updated all seven Web Interface Guides.

Standardized the author credit in the current and archived changelog from the account name to **Martin Pihrt**.

July 27 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Updated the Czech translation.

Plug-in CHMI v1.0.2
Corrected the animated radar location readout so every displayed frame shows the exact RGB value of the location pixel even when it is below the rain threshold. Added a color sample, per-frame rain/no-rain result and the surrounding detection-area statistics. The city-wide “no rain in any city” message is now produced only when “Where it is raining” analysis is enabled. Moved CHMI page styling from the template to a dedicated CSS file and added radar-pixel regression tests.

Plug-in Wind Speed Monitor v1.1.0
Split the plug-in into a live overview and a dedicated settings page. The overview now refreshes current speed, maximum, status and a one-minute rising/steady/falling trend through JSON without reloading, while retaining the selectable history graph. Fixed decimal calibration and threshold fields so both decimal points and commas are accepted. Reworked PCF8583 measurement to validate event-counter mode and BCD digits, read registers 0x01–0x03 directly, and divide pulses by the actual monotonic measurement duration instead of an assumed ten seconds, preventing shared-I2C wait time from producing false speed spikes. Added an enabled-by-default configurable plausibility ceiling, consecutive confirmation for station/e-mail safety actions, rejected-reading isolation, bounded rotating I2C diagnostic logging with display/download/delete controls, expanded health details, external responsive CSS, updated help/README, and automated calculation and validation tests.

July 26 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Updated the Czech translation.

Plug-in Weather-based Water Level v1.1.0. Added a calculation-method selector with the backward-compatible multi-day weather balance, configurable Zimmerman calculation and full FAO-56 ETo mode using OSPy's weather-provider or fallback ETo. Added method-specific settings and calculation details, safe neutral/stale-result handling, method-aware diagnostics, responsive external CSS, formulas and operating guidance in the plug-in help and README, and automated formula regression tests. Corrected the original method's relative-humidity handling by converting OSPy's normalized 0–1 value to percent before applying the humidity factor.

July 24 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Updated the Czech translation.

Eliminated a lock-order deadlock between watering-run logs and the settings database that could become visible during verified SQLite dual-write: the scheduler, settings writer and HTTPS request threads could wait on one another, freezing the web interface while an output remained active. Run, e-mail and event logs now copy their data under their own lock and coalesce persistent snapshots in a dedicated worker after releasing that lock. Physical station and master output writes complete before any plug-in notification; station commands and the separate master-relay output are serialized around only the short hardware write. Output notifications and scheduler-originated rain, rain-delay, Internet and periodic notifications use separate bounded workers, so slow SMTP, MQTT, database or other plug-in callbacks cannot delay schedule processing or relay shutdown. Diagnostics reports pending, delayed and failed plug-in notifications for both outputs and the scheduler. Added regression tests for lock ordering, serialized hardware commands, non-blocking physical master shutdown and non-blocking scheduler notifications, plus repository-wide safety checks for all official plug-ins.

July 22 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Expanded **How OSPy works** from fourteen to twenty-five localized interactive diagrams. Added irrigation priority and concurrency, rain and water-balance decisions, the output-hardware command path and its physical-feedback limitation, user-role authorization, Events/incidents/debug layers, notification delivery, ordered startup and shutdown, detailed plug-in permission approval, the complete sensor lifecycle, safe LAN/Internet exposure, and the guarded clean-installation process. The installation diagram follows the real stable-branch installer through platform and Python checks, non-destructive existing-checkout handling, dependencies, SQLite integrity, the versioned systemd service, first startup and generated-password replacement. Updated all seven Web Interface Guides and expanded regression coverage.

Expanded **How OSPy works** from nine to fourteen interactive diagrams. Five new localized security topics explain the protected web-request and role-authorization path, HTTPS certificate selection and TLS failures, password and two-factor login with TOTP/e-mail/backup codes, session/CSRF/remember-me token lifecycles, and API plus sensor authentication with throttling, roles, optional CSRF and CORS. Related nodes link directly to Login, Options, 2FA, Events, Sensors and the e-mail plug-in. Added regression coverage, made the pinned Mermaid integrity check stable across Windows and Linux line endings, and updated all seven Web Interface Guides.

Updated the Czech translation catalog for the latest Diagnostics diagrams, Help PDF export and related interface strings.

Added a collapsible **How OSPy works** section to Diagnostics with nine localized interactive flow diagrams covering programs and scheduling, station-start decisions, master sequencing, weather, sensors, the plug-in lifecycle, safe updates, settings storage and recovery, and backup and restore. The pinned Mermaid 10.9.6 renderer and MIT license are stored locally, use strict rendering, and require no Internet connection. The interface provides a topic selector, color legend, related-page links, keyboard-accessible linked nodes, zoom, full-width view, printing, and SVG/PNG export in all three themes. Added dependency-integrity, rendering-configuration, topic, theme and export regression tests and updated all seven Web Interface Guides.

Corrected the floating Help PDF icon so its red document badge clearly displays the complete `PDF` abbreviation.

Added a floating PDF icon to administrator and user Help pages. It opens a print-ready copy of the currently selected Markdown help article and invokes the browser print dialog so that article can be saved as a PDF without adding server-side PDF dependencies. Added print layout styling for all three themes and regression coverage.

Run-once audit events now list the actual selected station names instead of only their count. This removes the misleading case where a run of station 09 was logged as irrigation for "1 station" and could be read as station 1. Added route-level regression coverage.

Diagnostics Open actions now link Languages directly to help section 2 and Backup directly to the expanded System Backup card in Options instead of opening the top of either page. Added regression coverage for both navigation targets.

Added a read-only **Languages** row to Diagnostics. It compares every configured language catalog with the current translation template and displays the translated percentage and exact missing-string count for each language. Complete catalogs are green, catalogs with at least 80 percent coverage are yellow, and catalogs below 80 percent are red. Translation completeness is informational: it does not change the overall system-health result and never opens the diagnostic error modal. Catalog parsing is cached by file revision, modifies no POT, PO or MO file, and is covered by parser, threshold, missing-catalog and cache-invalidation tests. Updated all seven Web Interface Guides.

Completed the existing `showOnTimeline` live-data path. Administrator, user and public Home pages now refresh station-associated plug-in values from `/plugindata` instead of embedding a stale page-load snapshot, match values by station identifier rather than plug-in-list position, and display them beside every active station including masters. Manual-mode administrator and user station rows receive the same live values. Empty or stopped values disappear on the next refresh, and existing footer plug-in data remains unchanged. Added rendering regression coverage and updated all seven Web Interface Guides.

Added backward-compatible administrator approval for plug-in permissions starting with OSPy 3.0.294. On the first upgraded start, every already installed plug-in, including disabled ones, is approved once so promotion to `master` cannot interrupt existing systems. New installations must be explicitly approved before plug-in code is imported; unchanged or reduced permissions remain approved, while newly requested permissions block activation and automatic updates until reviewed. Approval and revocation are synchronously persisted and recorded in the security event log, failed installations restore the previous approval, revocation disables the plug-in, and Diagnostics reports an enabled plug-in whose approval is missing. Plug-in management and ZIP/repository installation now show translated permission meanings and clear approve actions in all three themes. Added regression coverage and updated the plug-in developer guide, automated-test guide and all seven Web Interface Guides.

Kept the language selector inside the original System card after introducing the separate Settings storage card. Options categories are now guaranteed to form one contiguous section each, preventing a second identically named System card. Added regression coverage for duplicate category runs.

Added an explicitly selected **SQLite primary (beta)** settings-storage mode after the readiness gate is fully satisfied. Entering or leaving the mode creates a complete format-2 system backup, persists a verified strict dual-write snapshot and restarts OSPy. Startup accepts SQLite only with its atomic activation marker, schema-3 manifest, complete checksums, valid settings and all safety controls; any failure immediately loads the synchronized shelve/DBM fallback and reports the reason in Diagnostics. The interface keeps the choice disabled before readiness, the early language bootstrap follows the same guarded source selection, and primary-mode backups preserve and validate both SQLite and its marker while all older backup formats remain restorable. Added activation, startup, corruption-fallback, language, backup/restore, rendering and diagnostics regression coverage and updated all seven Web Interface Guides.

Moved the three experimental SQLite controls from the general System section into a dedicated collapsible **Settings storage** card in Options. The controls remain separate during beta validation so emergency recovery, verified reads and strict dual-write commits can each be disabled independently without changing stored data. Updated all seven Web Interface Guides and added a regression test that keeps only these three controls in the dedicated category.

Added persistent, non-authoritative SQLite migration evidence. OSPy now atomically records consecutive successful starts through the verified SQLite read path and consecutive successful strict dual-write commits; a failure resets only the affected streak and preserves its time and reason. Diagnostics displays both streaks and the last failure. The evidence file contains no settings and cannot influence startup, recovery or backend selection. Added atomic persistence, corrupt-status fallback and integration regression tests and updated all seven Web Interface Guides.

Prepared the early interface-language bootstrap for a future SQLite-primary mode without changing the current authority. It still opens shelve/DBM first and, only when verified SQLite reads are enabled, verifies the complete SQLite key and checksum set against that exact snapshot before decoding the single `lang` value. Any missing, legacy, divergent, corrupt or invalid SQLite copy falls back to the shelve language. Missing settings databases are now opened read-only and can no longer create an empty shelve file during the language probe. Added verified-read, corruption-fallback, disabled-path and no-file-creation tests and updated all seven Web Interface Guides.

Localized the displayed choices for the web theme, station-image source and back-to-top position. Their stable English internal values remain unchanged in the settings database for full compatibility across language changes and existing installations. Added a regression test for the value/label separation and updated all seven Web Interface Guides.

Added a summary **Settings storage mode** selector without enabling SQLite-primary operation. Compatible mode keeps all experimental controls off, Verification enables emergency recovery, verified reads and strict dual-write together, and any manually mixed switch combination is represented as Custom advanced settings. Existing installations infer the summary mode from their saved controls without changing them. Diagnostics reports the selected mode, the three advanced switches remain independently available, and tests cover legacy inference, profile application, custom combinations and rendering. Updated all seven Web Interface Guides.

Added a passive SQLite-primary beta-readiness gate without changing the active backend. Diagnostics now requires the complete verification profile and successful shadow, read, recovery, backup, restore-rehearsal and emergency-selection checks, plus five consecutive verified starts and twenty strict dual-write commits. It distinguishes blocking checks from evidence still being collected and cannot switch storage automatically; shelve/DBM remains authoritative. Storage-mode normalization now also covers controls changed outside the web form. Added readiness, localization and integration regression tests and updated all seven Web Interface Guides.

Introduced backup manifest format 2 as the prerequisite for an optional SQLite-primary mode. A live system backup now flushes pending settings and holds the settings lock, copies SQLite through its transactional Backup API, independently verifies the resulting schema-3 snapshot and records the authoritative backend, storage mode, SQLite schema and setting count. Restore repeats logical SQLite verification after extraction in addition to ZIP checksums and rejects inconsistent metadata or content. Manifest format 1 and legacy data-only backups remain supported. Added compatibility, snapshot and tampering regression tests and updated all seven Web Interface Guides.

July 21 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Introduced the first non-migrating settings-storage transition phase. OSPy still reads and writes the existing shelve/DBM settings files through a new storage interface; no SQLite settings file is created and no user data are converted. Diagnostics now passively reports the active backend and Python SQLite readiness without treating unavailable SQLite as a system failure. The clean installer verifies built-in SQLite support with an in-memory integrity check, and automated tests cover shelve compatibility, absence of SQLite filesystem writes and safe fallback when SQLite is unavailable. Updated the clean-install guide and all seven Web Interface Guides.

Added the second settings-storage transition phase: every successful shelve/DBM save now produces a non-authoritative SQLite shadow copy through a temporary file. OSPy atomically replaces it only after schema, key, serialized-value and SQLite integrity verification, and never reads it during startup. Shadow failure cannot block or invalidate the authoritative shelve save; Diagnostics reports synchronized, pending, unavailable or failed shadow state and keeps a shadow-only failure at warning severity. Added round-trip, corruption, atomic cleanup and forced-failure regression tests and updated all storage documentation.

Corrected the in-memory last-settings-save timestamp after an atomic database-directory replacement. Diagnostics now immediately shows the same successful save time as the SQLite shadow and database heartbeat, while a failed primary replacement leaves the previous timestamp unchanged.

Added the third settings-storage transition phase. SQLite shadow schema 2 stores a SHA-256 checksum beside every serialized value, verifies those checksums on disk and compares them with the authoritative shelve values at OSPy startup. The automatic comparison never unpickles shadow data and never uses SQLite to recover or start OSPy. Diagnostics distinguishes verified, diverged, damaged, pending and schema-upgrade states; every mismatch remains a warning while shelve stays authoritative. Existing schema 1 shadows are left unread and atomically replaced on the next successful settings save. Added matching, divergence, checksum-tampering, legacy-schema and authoritative-startup regression coverage and updated all seven Web Interface Guides.

Added the fourth settings-storage transition phase. After every key and SHA-256 checksum matches the authoritative shelve snapshot, OSPy performs a read-only dry-run decode and applies the normal settings validator to the reconstructed SQLite dictionary. The reconstructed values are discarded and never assigned to the running configuration; any decode or validation failure remains a warning while startup continues with shelve. Diagnostics now reports the SQLite read-test result, and tests prove both successful reconstruction and that checksum mismatch prevents every `pickle.loads` call. Updated all seven Web Interface Guides.

Run the guarded SQLite read test immediately after every successful atomic shadow replacement as well as during startup. This prevents a routine startup settings save from replacing a passed read-test result with a permanent “waiting for next start” state. A post-save read-test failure still leaves the primary shelve save valid and is covered by a dedicated regression test.

Added the fifth settings-storage transition phase. SQLite shadow schema 3 adds an independently verifiable manifest containing the exact record count and a checksum over the complete sorted key/checksum list, so removed or inserted rows are detected before decoding. OSPy now performs and discards full recovery dry runs for both the current shadow and the previous shadow in the backup directory, applies the normal settings validator and reports both results in Diagnostics. Recovery candidates are still never selected for startup; failure leaves shelve/DBM authoritative. Added current/backup recovery, deleted-row, pre-unpickle rejection and forced-recovery-failure tests and updated all seven Web Interface Guides.

Added the sixth settings-storage transition phase. At startup OSPy selects the first independently verified SQLite recovery candidate only for an isolated restore rehearsal, writes it into a temporary shelve/DBM directory, reopens and validates the result, compares every serialized setting and then removes the temporary directory. The active database and startup source are never modified; if the current SQLite copy is damaged, the rehearsal may test the verified backup while live settings still come from authoritative shelve. Diagnostics reports the candidate, record count and result, and any failure remains a warning. Added successful, backup-fallback and forced-failure regression tests and updated all seven Web Interface Guides.

Preserved the startup SQLite restore-rehearsal result across later routine settings saves, so Diagnostics continues to show the completed rehearsal instead of silently losing its status when the shadow-copy state is refreshed.

Added the seventh settings-storage transition phase: a read-only emergency-selection dry run records which independently verified SQLite candidate would be chosen if every shelve/DBM startup candidate were invalid. The current copy has priority and the verified backup is selected only when the current copy fails. The selected dictionary is deliberately discarded and never assigned to running options, including in the all-shelve-invalid test scenario. Diagnostics reports readiness, hypothetical source and record count, and routine saves preserve the startup result. Added current-priority, backup-fallback, all-shelve-invalid and status-retention tests and updated all seven Web Interface Guides.

Added the eighth settings-storage transition phase with explicitly opt-in emergency recovery, disabled by default. Enabling it in System options creates a non-secret atomic marker only after a schema-3 SQLite copy passes independent recovery verification; the verified SQLite dictionary must also contain the enabled option, so neither the marker nor the database can authorize recovery alone. Only when the normal current, temporary and backup shelve/DBM candidates are all invalid does OSPy rebuild and revalidate a shelve database in the temporary settings directory, preferring current SQLite and falling back to its verified backup. Existing current and backup directories are not overwritten by the recovery step, and normal persistence remains shelve/DBM. Disabling removes the marker before any database write and therefore fails closed even if that write fails. Diagnostics and startup recovery messages identify actual use or failure. Added default-off, dual-authorization, current/backup recovery, atomic marker and forced-write-failure tests and updated all seven Web Interface Guides.

Added the ninth settings-storage transition phase with an experimental verified SQLite read path, disabled by default. Even when enabled, OSPy first loads and validates shelve/DBM, compares the complete SQLite key and checksum set against that exact authoritative snapshot, independently decodes and validates every value, and only then assigns the equivalent reconstructed dictionary to the running options. Any missing copy, checksum difference, database error or decode/validation failure keeps the already loaded shelve values without interruption. Writes, atomic directory rotation and backups remain exclusively shelve/DBM with SQLite as the verified shadow. Diagnostics reports used, disabled or shelve-fallback state and preserves the startup result through routine saves. Added opt-in success, default-off, divergence, decode-failure and status-retention tests and updated all seven Web Interface Guides.

Added the tenth settings-storage transition phase with an experimental strict dual-write commit policy, disabled by default. When enabled, a settings transaction is allowed to replace the active directory only after both the temporary shelve/DBM database and its SQLite shadow have been written and independently verified. If SQLite is unavailable or its write or verification fails, OSPy removes the entire uncommitted temporary directory, leaves the previous active settings and last-save timestamp unchanged, and reports the normal settings-save problem. Disabling the option restores compatible shelve-first behavior. Successful strict commits remain readable through the verified SQLite read path, while shelve/DBM continues to be the persistence and backup format. Diagnostics reports the active commit policy. Added successful round-trip, forced SQLite failure, uncommitted-directory cleanup, reload and default-off tests and updated all seven Web Interface Guides.

Updated the Czech translation catalog with the complete SQLite storage readiness, shadow verification, guarded read-test and recovery dry-run status messages.

Added a shared weather-provider layer for OSPy and weather-aware plug-ins. Options now offer the key-free Open-Meteo automatic model, CHMI ALADIN through Open-Meteo, and the existing Stormglass service. Legacy installations with a saved Stormglass key retain Stormglass while keyless installations migrate to Open-Meteo; invalid provider values are rejected, cached data remain available during temporary failures, and providers never change silently.

Added a non-blocking three-card forecast to the Home weather section for the current time and approximately three and six hours ahead. It uses local SVG weather icons, shows temperature and precipitation, identifies the selected data source and last cache update, and is styled responsively in all three themes. Corrected the fallback evapotranspiration calculation to use atmospheric pressure instead of wind speed.

Added automated provider, migration, normalization, rendering and calculation coverage. Updated all seven Web Interface Guides with provider selection, compatibility, API-key, attribution, cache and Home forecast behavior.

Added revision-based cache invalidation to the active theme stylesheet and explicit intrinsic dimensions to Home forecast icons. After an OSPy update, browsers now load the matching CSS immediately and cannot render newly introduced SVG icons at their full document size while an older stylesheet is cached.

Hardened and simplified the clean Raspberry Pi OS/Debian installation path. The installer now requires Python 3.11 or newer, clones only the stable `master` branch, preserves existing checkouts, installs core dependencies from Debian packages, keeps MQTT and multimedia support optional, and no longer downloads or executes separate Astral, MySQL Connector or log2ram archives. It renders the versioned native systemd template with absolute paths, starts OSPy, verifies service health and prints recent service output on failure. Cancelling or deferring a reboot no longer reports a successful installation as failed. Updated the clean-install guide, service instructions and all seven Web Interface Guides, and added installer syntax, safety, dependency, service and documentation regression tests.

Updated the Czech translation catalog with the weather-provider selection, short-term Home forecast and related diagnostics messages.

Expanded GitHub Actions compatibility testing from the Raspberry Pi OS Python 3.11 baseline to a required Python 3.11 and latest stable Python 3.14 matrix. Both jobs run the same complete OSPy and official plug-in suite, fail independently and must succeed; the clean installer now warns only for versions newer than the tested range.

Fixed the local web.py compatibility fallback on Python 3.13 and newer, where the removed standard-library `cgi` module exposed a circular package import while loading `cgi_compat`. The web API now imports only the required `FieldStorage` class, preserves the original Python 3.11 path and includes a regression test that simulates a Python installation without `cgi`.

Fixed web.py template parsing on Python 3.14. The stricter tokenizer no longer rejects valid OSPy or plug-in templates when translated text or HTML immediately following a template expression contains an unmatched quote, and a trailing punctuation dot is no longer mistaken for attribute access. Added regression coverage and verified every OSPy and official plug-in template on Python 3.14 while retaining the Python 3.11 behavior.

Removed the remaining Python 3.14 invalid-escape `SyntaxWarning` messages from Wi-Fi signal parsing, the web.py debug page and bundled Blinker documentation strings without changing their runtime behavior. The complete Python source tree now compiles with `SyntaxWarning` promoted to an error on Python 3.14.

July 20 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Corrected the Czech Security check sensor-password warning and the System Update target commit label.

Updated the Czech translation catalog with the verified stable-release, exact commit, release notes and watchdog-protected rollback interface of System Update v1.2.4.

Made the verified stable-release regression tests feature-aware. OSPy CI can continue testing against the stable System Update plug-in from the plug-in `master` branch while the plug-in `beta` CI performs the full tag, interface and watchdog-protected rollback checks for v1.2.4. This preserves cross-repository stable compatibility without weakening coverage of the new beta implementation.

Added automated coverage and all seven Web Interface Guide descriptions for verified System Update releases. Only annotated semantic tags reachable from `origin/master` qualify as stable releases; the interface exposes exact current and target commits, tag notes and watchdog-protected rollback behavior. Tests verify tag filtering, external CSS use and the required backup-watchdog-Git operation order. Updated the Czech translation catalog.

Updated the Czech translation catalog. Added warning modal in plugins manage.

Added a thread-safe registry for active recoverable core problems so previously silent operational failures can be shown in Diagnostics with their component, occurrence count, technical cause, last occurrence, related page and a specific recovery recommendation. Settings callbacks, settings database writes, the regular 30-second event dispatcher and auto-login token permissions now report failures and automatically clear the warning after a successful retry. Expected compatibility fallbacks remain non-alarming, and the event log retains the detailed traceback for troubleshooting.

Added a persistent collapsible Incident history section to Diagnostics. It records when a core problem opens, repeats and resolves, distinguishes active, resolved and restart-interrupted incidents, provides client-side status filtering and refreshes independently through an administrator-only no-cache endpoint. History uses a validated size-limited JSON format, atomic replacement and bounded fields, retains at most 200 recent incidents, and does not duplicate full tracebacks. Added storage recovery, retention, route, rendering and template regression tests plus responsive styling in all three themes and documentation in all seven Web Interface Guides.

Updated the Czech translation catalog with the new security check and active core problem messages.

Replaced the Diagnostics tab-like buttons with compact collapsible section bars matching the Log page and added a passive Security check section. Administrators can compare Home network and Internet access recommendation profiles without changing settings. The checks cover active HTTPS, anonymous access, two-factor authentication, sensor API authentication, API CSRF protection, CORS scope, default or weak sensor passwords and globally guaranteed HTTP security headers; each result includes an explanation, a recommendation and a related link, while the sensor password is never exposed. Added an administrator-only no-cache JSON endpoint, profile and route regression tests, responsive styling in all three themes and documentation in all seven Web Interface Guides.

The plug-in update warning modal can now be dismissed with its header close button, by clicking outside the dialog or by pressing Escape. Keyboard activation of the close control is supported, and dismissal remains remembered for the current browser session. Made the System Update non-blocking restart regression test feature-aware so the OSPy beta CI remains compatible with the stable v1.2.2 helper while v1.2.3 continues to receive full coverage.

July 19 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Added regression coverage for queuing the post-rollback systemd restart without waiting for a legacy SysV stop job. A successful repository rollback must not be reported as failed merely because the generated service spends its full 30-second stop interval before restarting OSPy.

Fixed the legacy SysV OSPy service stop script so it targets only the PID recorded for OSPy. Its former executable-wide cleanup matched every `/usr/bin/python3` process and could kill unrelated Python services, including the external System Update rollback watchdog, after the 30-second stop timeout. Added regression coverage that prevents broad Python process matching from returning.

Updated the Czech translation catalog, including the current System Update watchdog, update-channel and diagnostics messages.

Added regression coverage for a completed System Update watchdog acknowledgement that is still awaiting external file cleanup. Diagnostics must treat a matching healthy-start acknowledgement as successful instead of continuing to report the plug-in as waiting.

Made the System Update test suite compatible with both the stable v1.1 plug-in and the v1.2 external-watchdog implementation. Shared update-channel tests now adapt to the available interface, while watchdog-specific tests run only when the tested plug-in provides the helper and acknowledgement functions. This removes the circular CI dependency between the OSPy and OSPy-plugins `master` and `beta` matrices without weakening watchdog validation.

July 18 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Added automated boot-failure recovery tests for System Update. The external watchdog is verified independently of the OSPy runtime, including scheduler and web-listener acknowledgement, timeout rollback, branch restoration, service restart, invalid-token rejection and immediate recovery when Git update steps fail.

Fixed completion of a system restore. Active web sessions are no longer included in new backups and are ignored when older archives are restored; the current session is invalidated before shutdown so the completed upload request cannot write to a closed session database. Users sign in again after OSPy restarts. Persistent-data validation now accepts the legitimate boolean and runtime value representations written by programs and sensors, preventing valid restored fields from being discarded with false incompatible-type warnings. Added regression tests and updated all seven Web Interface Guides.

Added manifest-declared plug-in dependencies and deterministic lifecycle ordering. Required dependencies must be installed and enabled; optional dependencies act as ordering hints when both plug-ins are enabled. Providers start before consumers and stop after them, direct starts follow the same rule, missing required runtime providers prevent the consumer from starting, and dependency cycles are reported without starting their members. Repository and ZIP validation understands dependencies included in the same bulk installation while a single consumer installation still requires its provider to be installed. Added isolated dependency parsing, compatibility, ordering, shutdown and cycle tests and updated the plug-in developer and all seven Web Interface Guides.

Added stable and test update channels for the official plug-in repository. Plug-in management defaults to `master`, allows an administrator to select `beta`, clearly shows the active source in both management and installation, clears downloaded repository data when the channel changes and applies the selection consistently to browsing, individual and bulk installation, manual updates, change history and automatic updates. Invalid saved channel values fail safely to `master`. Installed plug-in pages now display the manifest name and version above their content. Added automated coverage and updated the plug-in developer guide and all seven Web Interface Guides.

July 17 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Added branch-aware version labels for the new update channels. Builds checked out on `master` keep the normal numeric version, while the same revision on the `beta` branch is displayed with a `-beta` suffix throughout OSPy. Fast-forward promotion to `master` removes the suffix without changing the revision number. Added tests for master, beta, other branches and detached or unavailable Git state, and updated all seven Web Interface Guides.

Added GitHub Actions continuous integration for pushes and pull requests to the `beta` and `master` branches, with optional manual execution. The isolated Python 3.11 job uses the Node.js 24-compatible official GitHub actions, checks out the official OSPy-plugins repository, installs the normal OSPy Python dependencies and runs the complete automated test suite without contacting a running OSPy installation or irrigation hardware. Documented the hosted test behavior in the automated test guide. Updated the Czech OSPy translation.

Reworked system backup and restoration. New backups contain a versioned manifest with OSPy metadata, file sizes and SHA-256 checksums and include settings, system event data and station images while excluding SSL private keys, plug-in code and Python caches. Uploaded archives are bounded and checked for unsafe paths, links, encryption, duplicates, suspicious compression, undeclared files and checksum mismatches before staging. OSPy creates a pre-restore safety backup and atomically swaps verified data, restoring the previous directories if the swap fails; legacy data-only backups remain supported under the same ZIP safety checks. Backup downloads are streamed, restoration requires administrator confirmation, and the workflow is audited. The ten newest on-device safety backups are retained and listed in Options for download; the interface warns that system archives contain credentials and must be protected. Updated all seven Web Interface Guides and added isolated backup and restore regression tests.

Improved manual plug-in updates. Plug-in names remain white and readable on the yellow animated update highlight. An installed plug-in can now be manually updated from Plug-in management, its Changes page or Install new plug-in even when the available version currently reports a compatibility error, allowing an update to repair an older broken installation; an incompatible updated version is left disabled, while a fresh incompatible installation and an automatic incompatible update remain blocked. Added regression coverage for the distinction.

Fixed sensor loading after strict persistent-data validation exposed historic representations of the configured IP address and regulation output. Stored IPv4 octets and numeric strings are now migrated to validated canonical values. A configured sensor is identified by its stable MAC address and a valid IP reported by its packet automatically restores a lost address or follows a DHCP change; invalid addresses are rejected. New form values remain numeric, and both the sensor list and edit templates use the same representation. External-IP discovery now refreshes its cache in a background worker instead of blocking the scheduler and web requests for up to two network timeouts; this prevents healthy schedule calculation from being reported as unresponsive while an IP service is slow. Added regression tests for the migrations, MAC-based packet recovery, Sensors page rendering and non-blocking network refresh.

Hardened startup against damaged persistent data. Settings candidates are now opened read-only, always closed after validation, checked for core value types and critical startup bounds, and rejected in favor of the temporary or backup database when invalid. Invalid fields in stored program, station, sensor and other object records are ignored individually while safe defaults remain active; stale unknown fields are not restored. Malformed watering, e-mail and event log entries are discarded before rendering or scheduler use. The disposable web-session database removes unreadable entries or is recreated if its storage is damaged, and it now follows the isolated data directory used by automated tests. Settings recovery is recorded as a warning in the system event log. Added isolated recovery tests without modifying production data.

Added a coordinated, bounded shutdown lifecycle for OSPy. Scheduler, sensor, weather and plug-in repository workers now use cooperative stop events instead of unconditional infinite sleeps, all running plug-ins receive their existing stop callback within one shared shutdown window, and pending settings are written synchronously before databases close. Restart and shutdown stop accepting web work, prevent new scheduler activity, clear active runs and force station and master-relay outputs off both before and after plug-in callbacks. Threads that do not stop within the limit are logged without blocking process restart indefinitely. Added isolated tests for interruptible workers, output safety, shutdown ordering, idempotence and pending-settings persistence. Background weather activity is now disabled in the isolated test environment, and options cleanup drains an already running delayed writer before its temporary data directory is removed.

Added isolated sensor and weather recovery tests. The suite now verifies sensor offline timeout handling, recovery from a valid packet, malformed-packet isolation, weather location retries, response validation and reuse of the last valid cached weather value after a refresh failure. Weather location and Stormglass requests now have a bounded 15-second timeout, transient location failures preserve the last valid coordinates, failed location lookups are retried, and empty or explicit Stormglass error payloads are not cached as valid data. The tests do not contact sensors or Internet services. Updated the built-in automated test guide.

Expanded automated output and station safety coverage with an in-memory shift-register driver. Tests now verify activation, deactivation, clearing all outputs, sequential and parallel schedules, primary and secondary master relays, master on/off delays, immediate stop-all behavior and scheduler recovery after an output exception. Hardened station control so negative or out-of-range identifiers never address an output, disabled stations and master outputs cannot be started manually from Home or the API, and Stop All immediately disables the separate master relay as well as clearing automatic run state. Invalid API station starts now return `400 Bad Request`; the API documentation and built-in test guide describe the behavior.

Added isolated web-route integration tests that render the main administrator, plug-in management and plug-in installation pages through the real web.py dispatcher. The tests also cover the anonymous login page and redirect, administrator-only Diagnostics JSON, successful and failed Diagnostics responses, no-cache headers, unknown plug-in history, role rejection and CSRF enforcement before a state-changing handler runs. Device temperature, CPU, network, uptime and plug-in repository values are deterministic during rendering, so the tests do not access host hardware or external services. Updated the built-in automated test guide.

Prevented transient plug-in initialization states from opening a false Diagnostics error dialog on the Home page after an OSPy restart or update. A plug-in `health()` error now has to be reported by two consecutive Home checks, while a failed start, runtime exception, incompatible manifest or failed pre-activation test is still reported immediately. The Diagnostics page continues to show every current state without delay. Added regression tests for the failure classification.

Hardened plug-in ZIP installation before extraction. OSPy now rejects unsafe or non-portable paths, Unicode and case-insensitive duplicates, duplicate plug-in identifiers, symbolic links, special or encrypted entries, damaged archives, excessive compression ratios and bounded file, archive and expanded-size limits. Each plug-in is staged on the destination filesystem and installed atomically while preserving its `data` directory; a failed replacement or start restores the previous files and plug-in status. Added automated tests for rejected archives, no-write validation, data preservation and rollback, and documented the accepted ZIP structure and limits in all seven Web Interface Guides and the built-in plug-in developer and test guides.

Reduced transient HTTP 408 errors during Diagnostics refresh. Overlapping browser requests are suppressed, plug-in health checks are collected concurrently within one shared timeout, and their result is briefly cached for simultaneous diagnostics endpoints. A single transient timeout remains visible as an inline refresh status but no longer opens a persistent error dialog.

Added the optional **Diagnostics** setting for showing system-health errors to administrators on the Home page. The Home page uses the same red problem, details and possible-solution dialog as Diagnostics, polls without overlapping requests, and gives a health error priority over the existing update notification. Dismissing one notification no longer hides a different higher-priority notification. Added matching styles for all built-in themes and documented the option in all seven Web Interface Guides.

Expanded the isolated automated test suite with scheduler coverage for rain delay, manual run-once priority, station order, output-usage limits, station delay and program-group postponement; API security coverage for Basic authentication, brute-force locking, throttled security events, role permissions, optional CSRF and audited state changes; settings-database persistence, legacy-value migration, new defaults, date conversion and fallback checks; and a complete plug-in install, activation, health, restart, update, rollback and disable lifecycle. The lifecycle test found and fixed a rollback defect where a plug-in whose new version failed to start had its previous files restored but remained disabled. Expected test failures are contained without noisy console output, and all tests continue to run against temporary data while OSPy is active. Updated the Czech translation.

Serialized option mutations with database writes to prevent a concurrent timer save from failing with `dictionary changed size during iteration`. Added a regression test for the locking behavior.

July 16 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Updated active pihrt.com article links after the website migration from the former `/elektronika/` paths to the verified `/clanky/` addresses. The OSPy README and sensor firmware documentation now point to the current articles.

Extended the administrator Diagnostics page with separate **System status** and **Performance and processes** tabs. The new operational overview uses in-memory heartbeats from the scheduler, schedule calculation, sensor loop, weather loop and station-output writes, and also summarizes database accessibility, free disk space, enabled plug-in failures, e-mail readiness, internet connectivity and available backup files. Statuses are shown as OK, warning, error or not configured, with timestamps and direct links to the relevant settings pages. Output diagnostics explicitly distinguish a successful command write from unavailable physical relay feedback.

Added a backward-compatible optional `health()` interface for plug-ins. Plug-ins can report an OK, warning, error or unknown operational state with a short summary and details; missing health support is shown as not reported, while an exception or timeout from a health check is contained and displayed without stopping the plug-in or Diagnostics. The existing plug-in state, CPU statistics, thread information, restart actions and in-memory CPU history graphs remain available in **Performance and processes**, with the reported health added as a separate colored column. Plug-in warnings and errors are also included in the **System status** summary. Updated all seven language Web Interface Guides.

Added optional, backward-compatible `plugin.json` manifests. Schema version 1 provides plug-in identity, display name, menu label, version, description, author, homepage and license metadata without importing the plug-in. Existing `NAME` and `MENU` constants remain the fallback, invalid or oversized manifests are ignored safely, and the plug-in manager, installer and Diagnostics display available manifest versions and metadata. Reserved compatibility, dependency, hardware, permission and conflict sections are retained for subsequent validation work. Documented the manifest format for plug-in developers.

Added pre-activation plug-in compatibility validation using `plugin.json`. OSPy now checks declared minimum and maximum OSPy/Python versions, required Python modules, supported platforms, required GPIO/I2C availability, explicit plug-in conflicts and overlapping declared GPIO pins or I2C addresses. Incompatible plug-ins are not enabled, bulk activation skips them, warnings and blocking details are shown in Plug-in management and Diagnostics, and compatibility problems contribute to System status. Declared network, file, I2C, GPIO, e-mail, subprocess and system permissions are displayed to administrators but are not presented as an operating-system sandbox. Legacy plug-ins without a manifest remain compatible.

Added a common cooperative lifecycle for plug-in background threads. New plug-ins can obtain a shared runtime, start or register managed threads and use its stop event for interruptible waiting. OSPy sets the stop event before calling the existing plug-in `stop()`, waits for registered and detected plug-in threads within a bounded five-second shutdown period, reports threads that remain alive, and prevents a second plug-in instance from starting while an old thread is still running. Existing plug-ins retain their current `start()` and `stop()` interface, and Diagnostics distinguishes managed threads and displays pending stop requests.

Added an automatic static pre-activation test for plug-ins. Before importing or executing plug-in code, OSPy validates the plug-in directory, entry file and optional manifest, compiles every bounded Python source file, does not follow symbolic links, and verifies that manifest-based plug-ins declare `start()` and `stop()`. Legacy plug-ins without a manifest retain their existing lifecycle compatibility. Errors block individual and bulk activation; warnings, checked-file counts and details are displayed in Plug-in management and Diagnostics and contribute to System status. The test intentionally does not execute plug-in code or access its hardware.

Improved readability of compatibility, manifest and pre-activation information in Plug-in management. The information now uses theme-specific high-contrast status panels and badges that remain readable for both enabled and disabled plug-ins, including detailed warnings and errors. Fixed the pre-activation test incorrectly blocking legacy plug-ins such as System Information when they do not provide a `stop()` function.

Refined the Plug-in management visual hierarchy with a larger bold plug-in name and more compact compatibility and pre-activation panels.

Kept expanded plug-in health and error details open during automatic Diagnostics refreshes and after changing the plug-in sort order. Updated the Czech translation.

Shortened pre-activation and legacy compatibility summaries to avoid repeating the test or plug-in name already shown by the status badge, table heading or row.

Corrected external-IP reporting in Diagnostics and the footer by using a stable primary lookup service with the existing pihrt.com endpoint as a fallback, serializing concurrent refreshes and disabling browser caching for live diagnostics and footer JSON responses.

Diagnostics now opens a red error dialog when a system component or enabled plug-in reports an error. The dialog explains the detected problem, includes available details, suggests a possible corrective action and links to the related settings page. Repeated refreshes do not reopen a dismissed dialog unless the reported error changes. Long plug-in health details now wrap inside the Diagnostics table, and new controls expand or collapse all plug-in details at once.

Plug-ins with an available update are now highlighted across their entire Plug-in management row with a pulsing yellow background and a separate **Update available** badge. Reduced-motion browser settings keep the highlight visible without animation.

Refined the Diagnostics plug-in table for translated interfaces. It now uses smaller consistent typography, balanced fixed column widths and compact spacing. Informational health, compatibility and pre-activation states use flat lightly colored labels with a status border instead of button-like badges, while actual actions remain visually distinct buttons.

Added the first standard-library automated test suite for OSPy. It compiles every core web.py template, verifies that the documented pygettext inputs cover all project translation calls, runs extraction into a temporary POT without modifying translation catalogs, exercises valid and invalid plug-in manifest parsing, validates installed manifests, and can compile every plug-in template and require a valid manifest for every plug-in in an external OSPy-plugins checkout. The test guide is available directly from the built-in OSPy Help menu. Long Help paragraphs, links and code lines now wrap within the content area, while wide Markdown tables remain horizontally scrollable.

Plug-in compatibility is now evaluated from `plugin.json` inside the downloaded ZIP before any repository documentation or plug-in file is copied. The installation page shows compatible, warning and blocked states with detailed reasons, and disables installation of incompatible individual plug-ins. Bulk installation installs compatible plug-ins while reporting skipped ones, compatibility warnings remain installable, custom ZIP uploads follow the same rules, manual updates are blocked consistently from all plug-in pages, and automatic updates skip incompatible new versions. Missing, invalid or oversized manifests are installation errors. Automated tests cover the archive validation, no-write blocking, partial bulk installation, warning behavior and automatic-update protection. Updated the plug-in installation documentation in all seven language Web Interface Guides and the built-in plug-in developer README.

Isolated the automated test environment from a concurrently running OSPy service. Manifest tests now use a temporary data directory and suppress the plug-in repository background checker, preventing options database permission warnings, unintended weather activity and GPIO access while tests run under the normal service user. Updated the Czech translation.

July 15 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Expanded the user-facing Events log without changing the existing technical debug log. Event records now carry a backward-compatible severity and category, use colored textual severity badges, and can be filtered with a single category selector for irrigation, configuration, users and security, system and plug-ins, or sensors and conditions. Date and time columns no longer wrap, old saved records are normalized for display, and `events.csv` now includes Level and Category. Added operational and audit events for manual irrigation actions, blocked scheduled runs and their reasons, program and station configuration, login and two-factor failures with write throttling, user and password administration, system restart and shutdown requests, plug-in management and restart failures, and configured sensor events. Fixed previously saved program-group events being hidden by the old fixed checkbox filters. Documented the expanded Events log in all seven language Web Interface Guides.

Extended the Events log to authenticated API activity. Failed and temporarily blocked API authentication attempts are throttled and recorded as user/security warnings or errors, while state-changing API requests record station and program control, program and station configuration, system-option changes, station-log clearing, run-once scheduling, and restart or shutdown requests in their corresponding categories. Routine reads and successful per-request Basic authentication are intentionally not logged, preventing normal API polling from flooding persistent storage. Updated all seven language Web Interface Guides.

Updated the Czech OSPy translation.

July 14 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Fixed the Options page failing to open after the weather location picker update on systems where weather was disabled and latitude/longitude still contained the historical empty-dictionary defaults. Weather coordinates now use empty-string defaults, legacy saved dictionary values are normalized when settings are loaded, and the Options template safely formats coordinate values before adding them to the HTML.

Added a protected Feedback page linked by a new header button next to the OSPy system name. Signed-in administrators and users can prepare a bug report, improvement suggestion, or question; OSPy validates the form and opens a prefilled GitHub issue for review and submission under the user's GitHub account, without storing a GitHub access token. Reports can optionally include a previewed set of non-identifying OSPy version, operating-system, architecture, distribution, and Python details reused from anonymous usage statistics; system names, operator names, IP addresses, and usage-statistics identifiers are excluded. The page also links directly to existing GitHub Issues and GitHub Discussions. The form is CSRF-protected, uses a no-referrer policy, and supports all three themes and mobile layouts.

Updated the Czech OSPy translation. Restyled the Feedback system-information option as the standard green/red OSPy switch used by plug-in settings while preserving keyboard control, and added the existing i18n translation workflow README to the built-in OSPy Help menu as **Translation Guide (i18n)**.

July 12 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Separated 2FA setup into method-specific cards and explicit send, verify-and-activate, and disable actions so refreshing or revisiting setup cannot accidentally change the active method. Active TOTP and e-mail methods are now identified in Options, backup codes end with a Done action instead of another Save, and authenticator account labels start with the OSPy site name. The Home weather location card is now compact, transparent, and styled like the other dark-blue bordered sections.

Plug-in CPU history is now sampled in memory every minute by a background thread while OSPy is running, instead of collecting samples only while the Diagnostics page is open. Opening a 1-hour, 24-hour, or 7-day graph therefore immediately shows the available history since OSPy started; the samples are intentionally discarded on restart. The history panel now uses the shared rounded OSPy card style, including the correct border color for each theme and an exact full-width border-box layout.

Restored the visible rounded corners of the Diagnostics system and plug-in tables in all themes by moving their shared OSPy borders to full-width outer cards, where table cells cannot overwrite the rounded corners.

July 11 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Added optional two-factor authentication for the main administrator account. Settings now offer one mutually exclusive method: a TOTP authenticator application paired with a QR code, or a short-lived code sent immediately through the running E-mail Notifications SSL plug-in. Password verification and second-factor verification use separate session states, login and QR requests are CSRF-protected, legacy URL password authentication cannot bypass the second factor, remembered browser tokens are issued only after the second factor succeeds and are revoked when the method changes, attempts and challenge lifetime are limited, and one-time backup codes provide account recovery. TOTP verification uses the Python standard library; QR rendering is installed through the normal `python setup.py install` flow rather than a web-triggered package installer. Documented setup, operation, recovery, and dependency handling in all seven language Web Interface Guides. The local back_door.py recovery script now also disables 2FA, removes its secret and backup codes, and invalidates remembered and active web sessions so the generated recovery login works after losing the second factor; the main and service README files now document this emergency procedure. The same README files now document the standalone pre-start relay_test.py hardware-board test, including service shutdown, its all-relays behavior, load-disconnection warning, Ctrl+C cleanup, and normal OSPy restart. Replaced the inline program-group postponement date row with a focused modal date/time dialog, live old/new run preview, native mobile date/time controls, and responsive full-width mobile actions without changing postponement scheduling behavior. Log clearing now returns to the section that initiated the action, and changing event filters keeps the Events section open instead of reopening the Station log.

Added an interactive, mobile-friendly weather location picker to Options using a locally bundled Leaflet 1.9.4 library and correctly attributed OpenStreetMap tiles. Administrators can click an exact point or explicitly request the browser device location, review coordinates, and save them through the existing CSRF-protected Options form with server-side latitude/longitude validation. Manual coordinates are now authoritative for Stormglass and form part of its cache key, while editing the text location switches back to Nominatim search. Fixed the weather thread incorrectly forcing a successful location status after lookup failures. Replaced the technical Home weather line with a responsive location card, internal read-only map, admin edit shortcut, status, and collapsible coordinate details. Updated all seven language Web Interface Guides.

Updated the Czech OSPy translation. 2FA login is not 100% finished and will still be adjusted!

July 10 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Added in-memory CPU history to the Diagnostics page. Each plug-in now keeps a rolling one-week CPU usage history in RAM only, the CPU column includes a History button, and the diagnostics page can show a chart for the selected plug-in with 1 hour, 24 hour, and 7 day filters without writing diagnostic samples to disk. Added a secure one-time program group postponement action: an administrator can move each enabled program's nearest group run to a new date and start time while preserving run order, durations, and relative gaps without changing later regular schedules. Postponements survive service restarts, continue to respect scheduler, rain, station-delay, and output-usage rules, can be safely cancelled, and are protected by CSRF verification and server-side validation. Documented group postponement in all language Web Interface Guides. Fixed a race during remembered browser login that could randomly cause a redirect loop until the OSPy service was restarted, and prevented concurrent requests from recording the same remembered login multiple times in the event log. Updated the Czech OSPy translation.

July 09 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Improved the Diagnostics page layout with a wider system summary, clearer labels, grid lines in the plug-in table, and a corrected restart button label for plug-in restarts. Added a plug-in sort selector with CPU load as the default order, plus sorting by plug-in name or total CPU time. Diagnostics refresh errors are now cleared after a successful refresh, and the live diagnostics API reports controlled JSON errors instead of leaving the page with a stale warning. Added Diagnostics documentation to all Web Interface Guides, expanded the i18n README with step-by-step Poedit instructions, changed `pygettext.py` so HTML templates are scanned only for `_()` translation calls, preventing normal HTML/CSS markup from breaking POT generation, and updated the Czech OSPy translation. Refined the Programs page so program dividers sit below each program's action buttons, the run-order overview uses an orange dashed style distinct from action buttons, and run-order tooltips are available by keyboard focus or touch as well as mouse hover.

July 08 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Added an admin Diagnostics page linked from the footer, with live-refreshing system/process metrics, plug-in thread CPU diagnostics, links to plug-in pages and System Information when available, and a CSRF-protected restart action for running plug-ins. Fixed IP Cam home pictures so large cached JPG/GIF files stay as small station thumbnails while the click-through viewer opens a bounded preview. Hardened station image handling by replacing the old web-triggered `sudo pip install Pillow` command with a fixed `apt-get install -y python3-pil` call without shell execution, and by validating uploaded images through Pillow with decompression-bomb protection and safer error handling.

July 07 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Fixed plug-in repository document synchronization during plug-in install and update. OSPy now detects the real root of the GitHub plug-in archive and copies the repository README and CHANGELOG into the local `plugins` directory, so the Help page shows the current plug-in changelog after plug-in updates.

July 06 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Added a station picture source option for the home page so the existing station image display can continue using uploaded station images or, when selected, cached IP Cam JPG/GIF images through the core image endpoint with fallback to station images. If the IP Cam plug-in is not installed or has no cached image for a station, the home page falls back to the normal station image. The core image endpoint now handles this fallback directly, so the home page does not depend on the IP Cam plug-in route being available.
Clarified SSL certificate selection in all web interface manuals and the clean installation guide: a local own certificate now has priority, Let’s Encrypt is used otherwise, and enabling both HTTPS options no longer causes a silent HTTP fallback.
Improved home page countdown refresh reliability by adding timeouts and automatic retry to station status polling, and by calculating countdown timers from the real target time so they recover after browser throttling or a stalled request.
Added priority-aware I2C transaction scheduling so time-sensitive plug-ins can request high-priority bus access while display-only updates can run at lower priority.
Persisted plug-in rain delay blocks across OSPy restarts, so active delays set by extensions such as CHMI or tank monitors are restored when their remaining time has not expired.
Added the plug-in repository changelog to the Help page Plug-ins section when `plugins/CHANGELOG.md` is available, and copy the plug-in repository README and changelog into the local `plugins` directory during plug-in installs or updates.

July 04 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Added graph range buttons and date/time filtering to sensor graph pages, matching the graphical filtering controls used by plug-in charts. Synchronized the English, German, Polish, Russian, Serbian, and Slovak Web Interface Guide documents with the detailed Czech guide while preserving existing UI labels such as button names.

July 03 2026 (v3.0)
-----------
(Martin Pihrt)<br/>
Czech and Slovak language update. Fixed live home page plug-in data refresh so values are rebuilt from current plug-in runtime data instead of being updated by stale list positions. This prevents data from one plug-in being shown under another plug-in after a plug-in hides or clears its home/footer data. Updated the Thermostat plug-in so stopping a selected program also cancels matching Run-Now activity and turns off active stations belonging to that program. The Thermostat status log now clears the old disabled message when the plug-in is enabled again. Improved the login page reset session action so it closes, removes, and reopens the session database while OSPy is running, which can recover from a stuck session store without restarting OSPy. Improved the Programs page with a compact per-group run-order overview based on the scheduler output, added a divider below group action buttons, and replaced remaining checkboxes in the program editor with switch-style controls. Refined the program run-order overview with a label, a divider below the overview, and a non-green block color so it is visually distinct from action buttons.
