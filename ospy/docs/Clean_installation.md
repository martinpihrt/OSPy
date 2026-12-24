OSPy Clean installation
====

The supported clean-installation path is Raspberry Pi OS or Debian 12 and Python 3.11.2 or newer. New installations default to the stable OSPy `master` branch; the channel menu also offers `beta`. Unless passwordless LAN access is deliberately selected, the login page displays a generated administrator password until it is changed in Options.

USING THE INSTALLATION SCRIPT
===========

Log into the Raspberry Pi using SSH. Commands on Linux are case sensitive.

Download the installer:

```sh
wget https://raw.githubusercontent.com/martinpihrt/OSPy/master/ospy_setup.sh
```

Run it as root:

```sh
sudo bash ospy_setup.sh
```

The installer is interactive and uses `whiptail`. It offers installation, removal, and **Prepare or repair the existing OSPy virtual environment** for a configured native systemd service. The runtime-only option does not run login, channel, optional hardware or remote-access setup. First choose whether to install/manage OSPy or uninstall an existing OSPy installation. Installation asks which optional operating-system components should be installed, then asks for the OSPy installation directory, and finally asks how OSPy should be reachable over the network. When Local network only is selected, it also offers a deliberate passwordless mode for a trusted, isolated LAN.

PYTHON VIRTUAL ENVIRONMENT AND EXISTING INSTALLATIONS
===========

The installer installs `python3-venv`, creates or reuses `<OSPy-directory>/.venv` with `--system-site-packages`, and verifies Python 3.11.2 or newer, pip, the core libraries (`cmarkgfm`, `holidays`, Pillow, QRCode and Requests) and an in-memory SQLite integrity check. Distribution packages remain visible, including installed hardware libraries. Existing packages in `.venv` are retained; the installer does not install every plugin dependency. An individual plugin may install its own requirements into the interpreter already running OSPy. The installer never overrides Debian's externally managed Python protection.

For an existing native `ospy.service`, download and run the current installer, then choose **Prepare or repair the existing OSPy virtual environment**. The target comes from the service's actual `WorkingDirectory`, for example `/home/pi/OSPy`, rather than the user running sudo. Confirm the displayed directory and restart. This option installs the required distribution packages, verifies the environment and changes only the runtime configuration. It does not update the Git checkout, change the branch, alter login settings or reconfigure Cloudflare/Tailscale. Run it outside irrigation because switching the service requires a restart. No OSPy settings, program or plugin data are deleted.

The service uses `<OSPy-directory>/.venv/bin/python -u <OSPy-directory>/run.py`. Existing unit files and unrelated drop-ins are retained. The installer manages only `/etc/systemd/system/ospy.service.d/90-ospy-python.conf`, with an empty `ExecStart=` followed by the new command. A manually created `20-python-venv.conf` can remain. Repeating the operation reuses the same environment and managed drop-in. A service belonging to another directory or configured with a custom non-root user is rejected for manual review; paths requiring systemd escaping also require manual review.

Before restarting, the installer checks that the effective systemd command selects the intended Python. It then requires an active service and unchanged main PID for ten seconds. A failed restart, stopped process or restart loop restores the previous managed drop-in and original running/stopped state. A failed new installation removes only the newly created unit and managed drop-in. Other drop-ins and application data are retained. Recovery errors are reported and the private recovery copy is retained for manual repair. Runtime libraries installed during preparation remain; this recovery covers service configuration rather than application data or hardware state.

After successful migration, return to MCP Server (or another plugin), install any missing plugin dependencies and restart OSPy as instructed. Verify the web interface, sensors and physical outputs separately: a stable service process alone does not establish hardware behavior.

To inspect the configured interpreter:

```sh
systemctl show ospy.service --no-pager -p ExecStart -p WorkingDirectory
sudo /home/pi/OSPy/.venv/bin/python -m pip --version
```

Adjust the last path to the service directory. Downloading the installer from a branch selects that script's code; the installation-channel menu selects the branch for a new checkout. To test installer changes from another branch, replace `master` in the download URL with that branch.

