OSPy

[![Master version](https://img.shields.io/endpoint?url=https%3A%2F%2Fmartinpihrt.github.io%2FOSPy%2Fmaster-version.json&cacheSeconds=300)](https://github.com/martinpihrt/OSPy/tree/master)
[![Stable release](https://img.shields.io/github/v/release/martinpihrt/OSPy?display_name=tag&sort=semver&label=stable)](https://github.com/martinpihrt/OSPy/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/martinpihrt/OSPy/total?label=downloads&logo=github)](https://github.com/martinpihrt/OSPy/releases)
[![Tests](https://img.shields.io/github/actions/workflow/status/martinpihrt/OSPy/tests.yml?branch=master&event=push&label=tests&logo=githubactions)](https://github.com/martinpihrt/OSPy/actions/workflows/tests.yml?query=branch%3Amaster)
[![Mobile app](https://img.shields.io/github/v/release/pihrt-com/OSPy-mobile-app?display_name=tag&sort=semver&label=Mobile%20app&logo=android&color=brightgreen)](https://github.com/pihrt-com/OSPy-mobile-app/releases/latest)

###### **O**pen **S**prinkler **Py**thon
OSPy is a free Raspberry Pi based Python 3 program for controlling irrigation systems (sprinkler, drip, IoT, etc). This is my fork from [Rimco/OSPy](https://github.com/Rimco/OSPy) and [Dan-in-CA/SIP](https://github.com/Dan-in-CA/SIP) with My modifications.  

The packaged language catalogs cover all current core and official plugin messages in English, Czech, Slovak, German, Polish, Russian and Serbian.

The installer prepares a reusable `.venv` for OSPy, keeps access to distribution Python libraries and verifies the runtime before changing the service. Existing native systemd installations can use **Prepare or repair the existing OSPy virtual environment** to migrate without changing their checkout, settings, login or tunnels; failed startup restores the previous service configuration.

The administrator **Wizard** button opens connected setup guides for remote access and domain/DNS, ChatGPT, Codex and Shelly. It detects existing local configuration, keeps it in place and records review progress in the current login session. External configuration can be marked as already configured. Real WEDOS, Cloudflare and MCP installation screenshots provide expandable examples with translated captions and full-size views. See [Setup Wizard](ospy/docs/Setup_Wizard.md).

## For first installation and other visit 
[Clean installation](https://github.com/martinpihrt/OSPy/tree/master/ospy/docs/Clean_installation.md)

The optional **MCP Server** plug-in provides authenticated AI-client diagnostics, bounded irrigation control and explicit plug-in tool registration on a separate Streamable HTTP listener. Its administrator page offers switches, status cards, client/token management and live dependency installation output. Safety-aware Run-Once requests preserve scheduler and rain blocks while existing manual clients retain their original behavior. See [MCP Server integration](ospy/docs/MCP_Server.md).

## Mobile App [Google store](https://play.google.com/store/apps/details?id=com.pihrt.ospy.mobile)

Paired phones and immediate push notifications are managed in **Options → Mobile applications**. Push delivery is disabled by default; the editable relay field is prefilled with the official OSPy relay URL. OSPy sends signed, installation-scoped events asynchronously to the HTTPS relay, which delivers them through Firebase Cloud Messaging. Firebase credentials and FCM device tokens are never stored in OSPy. See the [Mobile API v1 push notification reference](api/docs/Mobile_API_v1.md#immediate-push-notifications).

Normal mobile communication is direct: the Android application connects to the saved local or remote OSPy HTTPS address and uses installation-scoped Mobile API v1 access and refresh tokens to read state and perform permitted actions. Immediate push is a separate background path: OSPy signs an asynchronous request to the configured relay, which validates it and delivers through Firebase Cloud Messaging even while the application is closed. Relay failure cannot block irrigation scheduling or outputs. Both flows are shown in **Diagnostics → How OSPy works**.

The common OSPy footer contains a direct link to the official Android application in Google Play.

When anonymous usage statistics are enabled, OSPy reports the installation UUID, version and non-identifying platform details. On Raspberry Pi it also sends a SHA-256 pseudonym derived locally from the board serial so a reinstallation or replacement SD card is not counted as new hardware. The raw board serial is never transmitted, and systems without a trustworthy board serial omit the hardware identifier.

Refresh-token rotation includes a single short recovery retry for a mobile process terminated between receiving and durably saving its replacement token, such as during a Google Play application update. This preserves saved connections without weakening explicit logout or administrator device revocation.

On supported Android and Google Play services versions, the application also registers a Restore Credential after a successful sign-in. A replacement phone can use the end-to-end encrypted restore key to request a new OSPy token session; passwords, 2FA codes and API tokens are never included in Android backup. OSPy accepts only the production Play signing origin for `com.pihrt.ospy.mobile`, binds each credential to its paired device and invalidates it when that device is revoked. The official Digital Asset Links file must be available at `https://www.pihrt.com/.well-known/assetlinks.json`.

The Android application keeps a persistent device identity for every saved installation. Signing in again to the same installation replaces that device's token session and reuses its OSPy record instead of creating a duplicate. An application reinstall or a genuinely new phone creates a new identity. In OSPy administration, an active device must first be revoked; revoked records can then be permanently deleted individually or together.

The native Android controls also use Mobile API v1 for user water-level adjustment, program-group assignment, a persistent pause between different automatic programs, one-time postponement of a group's next scheduled runs and service-outage management. Refresh-token rotation keeps concurrent foreground and notification requests connected without weakening explicit logout, renewed pairing or administrator device revocation.

Existing irrigation programs support calendar-aware scheduling: allowed months and season shortcuts, odd/even calendar dates, selected days of month, exact or annual excluded ranges, public holidays and global service outages. Native sunrise and sunset program types use the enabled **Sunrise and Sunset** plug-in as their astronomical provider and add an offset, earliest/latest start window and clamp-or-skip policy. Existing programs retain their previous behavior until one of these rules is enabled. See [OSPy Programs](ospy/docs/Programs.md).

The optional **Automation Rules** plug-in builds graphical AND/OR conditions over cached values supplied by monitoring plug-ins, enabled Pihrt or Shelly OSPy sensors, local date/time and read-only OSPy operating states. It supports confirmation and repeat intervals, recovery messages, a safe test mode, detailed history and notifications on OSPy Home, in an open browser, by e-mail, Telegram and native mobile push. A separate default-off control switch enables guarded actions that can stop stations, outputs or running programs, disable the scheduler, operate one output once or in a bounded run/pause cycle in manual mode, change the global water level or invoke an action explicitly declared by another provider. Every cycle transition and its final stop reason is recorded in action history. Compatible providers supply guarded actions: Water Meter resets accumulated counters; Venetian Blind controls movement and tilt; Water Tank Monitor resets extrema or stops regulation; Current Loop Tanks Monitor stops regulation for one or all tanks; and OSPy Backup creates a plug-in data archive. Test mode only simulates actions. Optional incident locking requires an administrator to acknowledge the incident after every condition is available and no longer active; unlocking never reverses an executed action.

The optional **Irrigation Safety** plug-in is a dedicated protection layer over cached Water Meter, Pressure Monitor and tank-provider data plus the actual OSPy output state. It learns a robust expected flow range for each station while that station runs alone, combines configured ranges for simultaneous stations and detects missing, low, high or unexpected flow, missing pressure, low tank level and unavailable measurements. Off, Monitor only and Active protection modes support safe commissioning. Active protection can stop all outputs, switch off the separate master relay, disable the scheduler and continuously enforce an incident lock until an administrator acknowledges the cleared fault. E-mail and native mobile push are delivered asynchronously after the safety action. The responsive page refreshes measurements, active stations, learning progress, incidents and history without a page reload.

The administrator **Diagnostics → System status** card includes a cached background **Operating system health** check for Linux and the root storage device. It verifies the root mount mode, disk space, inodes, a small synchronized write/read probe, accessible EXT4 metadata, Raspberry Pi undervoltage and throttling, temperature, memory, load, failed systemd services and bounded kernel-log evidence of MMC, I/O, EXT4, read-only remount, panic, lockup or out-of-memory failures. Missing commands or permissions are contained and reported without stopping OSPy; the check never runs `fsck` or another repair command on the mounted filesystem.

The built-in administrator retains the original OSPy two-factor settings. Additional accounts are managed on the responsive **Options → Users** page and can independently enable TOTP or e-mail verification from **Account security** after signing in. Existing additional accounts remain compatible and start with 2FA disabled; administrators can reset a lost user pairing without seeing its secret or backup codes.

## Emergency administrator login recovery
If the administrator password is unknown or access to the configured two-factor method has been lost, run the local recovery script from the OSPy directory on the Raspberry Pi or another trusted local shell:

```bash
sudo service ospy stop
sudo python3 back_door.py
sudo service ospy start
```

Stop the service first so its settings database is not being written while recovery runs. The script requires typing `RESET` for confirmation and then generates a new one-time recovery password for the `admin` account. It disables passwordless access and two-factor authentication, removes the TOTP secret and backup codes, revokes remembered browser logins, and invalidates active web sessions after OSPy starts again. Irrigation programs, settings, plug-ins, and logs are not deleted. Open the login page, use the displayed recovery password, change it immediately, and configure two-factor authentication again if required. Use `sudo python3 back_door.py --yes` only in a trusted automated local recovery procedure. See [Clean installation](https://github.com/martinpihrt/OSPy/blob/master/ospy/docs/Clean_installation.md) for more information.

## Hardware relay board test before starting OSPy
The standalone `relay_test.py` script can verify the relay board and GPIO wiring before OSPy is started, or help diagnose a board fault. It switches all eight shift-register relay outputs and the additional main relay output on and off together every 1.5 seconds.

**Warning:** Disconnect pumps, valves, contactors, and any other equipment that must not start unexpectedly. The test energizes every relay. Do not run it while the OSPy service is controlling the same GPIO pins.

From the OSPy directory run:

```bash
sudo service ospy stop
sudo python3 relay_test.py
```

Watch or listen for every relay switching. Stop the test with `Ctrl+C`; the script disables the outputs and cleans up GPIO in its `finally` block. OSPy can then be started normally:

```bash
sudo service ospy start
```

## More information visit
[Pihrt.com](https://pihrt.com/clanky/moje-rapsberry-pi-zavlazovani-zahrady) and [OpenSprinkler](https://opensprinkler.cz  )

YouTube OpenSprinkler channel</br>
[![](https://github.com/martinpihrt/OSPy/blob/master/ospy/images/yt.png?raw=true)](https://youtube.com/playlist?list=PLZt973B9se__UN_CVyOoy1_lr-ZSlSv0L)

## Hardware diagram
[![](https://github.com/martinpihrt/OSPy/blob/master/ospy/images/blockconnection_mini.png?raw=true)](https://github.com/martinpihrt/OSPy/blob/master/ospy/images/blockconnection.png)

## Multisensor ESP32 and Shelly.com
[![](https://github.com/martinpihrt/OSPy/blob/master/ospy/images/esp32multi_mini.png?raw=true)](https://github.com/martinpihrt/OSPy/blob/master/ospy/images/esp32multi.png)</br>
[![](https://github.com/martinpihrt/OSPy/blob/master/ospy/images/esp32multi3D_mini.png?raw=true)](https://github.com/martinpihrt/OSPy/blob/master/ospy/images/esp32multi3D.png)</br>
[Sensors by Pihrt.com](https://pihrt.com/clanky/esp32-multisnimac-pro-opensprinkler-system)</br>
[Sensors by Shelly.com](https://www.shelly.com/collections/smart-monitoring-saving-energy)

## For translate OSPy to other language
The OSPy system is currently available in multiple languages. For available [languages](https://github.com/martinpihrt/OSPy/tree/master/i18n) and step by step, how to use is typed in MD file
Any user who joins the "OSPy" project is welcome! Translation of strings into other languages is not demanding (using the [Poedit](https://poedit.net/))

## Changelog and Issues
* [Changelog](https://github.com/martinpihrt/OSPy/blob/master/ospy/docs/Changelog.md)
* [Issues](https://github.com/martinpihrt/OSPy/issues)

## Help with to user web Interfaces
* [Czech help page](https://github.com/martinpihrt/OSPy/blob/master/ospy/docs/Web%20Interface%20Guide%20-%20Czech.md)
* [English help page](https://github.com/martinpihrt/OSPy/blob/master/ospy/docs/Web%20Interface%20Guide%20-%20English.md)
* [German help page](https://github.com/martinpihrt/OSPy/blob/master/ospy/docs/Web%20Interface%20Guide%20-%20German.md)
* [Polish help page](https://github.com/martinpihrt/OSPy/blob/master/ospy/docs/Web%20Interface%20Guide%20-%20Polish.md)
* [Russian help page](https://github.com/martinpihrt/OSPy/blob/master/ospy/docs/Web%20Interface%20Guide%20-%20Russian.md)
* [Serbian help page](https://github.com/martinpihrt/OSPy/blob/master/ospy/docs/Web%20Interface%20Guide%20-%20Serbian.md)
* [Slovak help page](https://github.com/martinpihrt/OSPy/blob/master/ospy/docs/Web%20Interface%20Guide%20-%20Slovak.md)

## Communication with other systems
OSPy can be controlled and monitored using HTTP GET commands. With the addition of available plugins OSPy can communicate with other systems via MQTT. OSPy can also issue Linux shell commands when a station is turned on or off. This is useful for controlling wireless remote devices and for I²C relay hats and boards. The Blinker package that is shipped with OSPy sends messages to other Python modules such as plugins to report changes in status. See the signaling examples file in OSPy's plugins folder for examples. Homeassistant integration via MQTT plugin.

## Sensors
OSPy allows to read data from wireless sensors (ESP32, ESP8266...) [Docs](https://github.com/martinpihrt/OSPy/blob/master/hardware_pcb/sensors_pcb_fw/docs/Details.md)
Shelly sensors and periphery [Sensors by Shelly.com](https://www.shelly.com/)
Built-in sensor samples and events remain compatible with the existing local JSON logs and settings stored in OSPy options. When the optional Database Connector plug-in is running and its database responds, each sensor can store history in local JSON, the database, or both, and can independently use JSON or the database for its log page, graph, and CSV exports. Database work is passed through a bounded persistent OSPy queue to a background worker so a slow or unavailable database does not block sensor processing; pending writes and remote deletions survive an OSPy restart, database-only logging falls back to local JSON if the queue cannot accept a record, and sensor deletion is blocked if its durable remote deletion command cannot be queued safely.

## Remote Controller for OSPy based on M5stick-C 
This controller allows you to select a program stored in the OSPy on the LCD display and start it with the button. The controller is connected to the home Wi-Fi network. We do not even need a mobile phone or a computer to quickly select programs. We will use this miniature controller. [Docs](https://github.com/martinpihrt/OSPy/blob/master/hardware_pcb/remote_controllers_fw/docs/Details.md)

## License
OpenSprinkler Py (OSPy) Interval Program
Creative Commons Attribution-ShareAlike 3.0 license

## Acknowledgements
Full credit goes to Dan for his generous contributions in porting the microcontroller firmware to Python.
* The program makes use of web.py (http://webpy.org) for the web interface.
* The program makes use of cmarkgfm (https://github.com/theacodes/cmarkgfm) to render the help pages written in GitHub flavored markdown (Python 3+).
* The program makes use of OpenStreetMap (https://www.openstreetmap.org) to convert locations into coordinates.
* Interactive weather location maps use Leaflet 1.9.4 (https://leafletjs.com), distributed locally under the BSD 2-Clause license, with map tiles and attribution from OpenStreetMap.
* The program makes use of Stormglass API (https://stormglass.io/) for weather information.
* The program makes use Blinker (https://pythonhosted.org/blinker/) package that is shipped with OSPy sends messages to other Python modules such as plugins to report changes in status.
* The program makes use Arduino (https://arduino.cc) ESP32, Atmega328 and more HW boards pro OSPy aditional sensors, water tank monitor.
