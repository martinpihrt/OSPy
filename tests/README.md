OSPy automated tests
====

Run the core tests from the OSPy root directory:

```bash
python3 -m unittest discover -s tests -v
```

The suite checks:

* executable isolated Bash scenarios for fresh virtual-environment preparation, existing service migration, repeat runs, custom configuration, restart loops and recovery without real apt/service changes;
* packaged PO/MO coverage across all seven languages, no fuzzy current messages and preserved formatting fields;
* MCP entries and runtime migration guidance in every localized Web Interface Guide;
* clean-installer Bash syntax, stable-branch checkout, preservation of existing installations, trusted Debian dependency sources, use of the versioned systemd template, service start verification and bounded restart behavior;
* installer remote-access selection and safety for **Local network only**, **Cloudflare Tunnel**, **Cloudflare Quick Tunnel**, **Tailscale Serve** and **Tailscale Funnel**, including automatic local HTTP/HTTPS origin detection, Quick Tunnel `--no-tls-verify` for local HTTPS, private/public mode distinction, managed public-hostname validation, Cloudflare token handling, official tunnel installation sources, systemd startup, and protection of existing Cloudflare/Tailscale configuration;
* remote-access documentation consistency between `ospy_setup.sh` and `ospy/docs/Clean_installation.md`, including HTTPS termination, domain requirements, temporary Quick Tunnel behavior, Cloudflare Access guidance, Tailscale Serve/Funnel commands and the remote-mode selection guide;
* managed and Quick Cloudflare footer discovery, including active-service detection, strict stored production HTTPS URLs, managed-mode priority, strict `https://*.trycloudflare.com` journal validation, bounded commands, short Quick Tunnel caching, fail-closed error handling, conditional clickable-link rendering and matching clean-installation documentation;
* compilation of every core web.py HTML template and the secure common-footer link to the official OSPy Android application in Google Play;
* completeness and execution of the documented `pygettext.py` command;
* protection of the repository POT file during the extraction test;
* manifest parser acceptance and rejection rules;
* selectable I2C manifest declarations, distinct-address assignment, stored option mapping and free-alternative selection for enabled plug-ins;
* every `plugin.json` found in the installed OSPy `plugins` directory;
* archive installation blocking before file writes for missing, invalid or incompatible manifests;
* partial bulk installation, compatibility warnings and automatic-update blocking;
* rejection of unsafe, damaged, encrypted, duplicate, symbolic-link, oversized, excessive-entry and excessive-ratio plug-in ZIP archives;
* atomic plug-in replacement, preservation of plug-in `data`, and restoration of the previous version after a failed swap or start;
* scheduler behavior for rain delay, manual run-once priority, station order, sequential and parallel output usage, station delay, disabled stations, program-group postponement, month/day/parity calendar selectors, excluded periods, service outages and sunrise/sunset offsets and time windows;
* shift-register output writes, invalid-index protection, disabled-station blocking, primary and secondary master relays, master delays, immediate stop-all behavior and scheduler recovery after an output exception;
* sensor offline timeouts, valid-packet recovery, MAC-based recovery after a lost or DHCP-changed IP address, malformed-packet isolation, legacy IP-address and regulation-output migration, Sensors page rendering, weather request timeouts, location retry, coordinate preservation, response validation and fallback to the last valid cached weather value;
* weather-provider selection and migration, Open-Meteo automatic and CHMI ALADIN request normalization, Stormglass compatibility, provider-supplied evapotranspiration, pressure fallback calculation, country detection for holiday calendars and cached Home forecast cards without live network access during page rendering;
* non-blocking external-IP cache refresh without duplicate refresh workers;
* cooperative shutdown of scheduler, sensor, weather and plug-in update workers, immediate output and master-relay safety, bounded core shutdown ordering and synchronous persistence of pending settings;
* API Basic authentication, brute-force locking, security-event throttling, role permissions, optional CSRF enforcement and audited station/run-once state changes;
* loading older settings databases, adding new defaults, date conversion, immediate persistence, reload, fallback to a valid database copy, rejection of invalid core values and safe handling of damaged object, log and session records;
* the settings-storage interface while shelve/DBM remains active, plus an in-memory SQLite readiness probe that creates no database file and degrades safely when Python SQLite support is unavailable;
* verified SQLite shadow-copy creation, atomic replacement, corruption reporting and continued shelve save/reload when shadow synchronization fails;
* checksum-only startup comparison between authoritative shelve and SQLite schema 2 without unpickling shadow values, divergence reporting and safe replacement of the preceding schema 1 shadow on the next settings save;
* gated SQLite reconstruction only after every shadow hash matches shelve, normal settings validation of the reconstructed dictionary and proof that the dry-run result is never assigned to the running configuration;
* independently verifiable SQLite schema 3 manifests, deleted-row detection, discarded current and backup recovery dry runs and continued authoritative shelve operation when either recovery candidate fails;
* isolated SQLite-to-shelve restore rehearsals, exact round-trip comparison, verified-backup fallback and continued authoritative shelve operation when the disposable restore fails;
* read-only emergency candidate selection with current-copy priority, verified-backup fallback and proof that SQLite values remain unused when every shelve startup candidate is invalid;
* default-off, dual-authorized emergency SQLite recovery through a verified temporary shelve rebuild, current/backup priority, atomic activation-marker lifecycle and fail-closed behavior during marker or settings-write errors;
* default-off verified SQLite read preference that first loads authoritative shelve, requires complete key/checksum/value parity, safely falls back on divergence or decode failure and never changes the shelve write backend;
* default-off strict dual-write commit policy that atomically rejects and removes an uncommitted temporary directory when SQLite cannot be written or verified, while preserving the previous shelve settings and timestamp;
* the complete plug-in lifecycle: install, activate, health report, restart, update, preserved data, failed-start rollback and disable;
* plug-in repository channel validation, stable `master` defaults, explicit `beta` selection, custom repository compatibility and manifest version display on plug-in pages;
* required and optional plug-in dependencies, including manifest validation, missing or disabled providers, provider-first startup, consumer-first shutdown and cycle rejection;
* administrator approval of declared plug-in permissions from OSPy 3.0.294, including one-time grandfathering of all installed plug-ins, blocking before code import, renewed approval for an expanded permission set, automatic-update blocking, synchronous fail-closed persistence and approval rollback after a failed installation;
* system backup manifests, checksums, permitted content, exclusion of active web sessions, legacy archive staging, rejection of tampered, undeclared, duplicate and traversal entries, invalidation of the restore request session before shutdown, atomic restoration and recovery of the previous data after a failed swap;
* transactionally consistent Mobile API SQLite snapshots in system backups, including manifest schema and credential-sensitivity metadata;
* System Update channel selection, including stable `master` as the default, fixed `beta` selection, repository checks against the selected branch and a required safety backup before an update installs the selected branch;
* branch-aware version formatting: `master` keeps the numeric version while the `beta` branch adds a `-beta` suffix without changing its revision number;
* real web.py route dispatch and rendering for the main administrator pages, plug-in management and installation, anonymous login redirects, role protection, Diagnostics JSON success and failure responses, history and cache headers, and CSRF rejection before an administrator POST handler runs;
* mobile push subscription registration and preference validation, secret-redacted API responses, HMAC-SHA256 relay signing, category mapping, device-revocation cleanup and compilation of the Mobile applications administration page;
* translation-catalog completeness parsing, including fuzzy and missing strings, per-language colour thresholds, missing catalogs and cache invalidation without modifying POT, PO or MO files;
* live `showOnTimeline` station values on administrator, user and public Home pages, including station-ID mapping, periodic refresh and manual-mode rows;
* run-once audit events list the actual selected station names instead of an ambiguous count that could be mistaken for a station number.