PASSWORDLESS LAN ACCESS
===========

Passwordless access is intended only for a trusted, isolated LAN. While it is active, every device that can reach OSPy has administrator access. Open **Options**, enter and confirm a new administrator password, and save. No current password is requested in this state. OSPy disables passwordless access, revokes remembered browser logins, ends the current session, and then requires the newly set password.

UNINSTALLING OSPY
===========

Run the same installer again and select **Stop, disable and remove an OSPy installation**. It offers only the standard locations that currently exist: `/opt/OSPy` and `<invoking-user-home>/OSPy`. Select the exact directory and type `REMOVE` to confirm.

The uninstaller stops and disables `ospy.service` only when its `WorkingDirectory` matches the selected installation, removes the matching service unit, removes the selected OSPy directory including its settings, logs and backups, and reloads systemd. It also removes the dedicated OSPy Cloudflare Quick Tunnel service when present. It does not uninstall shared operating-system packages, `cloudflared`, Tailscale, a managed Cloudflare Tunnel, or their configuration.

INSTALLER OPTIONS
===========

## Main installation options

### 1. Upgrade installed operating-system packages

Default: **ON**

Runs:

```sh
sudo apt-get upgrade -y
```

after refreshing the package index. Disable this option if operating-system package upgrades are managed separately.

### 2. Enable I2C and install I2C tools

Default: **ON**

Installs `i2c-tools` and `python3-smbus`. On Raspberry Pi OS, the installer also uses `raspi-config` to enable I2C.

This option is useful for the I2C LCD plug-in and other OSPy plug-ins that use the Raspberry Pi I2C bus.

A reboot is recommended after installation if I2C was enabled.

### 3. Install the Mosquitto MQTT broker and client

Default: **OFF**

Installs the Mosquitto broker and Python MQTT support and enables `mosquitto.service`.

Enable this only if OSPy or one of its plug-ins will use a local MQTT broker.

### 4. Add the invoking user to available hardware groups

Default: **ON**

Adds the user who invoked `sudo` to available groups:

```text
gpio
i2c
dialout
```

Missing groups are skipped safely.

A reboot or a new login session is recommended before the changed group membership is used.

The core requirements installed on every clean installation include `python3-holidays`. OSPy uses it locally for optional public-holiday exclusions in program calendar rules; the country is detected from the configured weather location or selected with the holiday-country override. Astronomical program times remain supplied by the optional Sunrise and Sunset plug-in.

### 5. Install multimedia packages for voice plug-ins

Default: **OFF**

Installs:

```text
ffmpeg
pulseaudio
python3-pygame
```

Enable this only when plug-ins requiring audio/multimedia support are used.

INSTALLATION LOCATION
===========

The installer offers two locations:

```text
/opt/OSPy
```

or:

```text
<invoking-user-home>/OSPy
```

A new installation is cloned from the stable `master` branch.

If an existing Git checkout is found, the installer never deletes, resets or automatically updates it; it installs the service around that checkout. A non-Git `OSPy` path stops the installation and must be inspected manually.

REMOTE ACCESS OPTIONS
===========

OSPy serves its web interface on port `8080`. A normal new installation uses local HTTP, while an existing OSPy installation may already be configured for local HTTPS.

Typical local LAN access is:

```text
http://<Raspberry-Pi-address>:8080
```

If OSPy's own HTTPS is enabled, the local URL is instead similar to:

```text
https://<Raspberry-Pi-address>:8080
```

Cloudflare Tunnel and Cloudflare Quick Tunnel can use either local protocol. The installer probes `127.0.0.1:8080` after OSPy starts and uses the detected HTTP or HTTPS origin. The public side remains HTTPS in both cases.

No router port forwarding is required for any of the tunnel modes below.

## 1. Local network only

Recommended when OSPy does not need remote Internet access.

No Cloudflare or Tailscale software is configured.

Access OSPy directly from the local network:

```text
http://192.168.x.x:8080
```

Advantages:

- simplest configuration;
- no external account;
- no public OSPy endpoint;
- no tunnel dependency.

