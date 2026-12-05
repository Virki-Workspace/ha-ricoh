# Ricoh for Home Assistant

*English · [Nederlands](README.nl.md) · [Español](README.es.md)*

Home Assistant integration `ricoh` and Python library `aioricoh`.

**Ricoh — printers and multifunctionals** (also Savin, Lanier, Gestetner, Nashuatec)

Read and manage Ricoh printers and multifunction devices (print, copy, scan, fax) without a browser, from Python or
Home Assistant. Stand-alone document scanners (the fi and ScanSnap series, formerly Fujitsu/PFU) have a different
interface and are not supported.

The same hardware is also sold as **Savin, Lanier, Gestetner, Nashuatec, Rex-Rotary, Infotec** (and earlier NRG, IKON,
InfoPrint). Their web interface, *Web Image Monitor* (WIM), and SNMP are the same, so this works for them too.

> Independent community project, **not affiliated with or endorsed by Ricoh**. Use at your own risk; not meant for
> professional or critical use. It does not open the service or factory menus and sends no data anywhere. Brand names are
> trademarks of their owners. Read **DISCLAIMER.md** before use.

## What it does

| | Without an account | With the administrator account |
|---|---|---|
| Status, alerts ("Call Service"), toner per colour, trays | yes (web page and SNMP) | yes |
| Page counters, serial number, firmware versions | yes | yes |
| Network (IPv4, DHCP, host name, DNS), Bonjour, AirPrint, email, SMB, syslog, webpage | read | read and change |
| SSL/TLS, SNMP, device certificate, machine reset | no | through the general call; every page and field per model is listed in PAGES.md |
| Address book, counters and access per user | no | yes (Ricoh's device services) |

Every change goes through the page's own form, the way a browser sends it: the client reads the edit page, changes only
the fields you name (by the label shown in WIM, e.g. `"DHCP": "Inactive"`, or the field name), sends it with the page's
one-time `wimToken`, then reads the page again and reports what changed.

SNMP reads Ricoh's own toner percentages (enterprise MIB 367), which the standard Printer-MIB often reports only as
"some remaining". SNMP is read-only in this library.

## Python

```python
import asyncio
from aioricoh import RicohWim
from aioricoh.snmp import RicohSnmp, SnmpAuth

async def main():
    async with RicohWim("192.0.2.10") as w:                      # guest
        print(await w.status())
        print(await w.settings("ipv4"))
    async with RicohWim("192.0.2.10", username="admin", password="...") as w:
        print(await w.apply("bonjour", {"Bonjour": "Active"}, dry_run=True))
    s = RicohSnmp("192.0.2.10", SnmpAuth(community="public"))
    print(await s.status()); s.close()

asyncio.run(main())
```

Named pages: `home status device_info counter system date_time timer email interface wireless ipv4 ipv6 smb bonjour
airprint syslog ssh webpage extended_security scan_send printer_basic`; any other WIM path works too.

## Home Assistant

### Install through HACS (recommended)

[![Open your Home Assistant instance and show the Ricoh repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=Virki-Workspace&repository=ha-ricoh&category=integration)

The button opens this repository in the Marketplace of your own Home Assistant (version 2026.11 or later). If Home Assistant does not know the repository yet, add it first as described below.

HACS is the community store for Home Assistant (called *Marketplace* in recent Home Assistant versions). Until this
integration is in the HACS default list, add it as a custom repository:

1. In Home Assistant open **HACS** (or **Marketplace**) from the side bar.
2. Open the menu **⋮** at the top right and choose **Custom repositories**.
3. Paste the address of this repository, `https://github.com/Virki-Workspace/ha-ricoh`, choose the type **Integration**, and click **Add**.
4. Search for **Ricoh**, open it and click **Download**. Pick the newest version.
5. Restart Home Assistant (*Settings › System › Restart*).
6. Go to *Settings › Devices & services › Add integration*, search for **Ricoh** and enter the printer's address.
   One entry per printer.

Updates appear in HACS like any other; after updating, restart Home Assistant again.

### Install by hand

Copy the folder `custom_components/ricoh` (with its `aioricoh` subfolder) into the `custom_components` folder of your
Home Assistant configuration, restart Home Assistant, and add the integration as in step 6.

### Set-up

Enter the printer's address. The administrator account is optional: without it everything is read as guest; with it
the integration can change settings and read the address book and per-user data. Many Ricoh devices ship with the
user `admin` and an empty password: change that on the printer first. You can add or change the account later with
*Reconfigure*.

### What you get

One entry per printer, each with its own optional administrator account and SNMP credentials. Entities: status (with alerts, functions and trays as attributes), toner per colour in %, page counters,
and *Needs attention* (every message the printer shows, with what to do). The device icon is chosen from the model (office
MFP, small MFP, printer, production) and can be changed per printer in the options. Languages: English, Dutch and Spanish (Home Assistant follows the user's language); the printer's own pages are always read in English, so field names are the same on every device.

The integration bundles the library in `custom_components/ricoh/aioricoh`, so it installs without PyPI (it only asks
Home Assistant for `pysnmp`, which Home Assistant already uses). The administrator account is the **printer's own** (as in
its web page); add or change it later with *Reconfigure*.

With the administrator account the device page also gets **controls** (Configuration) and **diagnostics**:

| Entity | What it does |
|---|---|
| Switches *Bonjour*, *SSDP*, *SMB*, *Hide personal data on web page* | turn these services on or off (only where the model has them) |
| Numbers *Sleep timer*, *Web page logout time* | minutes |
| Text *Time server (NTP)* | host name or address of the time server |
| Button *Print test page* | prints one plain-text page (port 9100) |
| Button *Check settings and privacy* | reads the settings now and shows the privacy review as a notification |
| Button *Explore all pages* (off by default) | starts the explorer for developers |
| Sensors *Clock offset* and *Privacy and security findings* | minutes the device clock is off; number of findings, with the list as attributes |
| Image *Picture* | the device's own picture from its home page (fetched from the device, nothing bundled) |
| Sensor *Waste toner bottle space left* | free space in the waste toner bottle (Printer-MIB); the drum is not reported by these models |
| Sensor *Installed options* | memory, hard disk, PostScript/PDF, paper feed unit, finisher, output trays, document feeder, fax; links to Ricoh's driver and manual site |
| Button *Print status report* | prints a text report: device, firmware, options, supplies, paper, counters, settings, findings (the device's own configuration page and counter list can only be printed from its panel) |
| Button *Show address book* | shows the address book as a notification, only when pressed |
| Button *Restart printer* | restarts the device ("Reset the Machine"), as its own web page does; jobs in progress stop |
| Image *Panel screen* | what the operation panel shows now (MP generation, "Screen Monitoring") |
| Event *Alert* | one event per new alert (paper jam, toner, Call Service); the logbook shows how often each happens |
| Buttons *Cancel current print job*, *Cancel all print jobs* | the device's own "Reset Printer Job" |
| Sensors *Print queue* and *Last job* | jobs waiting now and the job history (type, document, user, pages, result) |
| Binary sensor *Needs attention* | every message the printer shows (paper jam, paper out, cover open, toner low or empty, third-party toner, waste toner full, service call) with a short explanation and what to do, in English, Dutch and Spanish |
| Binary sensor *Online* | whether the device answers; its history shows outages |
| Paper trays | attributes `size` (A4, A3, SRA3 …), `paper_type`, `size_mm`, sheets and capacity |

Controls act at once, like every switch in Home Assistant, and are logged with the user (event
`ricoh_settings_changed`). Settings that can take the device off the network (IP, DNS, DHCP, host name) are deliberately
not controls: change those with `ricoh.set_settings`, which previews first. Controls are read every 6 hours (and when
you press *Check settings and privacy*), each time with a short administrator session that is closed right away.

The same messages also appear under *Settings › Repairs* and disappear by themselves once the printer no longer
reports them. Grouping on the device page: *Sensors* for daily use (status, toner, paper), *Controls* (test page, status
report), *Configuration* (settings), *Diagnostics* (counters, firmware, options, findings, explorer).

**Statistics:** the page counters are long-term statistics, so a *statistics-graph* card with `stat_types: [change]`
and `period: week` or `month` shows pages per week or month (colour and black-and-white separately).

**Printing from Home Assistant:** action `ricoh.print` sends plain text, or a PDF, PostScript or PCL file from a folder
Home Assistant may read (`/config/www`, `/media`), straight to port 9100. CUPS is not needed: the printer interprets
PDF and PostScript itself (see *Installed options* for the languages it has).

**Address book:** two scripts with a form, *Ricoh – add person* and *Ricoh – remove person* (preview first, tick
*Confirm* to change), are easy to make from the actions below; an example is in DEVELOPERS.md.

Actions (all return data):

| Action | Does |
|---|---|
| `ricoh.get_settings` | read a settings page (`ipv4`, `bonjour`, `email`, … or a WIM path) |
| `ricoh.get_form` | the edit form of a page: labels, field names, values, choices (administrators) |
| `ricoh.set_settings` | change fields by label or field name; without `confirm: true` only a preview; with it the form is sent, the page read back and the changes reported (administrators) |
| `ricoh.wim_call` | any WIM path: GET reads, POST changes with the same preview/confirm (administrators) |
| `ricoh.address_book` | the address book: names, key display, e-mail, user code, index tab (no passwords) |
| `ricoh.address_book_add` / `_update` / `_delete` | add a person (name, e-mail, user code), change or delete entries; preview first |
| `ricoh.user_counters` / `_reset` | page counters per user code; reset them (all or some users); preview first |
| `ricoh.user_access` / `_set` | per user which functions are allowed (copier, printer, scanner, fax, document server); change them; preview first |
| `ricoh.privacy_review` | read-only advice: DNS (local router or Quad9/DNS4EU instead of Google), time server (NTP Pool), network announcements (DDNS, WINS, Bonjour names) and old unencrypted protocols, each with the `set_settings` change to make |
| `ricoh.explore` | for developers: maps every page of the device in the background (read-only) and saves the result in `/config/ricoh_explore/`; see DEVELOPERS.md |

The last four groups use Ricoh's own device services (`/DH/udirectory`, `/DH/devicemanagement`, SOAP), the same as its
management tools, and need the administrator account. An open address-book session blocks edits on the panel; the
library always closes it.

Options per printer: the icon, **protected fields** (default: the host names keep their value) and **forbidden words**
that may not appear in values on the email, scan and system pages (for example location names you do not want in scan
mail). Every change fires the event `ricoh_settings_changed` with the user, so it shows in the logbook.

## Good to know

- One entry per printer: add the integration once for each device; each has its own account, options and entities.
- The service (SP) and factory menus are only reachable on the operation panel by a technician; this project does not
  touch them.

- WIM allows only a few administrator sessions at once. The client always logs out; use it as a context manager.
- Some devices redirect to HTTPS with a self-signed certificate; certificate checks are off by default (`verify_ssl=True`
  to turn them on).
- Telnet (msh) is not used: it is unencrypted and Ricoh advises to turn it off.

Updates: HACS checks this repository for new releases (tagged versions on GitHub) and offers them under *Updates* in
Home Assistant; there is no separate download link to maintain.

See **DEVELOPERS.md** for how the devices work (pages, saving, SNMP, device services) if you want to build on this,
**DISCLAIMER.md** for the terms, **CHANGELOG.md** for what changed in each version, **PAGES.md** for every page and field found per model, **COMPATIBILITY.md** for the models tested and the differences between generations, and **CREDITS.md** for the people
and projects this builds on.