Tests share a temporary OSPy data directory and disable background plug-in repository checks. Scheduler, API and plug-in dependencies are isolated or replaced with deterministic in-memory test objects. The suite can therefore run while the OSPy service is active without opening its options database, starting update checks, accessing weather services, changing real programs or touching GPIO.

The clean-installation and remote-access tests are static/offline checks. They do not create a real Cloudflare or Tailscale account, open a tunnel, modify DNS, contact a tailnet or expose the test runner to the Internet. Quick Tunnel footer tests mock the local `systemctl` and `journalctl` calls, so CI does not depend on systemd or Cloudflare being available.

To additionally compile all plug-in templates and require and validate a manifest for every plug-in in the separate official OSPy-plugins repository, provide its `plugins` directory:

```bash
OSPY_PLUGIN_ROOTS=/path/to/OSPy-plugins/plugins python3 -m unittest discover -s tests -v
```

Multiple plug-in roots can be separated with the operating system path separator (`:` on Linux, `;` on Windows).

GitHub Actions runs the same suite automatically for pushes and pull requests to the `beta` and `master` branches. Every change must pass on Python 3.11, the Raspberry Pi OS Bookworm baseline, and Python 3.15, the newer feature release selected in the CI matrix. The workflow checks out the official OSPy-plugins repository and can also be started manually from the repository **Actions** page. It does not connect to a running OSPy installation, Cloudflare, Tailscale or irrigation hardware.


## Setup Wizard

`python -m unittest tests.test_wizard -v` exercises actual mounted routes and base templates, every guide step, administrator access, CSRF, fixed navigation, escaped state, credential omission, inactive stored configuration, non-Cloudflare endpoints, locale-specific screenshot paths and session review progress. It does not modify real DNS, tunnels, credentials or hardware.