This mode does not automatically add HTTPS.

## 2. Cloudflare Tunnel

Recommended when OSPy should be reachable through a normal public hostname such as:

```text
https://ospy.example.com
```

Architecture:

```text
Web browser
    |
    | HTTPS - public TLS certificate
    v
Cloudflare
    |
    | encrypted Cloudflare Tunnel
    v
cloudflared on Raspberry Pi
    |
    | local HTTP or HTTPS on loopback
    v
http://127.0.0.1:8080
        or
https://127.0.0.1:8080
    |
    v
OSPy
```

Cloudflare manages the public HTTPS connection and certificate. A public IPv4 address, DDNS and router port forwarding are not required.

### Requirements

Before running the OSPy installer with this option:

1. Have a Cloudflare account.
2. Have a domain using Cloudflare DNS.
3. Create a remotely-managed Cloudflare Tunnel in the Cloudflare dashboard.
4. Choose the public hostname for OSPy, for example:

```text
ospy.example.com
```

5. Copy the Tunnel token from the Cloudflare installation command.

The OSPy installer asks for both the public hostname and the Tunnel token on a new managed-tunnel installation. The hostname can also be entered as `https://ospy.example.com`; it is normalized and stored as HTTPS. Paste only the token itself, not the complete `cloudflared service install ...` command. If an active managed `cloudflared.service` already exists, the installer leaves its credentials unchanged and does not require the token again; it only updates the stored public hostname metadata.

The installer then:

- installs `cloudflared` from Cloudflare's official Debian package repository;
- registers the tunnel as `cloudflared.service` or leaves an already-active managed service unchanged;
- detects whether OSPy responds locally over HTTP or HTTPS;
- prints the exact local origin URL to use for the Cloudflare Published application route;
- stores only the public HTTPS URL in:

```text
/etc/ospy/cloudflare_public_url
```

This file contains only a public URL such as `https://ospy.example.com`. The Tunnel token is not written to the OSPy project or to this URL file.

Configure the Cloudflare Published application route to the origin printed by the installer. Typical HTTP origin:

```text
http://127.0.0.1:8080
```

If OSPy already uses local HTTPS, use:

```text
https://127.0.0.1:8080
```

For a self-signed or locally issued OSPy certificate, enable **No TLS Verify** in the Published application's TLS settings. This disables certificate verification only for the local `cloudflared -> OSPy` HTTPS hop; the browser still connects to the public hostname using normal Cloudflare HTTPS.

While `cloudflared.service` is active and `/etc/ospy/cloudflare_public_url` contains a valid HTTPS hostname, OSPy shows that address as a clickable **Cloudflare Tunnel** link in the footer. The managed tunnel has display priority over a Quick Tunnel if both services are temporarily active.

Cloudflare documentation:

- https://developers.cloudflare.com/tunnel/setup/
- https://developers.cloudflare.com/tunnel/downloads/
- https://developers.cloudflare.com/tunnel/advanced/origin-parameters/

### Security

Cloudflare Tunnel makes the selected hostname publicly reachable unless access is restricted separately.

For an Internet-facing OSPy installation, consider using Cloudflare Access in front of OSPy. This can provide an additional authentication layer before the OSPy login page is reached.

Always change the generated OSPy administrator password immediately after first login.

## 3. Cloudflare Quick Tunnel

This option is intended for testing and temporary access.

No Cloudflare account and no own domain are required.

After OSPy starts, the installer probes both local protocols. For a normal HTTP origin it starts the equivalent of:

```sh
cloudflared tunnel --url http://127.0.0.1:8080
```

If OSPy is configured for local HTTPS, it uses the equivalent of:

```sh
cloudflared tunnel --url https://127.0.0.1:8080 --no-tls-verify
```

`--no-tls-verify` applies only to the local `cloudflared -> OSPy` connection and allows a self-signed/local OSPy certificate. The generated public `trycloudflare.com` endpoint still uses normal HTTPS.

The command runs as a dedicated systemd service:

```text
ospy-cloudflared-quick.service
```

Cloudflare generates a temporary address similar to:

```text
https://random-words.trycloudflare.com
```

The address can be shown with:

```sh
sudo journalctl -u ospy-cloudflared-quick.service -n 50 --no-pager
```

While `ospy-cloudflared-quick.service` is installed and active and a valid `https://*.trycloudflare.com` address is present in its journal, OSPy shows the current address as a clickable **Cloudflare Quick Tunnel** link in the footer. If a configured managed `cloudflared.service` is also active, the footer shows the managed **Cloudflare Tunnel** URL instead. If neither mode has a valid active URL, the footer does not show a Cloudflare link.

Cloudflare documents Quick Tunnels as a development/testing feature, not as a production hosting method. The generated hostname can change when the tunnel is recreated or restarted. Quick Tunnels also have service limitations, including no Server-Sent Events support; OSPy's polling fallback remains available, but use a managed Tunnel for normal production access.

Cloudflare documentation:

- https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/do-more-with-tunnels/trycloudflare/

## 4. Tailscale Serve

Recommended for **private OSPy administration**.

Tailscale Serve exposes OSPy over HTTPS only inside the user's Tailscale network, called a tailnet.

Architecture:

```text
Your phone / PC
     |
     | Tailscale encrypted network
     v
https://raspberry-pi.<tailnet>.ts.net
     |
     v
Tailscale Serve
     |
     | local HTTP
     v
http://127.0.0.1:8080
     |
     v
OSPy
```

Users and devices must be allowed into the tailnet. Tailnet access-control rules also apply to Serve.

No own Internet domain, public IP address or router port forwarding is required.

The installer:

1. installs Tailscale using the official Tailscale Linux installer;
2. enables `tailscaled.service`;
3. runs `tailscale up` if the Raspberry Pi is not already authenticated;
4. runs:

```sh
sudo tailscale serve --bg http://127.0.0.1:8080
```

The `--bg` configuration persists across normal reboots.

If authentication is needed, Tailscale prints a login URL. Open the URL in a browser and approve the Raspberry Pi.

Check the Serve configuration with:

```sh
tailscale serve status
```

Tailscale documentation:

- https://tailscale.com/docs/install/linux
- https://tailscale.com/docs/features/tailscale-serve
- https://tailscale.com/docs/reference/tailscale-cli/serve

## 5. Tailscale Funnel

Tailscale Funnel is similar to Serve, but the resulting HTTPS service is reachable from the **public Internet**. Visitors do not need a Tailscale client.

The public address uses the tailnet's `*.ts.net` DNS name.

The installer:

1. installs and authenticates Tailscale;
2. runs:

```sh
sudo tailscale funnel --bg http://127.0.0.1:8080
```

Tailscale may display a web consent URL if HTTPS, MagicDNS or Funnel permissions still need to be enabled for the tailnet.

Check the Funnel configuration with:

```sh
tailscale funnel status
```

Tailscale Funnel currently requires the Tailscale HTTPS/MagicDNS configuration and appropriate Funnel permission. Funnel is public, so the OSPy login page is exposed to the Internet.

Tailscale documentation:

- https://tailscale.com/docs/features/tailscale-funnel
- https://tailscale.com/docs/reference/tailscale-cli/funnel

WHICH REMOTE MODE SHOULD I CHOOSE?
===========

| Requirement | Recommended mode |
|---|---|
| OSPy only on the local LAN | **Local network only** |
| Private remote access only for administrators | **Tailscale Serve** |
| Public OSPy with my own domain | **Cloudflare Tunnel** |
| Temporary public test without a domain | **Cloudflare Quick Tunnel** |
| Public access without my own domain using `*.ts.net` | **Tailscale Funnel** |

For most permanent installations:

- use **Tailscale Serve** when only trusted administrators need remote access;
- use **Cloudflare Tunnel** when OSPy needs a normal public hostname.


COST AND DOMAIN REQUIREMENTS
===========

The tunnel software used by these installer options does not require buying a separate TLS certificate.

At the time this documentation was updated:

- Cloudflare Tunnel is available with Cloudflare's free offering for this type of self-hosted access. A custom public hostname requires a domain placed in Cloudflare DNS; domain registration itself may have an annual cost.
- Cloudflare Quick Tunnel does not require an account or domain, but is only intended for testing/development.
- Tailscale Serve and Tailscale Funnel are available on Tailscale plans that support these features; Serve/Funnel use the tailnet's `*.ts.net` naming rather than requiring your own domain.

Provider plans and limits can change. Check the current Cloudflare or Tailscale documentation before relying on a particular commercial limit.

OSPY HTTPS AND TUNNEL HTTPS
===========

There are two different HTTPS designs.

## Recommended with Cloudflare/Tailscale

For a new tunnel-based installation, keeping OSPy itself on local HTTP is the simplest design:

```text
http://127.0.0.1:8080
```

The browser sees HTTPS because Cloudflare or Tailscale terminates the public TLS connection:

```text
Browser --HTTPS--> Cloudflare/Tailscale --local HTTP--> OSPy
```

Do **not** enable OSPy's own HTTPS only because a tunnel is being used. The tunnel already provides the external TLS layer.

An existing OSPy installation that already uses HTTPS does not have to be converted back to HTTP for Cloudflare. The installer detects:

```text
https://127.0.0.1:8080
```

and Cloudflare can use that as the Published application origin. If the local OSPy certificate is self-signed or does not match `127.0.0.1`, enable **No TLS Verify** for that Cloudflare origin.

## Direct OSPy HTTPS without a tunnel

The older configuration is still possible. OSPy can use its own certificate and be exposed directly through the network/router.

For Let's Encrypt, install Certbot:

```bash
sudo apt-get install certbot
```

Check it:

```bash
certbot --version
```

Request a certificate:

```bash
sudo certbot certonly --standalone -d your_domain_name
```

Renew it:

```bash
sudo certbot renew
```

Copy the certificate and private key into the `ssl` directory of the installed OSPy checkout, for example:

```bash
sudo cp /etc/letsencrypt/live/your.domain.com/fullchain.pem /opt/OSPy/ssl/
sudo cp /etc/letsencrypt/live/your.domain.com/privkey.pem /opt/OSPy/ssl/
sudo systemctl restart ospy.service
```

If OSPy is installed in the user's home directory, use that OSPy path instead of `/opt/OSPy`.

The server-side HTTPS selection is explicit: the own certificate has priority, otherwise Let's Encrypt is used. Enabling both options does not cause a silent HTTP fallback.

Direct Internet exposure normally requires correct DNS and router/firewall/NAT configuration. It is not required when Cloudflare Tunnel, Tailscale Serve or Tailscale Funnel is used.

For a manually generated self-signed certificate:

```bash
cd /path/to/OSPy/ssl
sudo openssl req -new -newkey rsa:4096 -x509 -sha256 -days 3650 -nodes \
  -out fullchain.pem -keyout privkey.pem
sudo systemctl restart ospy.service
```

A self-signed certificate is not automatically trusted by browsers.

SYSTEMD SERVICE
===========

The installer creates a native systemd service from the versioned:

```text
service/ospy.service
```

template for a new service and adds the managed virtual-environment drop-in. It reloads systemd, enables new services, starts OSPy and verifies that the service remains active with a stable main PID for ten seconds. Existing units and their enablement configuration are preserved.

If OSPy startup fails, recent service output is printed, the prior service configuration and running/stopped state are restored, and the installation returns an error. The runtime migration section explains recovery limits and manual inspection.

Useful commands:

```bash
sudo systemctl status ospy.service
sudo systemctl restart ospy.service
sudo journalctl -u ospy.service -n 50 --no-pager
```

A reboot is only recommended for I2C or hardware-group changes. Choosing to reboot later is still a successful installation.

SQLITE CHECK AND SETTINGS SHADOW COPY
===========

The installer verifies Python's built-in SQLite support with a temporary in-memory database and an integrity check.

No SQLite server, command-line program, API key or separate Python package is installed.

OSPy settings continue to use the existing shelve/DBM files. The SQLite test only confirms that the platform is ready for the separately controlled settings migration.

After a successful settings save, OSPy also creates a verified `options.sqlite3` shadow copy beside the active shelve/DBM files. The shadow is written through a temporary file and atomically replaced only after its schema, keys, values and SQLite integrity check pass.

OSPy does not read settings from this shadow file during startup. If shadow synchronization fails, the shelve/DBM save remains valid and Diagnostics reports the failure without switching the active backend.

FIRST LOGIN
===========

After installation, local access is:

```text
http://<Raspberry-Pi-address>:8080
```

If a tunnel mode was selected, the installer also prints the remote address or a command that shows its status. For a managed Cloudflare Tunnel it stores the configured public URL in `/etc/ospy/cloudflare_public_url`, which allows the active public address to be shown in the OSPy footer without storing or exposing the Tunnel token.

On the first login:

1. review the generated administrator password;
2. sign in;
3. change the administrator password immediately;
4. make an OSPy backup after the initial configuration.

### Passwordless trusted-LAN installation

When the installer uses Local network only, it offers **No password**. Confirm it only when every device that can reach the Raspberry Pi is trusted: it grants administrator access without a login to all devices on that LAN. The installer records the same **Disable security** setting available under OSPy Options and does not show or require a generated password. Enable password protection in OSPy Options before connecting OSPy to a wider, shared, wireless, routed, or public network.

IF I CANNOT LOG IN
===========

Do not delete `ospy/data`; that would remove configuration and history.

Use the local recovery script:

```bash
cd /path/to/OSPy
sudo systemctl stop ospy.service
sudo python3 back_door.py
sudo systemctl start ospy.service
```

Run it only from the Raspberry Pi console or another trusted local shell and confirm by typing `RESET`.

The script resets the administrator name to `admin`, disables passwordless access and two-factor authentication, removes the TOTP secret and backup codes, revokes remembered browser logins and active web sessions, and generates a one-time recovery password.

Irrigation settings, programs, plug-ins and logs remain intact. Change the recovery password immediately after signing in.

MANUAL OSPY UPDATE
===========

Using Git, without the System Update plug-in, go to the OSPy directory containing `run.py`.

Create an OSPy backup first. Stop the service, verify that the checkout has no local changes, and accept only a fast-forward update:

```bash
sudo systemctl stop ospy.service
sudo git status --short
sudo git pull --ff-only
sudo systemctl start ospy.service
```

If `git status --short` prints files, do not discard them automatically. Review or back up the changes before updating.

The System Update plug-in remains the preferred update path because it creates a verified safety backup and uses the external rollback watchdog.

OLDER MANUAL INSTALLATION
===========

### Operating system for Raspberry Pi

1. Install a supported Raspberry Pi OS or Debian 12 image:
   https://www.raspberrypi.com/software/operating-systems/
2. Configure a secure account/password.
3. Enable SSH and I2C in `raspi-config` if required.
4. Install OSPy using Git.


### Manual setup using the historical `setup.py`

A setup file is also available for the older manual installation path.

Go to the directory containing `setup.py`:

```bash
cd /path/to/OSPy
```

Refresh packages:

```bash
sudo apt-get update
```

Optionally upgrade the operating system:

```bash
sudo apt-get upgrade
```

Run the historical setup procedure:

```bash
sudo python3 setup.py install
```

Follow the prompts shown by the script.

### Preferred option using Git

This option supports automatic updating.

Ensure Git is installed and clone the stable branch:

```bash
git clone -b master https://github.com/martinpihrt/OSPy
```

Then follow the manual setup procedure used by the project.

### Without Git

This option does not support automatic updating.

Download:

https://github.com/martinpihrt/OSPy/archive/master.zip

and extract it to the chosen installation directory.

MANUAL I2C ENABLE
===========

If I2C was not enabled by the installer:

```bash
sudo raspi-config
```

Enable the I2C interface and reboot:

```bash
sudo reboot
```
