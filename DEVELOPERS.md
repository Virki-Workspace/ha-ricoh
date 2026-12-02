# For developers: how Ricoh devices talk, and how this library uses it

Everything here was found by reading three real devices (an IM C3000, two MP C3003, December 2026), the projects in
CREDITS.md and public manuals. Nothing here comes from Ricoh documentation under NDA or from firmware. Read
DISCLAIMER.md first. Examples use `192.0.2.10` (a documentation address) instead of real hosts.

## 1. The four ways into a device

| Interface | Port | Account | What it gives | Used here |
|---|---|---|---|---|
| Web Image Monitor (WIM) | 80 / 443 | guest or administrator | status, counters, every settings page, address book (UI) | yes: `client.py` |
| SNMP v1/v2c/v3 | 161/udp | community or v3 user | status, alerts, toner %, trays, counters | yes, read only: `snmp.py` |
| Device services `/DH/…` (SOAP) | 80 / 443 | administrator | address book, per-user counters, per-user access | yes: `soap.py` |
| eSCL (AirPrint scanning) | 80 / 443 `/eSCL/` | none | remote scanning (pull) | only IM generation; not yet in the library |
| Printing: raw, IPP, LPD | 9100, 631, 515 | none (or IPP auth) | send a job (test page) | not yet in the library |
| Telnet `msh` | 23 | administrator | some network switches | **no**: unencrypted, Ricoh advises to switch it off |
| Service (SP) and factory menus | operation panel only | service code | engine adjustments | **no**: not reachable over the network, technician only |

Ports seen open (December 2026): IM C3000 `80 443 515 631 9100 3702 7443 53001`; MP C3003 `80 (443) 515 631 8080 9100 3702 7443 53001`.
`3702` is WS-Discovery, `53001` WSD print/scan, `7443`/`8080` Ricoh's own services.

## 2. Web Image Monitor

### URL scheme

```
http(s)://<host>/web/<zone>/<lang>/<area>/<page>.cgi
zone: guest (no login) or entry (administrator session)
lang: en, nl, de, ... (this library always uses en so labels are the same everywhere)
```

The frame set is `websys/webArch/mainFrame.cgi` (header `header.cgi`, menu, content `topPage.cgi`). The first request
to `mainFrame.cgi` sets the cookies (`cookieOnOffChecker`, later `risessionid`). Some devices redirect http → https with
a self-signed certificate; `RicohWim.detect()` follows that once and remembers the base. The IM generation needs
*unsafe legacy renegotiation* for HTTPS under OpenSSL 3; the client handles that per connection.

### Login

1. `GET websys/webArch/authForm.cgi` (guest) → form with a one-time `wimToken` and hidden fields.
2. `POST websys/webArch/login.cgi` with `userid` and `password` **base64-encoded**, `userid_work`/`password_work` empty,
   `wimToken`, `open=`.
3. Success: cookie `risessionid` is a positive number. Prove it by opening an `entry` page (e.g. `topPage.cgi`): it must
   not show the login form (`name="password_work"`).
4. Always `POST websys/webArch/logout.cgi`. The device allows only a few administrator sessions; a forgotten session
   blocks the next login (and the operation panel) until it times out.

### Page catalogue

The administrator menu is `websys/webArch/configList.cgi` (also readable as guest, with fewer links). Each entry links
to `../../<area>/<page>.cgi`. Areas: `websys/config`, `websys/netw`, `websys/deliMail`, `websys/atRemote`,
`websys/IEEE8021X`, `websys/registAdmin`, `websys/ldapServer`, `websys/prefsAutoImport`, `websys/extendedSecurity`,
`websys/interface`, `webprinter`, `scanSetting`, `uiCustom`, `webdocbox`, `websys/jobList`.

Administrator menu of an MP C3003 (66 entries), by area:

- **Device:** System `getSystemConfig`, Function Key Allocation `uiCustom/getApliLaunch`, Paper `getPaperConfig`,
  Date/Time `getDateTimeConfig`, Timer `getTimerConfig`, Logs `getLogConfig`, Download Logs `getLogDownload`, Email
  `deliMail/mailConfGet`, Auto Email Notification `getEmailNotifyConfig`, On-demand Email Notification
  `getEmailRequestConfig`, File Transfer `deliMail/deliConfGet`, User Authentication Management
  `getUserAuthenticationManager`, Administrator Authentication Management `getAdminAuthenticationManager`,
  Program/Change Administrator `registAdmin/registAdminGet`, Print Volume Use Limitation `getLimitCountConfig`, LDAP
  Server `ldapServer/ldapServerGetFunc`, Firmware Update `webFirmwareUpdate`, Kerberos `netw/getKerberosConfig`,
  Import Setting `prefsAutoImport/getAutoImport` (+ `getAutoImportTest`), Eco-friendly Counter `getEcoCounterConfig`,
  Compulsory Security Stamp `getForceStampSetting`, Unauthorized Copy Prevention `getCpyCopyPattern`,
  `getDocCopyPattern`, `getPrtCopyPattern`.
- **Printer:** Basic Settings `webprinter/config`, Tray Parameters `replacePCL` / `replacePS` / `replaceRPDL`, PDF
  passwords `setPDF2` / `setPDF3`, Virtual Printer `virtual`, file system permissions `filesystem`.
- **Scanner:** `scanSetting/scanSetting_getBasic`, `_getRead`, `_getSend`, `_getIntro`, `_getNormalProReg`, `_getSimpleProReg`.
- **Interface and network:** `netw/getInterface`, IPv4 `getTcp`, IPv6 `getTcpIpV6`, SMB `getSmb`, SNMP `getSnmp`,
  SNMPv3 `getSnmpV3`, SSDP `getSsdp`, Bonjour `config/getRendezvousConfig`, AirPrint `config/airPrintGet`, System Log
  `getSysLog`.
- **Security:** Network Security `config/getNetworkSecurity`, Access Control `netw/getAccessCtrl`, IPP Authentication
  `getIppAuth`, SSL/TLS `config/getSSLConfig`, ssh `netw/sshGetSSHConfig`, Site Certificate `config/getSiteCertConfig`,
  Device Certificate `config/getMCertificateTop`, S/MIME `netw/getSMIMEConfig`, IPsec `netw/ipsecGetIPsec`, User
  Lockout Policy `netw/getPasswordLockConfig`, IEEE 802.1X `IEEE8021X/getIEEE8021XConfig`.
- **@Remote:** RC Gate setup `atRemote/atRemoteSetupGet`, firmware `atRemoteFirmwareGet`, proxy `atRemoteProxyGet`.
- **Webpage:** `netw/getWebPage`.

Guest-readable on all three devices: status, configuration, counters, inquiry, job list and history, stored print jobs,
document server folders and documents (names only), printer basic settings, scanner settings, date/time, timer, email,
IPv4/IPv6, SMB, Bonjour, AirPrint, webpage, copy-prevention patterns. Run the explorer (section 6) for the exact list on
your model.

### Pages outside the menu (found by the explorer as administrator, MP C3003)

| Page | What it is | Saves to |
|---|---|---|
| `websys/panelOperateGet.cgi` | remote view of the operation panel (`panelOperateCapture.cgi` gives the screen image) | `panelOperateSet.cgi` |
| `websys/getEcoCounter.cgi` | eco counter per user: colour, duplex and combine use since the count period started; CSV via `downloadEcoCounter.cgi` | `setEcoCounter.cgi` |
| `websys/status/getUserCounter.cgi` | page counters per user code | `setUserCounter.cgi` |
| `address/adrsList.cgi` | address book (scripts `adrsBase.xjs`, `adrsListAll.xjs`, `adrsUserWizard.xjs`) | `adrsSetUser.cgi`, `adrsSetGroup.cgi` |
| `websys/registAdmin/registAdminGet.cgi` | administrators and their accounts | `registAdminSet.cgi`, `registAdminSetPasswd.cgi` |

All 66 menu pages answered as administrator except two that took longer than 45 s on the MP C3003:
`websys/config/getLogConfig.cgi` and `webprinter/config.cgi`. Most administrator pages take 2–10 s there; the timer page
(224 fields, weekly timer grid) 13 s, `topPage.cgi` 18 s. The scanner pages (`scanSetting_get*`) name no save target in
their HTML or scripts: map them by hand before changing them.

### Differences between generations (guest, measured)

| Page | IM C3000 | MP C3003 |
|---|---|---|
| Typical page time | 0.2–1 s | 2–8 s (printer settings page up to 17 s) |
| `uiCustom/*` (function keys, home screen) | not present (Smart Operation Panel) | present |
| `getPaperConfig`, `sshGetSSHConfig` | not present | present |
| `funcAvailGet`, `getDeviceList`, `getWvLan`, `getExtendedSecurity` | present | not present |
| eSCL scanning `/eSCL/ScannerCapabilities` | yes (eSCL 2.63: PDF/JPEG/TIFF, 100–600 dpi, platen and duplex ADF) | no |
| `/DH/` protocol version | 214 | 213 |

Because older devices are slow, never read many pages in one synchronous call from Home Assistant: a login plus one slow
page easily takes longer than a client's timeout. The explorer runs in the background for that reason.

## 3. Reading a page

`parse.py` turns a WIM page into rows (`section / label → value`) and forms. Rows with controls show the **chosen**
value (selected option label, checked radio, text value); passwords are shown as `***`. The parser does not depend on
attribute order (the generations differ in it).

## 4. Saving a page (the part that differs most)

A settings page `xxxGet.cgi` / `getXxx.cgi` shows a form; the browser's JavaScript, not the form's `action`, decides
where it posts. Found patterns, in the order `explore.save_candidates()` tries them:

1. **Inline script** sets the action: `document.form1.action = "setTimerConfig.cgi"` (timer, date/time, IPv4…).
2. **External script** (`.xjs`/`.js` next to the page) holds the submit helper, e.g. the email page loads
   `websys/deliMail/dm.xjs`, whose `applyButton` calls `postForm('mailConfSet.cgi')`. The client fetches such scripts
   (not the shared `common.js`/`disableControls.js`) and searches them.
3. **Mirror name**: `getXxx.cgi → setXxx.cgi`, `xxxGet.cgi → xxxSet.cgi`, `xxxGetFunc.cgi → xxxSetFunc.cgi`. Used last
   and unconfirmed when nothing references it.

Every POST must carry the page's current `wimToken` (one-time). After saving, the client reads the page again and
reports the differences, because the device answers a refused change with the same page and a message.

### Hidden "post" fields

**Repeated field names.** Some pages use one name for several fields, e.g. DNS Server 1, 2 and 3 are all `dnsServers`;
the browser sends them all, in page order. The parser keeps each one as `dnsServers`, `dnsServers#2`, `dnsServers#3`
(`Control.post` holds the real name) and `Form.post_pairs()` sends them back under the real name in the original order.
A parser that keeps only one of them would wipe DNS Server 2 and 3 on the next save. The same applies to checkbox
groups with one name.

Many visible controls are copies: before submit, JavaScript copies them into hidden fields that the device actually
reads. Seen:

| Visible | Hidden field sent | Rule |
|---|---|---|
| `smtpPortUi`, `xxxUiRadio` | `smtpPort`, `xxx` | same value |
| `sicTimeout_min` + `sicTimeout_sec` | `sicTimeout` | `m:ss` |
| `sntpInterval_edit` + `sntpInterval_boolean` | `sntpInterval` | number, or off |
| `rtcDate_day/_month/_year`, `rtcTime_hour/_min/_sec` | `rtcDate`, `rtcTime` | page-specific format (not automated) |
| weekly timer grid | `wkTimerV2Value` (via `set_wkTimerV2Value`) | page-specific encoding (not automated) |

`RicohWim.apply()` applies the first two rules automatically (`explore._companions()` finds the pairs). For the others
send the hidden field yourself through `wim_call` POST after reading the page's script.

Passwords (SMTP, SMB, admin) go through separate pages, e.g. `mailConfGetPasswd.cgi` → `mailConfSetPasswd.cgi` with
base64 `passwd1`/`passwd2`. The library does not change passwords.

### Pages the explorer never opens

Anything whose name looks like it acts, even with GET: `set…`, `…Set.cgi`, `del…`, and names containing logout, reset,
reboot, restart, delete, init, format, exec, cancel, start, stop, test, regist (except `registAdminGet`), update,
upload, download, clear, apply (`explore.UNSAFE`). That also skips `setPDF2/3` (PDF passwords) and the firmware page.

## 5. SNMP

| What | OID |
|---|---|
| Description, name, location, uptime | `1.3.6.1.2.1.1.{1,5,6,3}.0` |
| Device / printer status | `1.3.6.1.2.1.25.3.2.1.5.1`, `1.3.6.1.2.1.25.3.5.1.1.1` |
| Serial | `1.3.6.1.2.1.43.5.1.1.17.1`, Ricoh `1.3.6.1.4.1.367.3.2.1.2.1.4.0` |
| Trays (name, level, max, media) | `1.3.6.1.2.1.43.8.2.1.{13,10,9,12}.1` |
| Alerts (description, severity) | `1.3.6.1.2.1.43.18.1.1.{8,2}.1` |
| Toner name / level (Ricoh, exact %) | `1.3.6.1.4.1.367.3.2.1.2.24.1.1.{3,5}` — `-100` near end, `-3` some left, `-2` unknown |
| Counters total / printer / copier | `1.3.6.1.4.1.367.3.2.1.2.19.{1,2,4}.0` |
| Counter table | `1.3.6.1.4.1.367.3.2.1.2.19.5.1.{2,5,9}` (type code, name, value) |

Counter type codes: 10 machine total, 200 copy total, 201 copy b&w, 203 copy colour, 300 fax, 400 print total, 401 print
b&w, 403 print colour, 608 all colour, 609 all b&w. In Home Assistant, pysnmp loads its MIBs from disk on first use:
create the engine in an executor (`RicohSnmp._warm_up`) or Home Assistant warns about blocking I/O.

Energy: the devices do not report power. Use a metering smart plug; the sleep, energy-saver and weekly on/off timers are
on the timer page.

## 6. Device services (`/DH/`, SOAP)

Learned from Ricoh.NET and ricoh-ldap-sync (see CREDITS.md). Endpoint `http(s)://<host>/DH/<service>`.

- `udirectory` (address book): `startSession` with
  `stringIn=SCHEME=<b64 "BASIC">;UID:UserName=<b64 user>;PWD:Password=<b64 password>;PES:Encoding=`, `lockMode` `S`
  (read) or `X` (write); `searchObjects` (pages of 50), `getObjectsProps`, `putObjects`, `putObjectProps`,
  `deleteObjects`; always `terminateSession` (an open session blocks the panel).
- `devicemanagement`: `getProtocolVersion` (no account), `getObjects` / `getObject` / `getObjectCapability` /
  `updateObject` on classes `usageCounter.userCounter`, `usageControl.userRestrict`, `usageControl.applRestrict`.
  In access lists the value `on` means *restricted*.

Protocol version 214 (IM), 213 (MP). A device that redirects to HTTPS answers `/DH/` only over HTTPS.

## 7. The explorer

```python
from aioricoh import RicohWim
from aioricoh.explore import explore
async with RicohWim("192.0.2.10", username="admin", password="...") as w:
    result = await explore(w)          # {"pages": {path: {...}}, "visited": n, "as": "administrator"}
```

Per page: title, time in ms, rows (passwords masked), forms (fields with kind, options, value), links, script files,
JavaScript targets, `save` candidates, hidden `companions`, messages, and whether the login form came back. In Home
Assistant: action `ricoh.explore` with `action: start`, then `action: result` (in slices of `limit` pages); the full
result is also saved as JSON in `/config/ricoh_explore/`. Compare two models by diffing those files. The explorer masks
passwords and community names (factory defaults such as `public` stay visible) and leaves out the row values of pages
that list people (address book, user counters, eco counter, job and document lists); `keep_personal=True` keeps them for
your own use only. The result still contains host names, IP addresses and mail servers: remove those before you share a
result for a model not yet in COMPATIBILITY.md.

## 8. Home Assistant integration layout

`custom_components/ricoh/`: `config_flow.py` (address, optional administrator account and SNMP, reconfigure, options),
`coordinator.py` (SNMP and WIM status each poll, device info every 12th), `sensor.py`, `binary_sensor.py`,
`services.py` (actions; all changes preview first, administrators only, event `ricoh_settings_changed`),
`translations/{en,nl,es}.json`, and a copy of this library in `aioricoh/` so it installs without PyPI. Keep the copy
identical to `src/aioricoh` (`diff -r`).

Tests: `pytest tests` (parser, explorer, SOAP envelopes) on anonymised fixtures. Never commit raw captures from a real
device: they contain host names, addresses and people's names.

## 9. Controls (`controls.py`)

`CONTROLS` lists the settings offered as switches, numbers and text: one field on one page each, checked on the three
generations. `read_controls()` reads the pages once as administrator and also returns `clock_offset` (device clock
minus now, from the date/time form). `set_control()` validates the value and calls `apply()`. To add a control, add a
`ControlSpec` whose field exists on every model you can test, and translations for its `key`. Keep network-critical
fields (IP, DNS, DHCP, host name) out: they belong behind a preview.

## 10. Picture, options, supplies, report and printing

- **Picture:** the home page (`topPage.cgi`) shows `/images/machineImage<feeder>.jpg`; `ARDF` = reversing document
  feeder, `ADF` = document feeder. The HA image entity fetches it from the device; it is not copied into the project.
- **Installed options** (`options.py`): configuration page (memory, document server disk, printer languages; `---`
  means not installed), Printer-MIB input trays (more than two trays = paper feed unit), output trays `43.9.2.1.7`
  (finisher upper/shift tray), functions (fax), picture name (document feeder).
- **Supplies:** Printer-MIB `43.11.1.1.{6,8,9}` lists the four toners and the waste toner bottle; for a receptacle
  the level is the free space. No drum or PCU is reported; that information is in the service menu only.
- **Report** (`report.py`) and **printing** (`controls.send_raw`): PJL-wrapped text, PDF, PostScript or PCL on port
  9100. WIM offers no way to start the device's own configuration page, counter list or transmission report.
- **Saving answers 503:** after a change the device may answer HTTP 503 for a few seconds while it applies it (seen
  for the time server and the IPv4 page). `apply()` does not resend; it waits and reads the page back.

Example script for the address book (create it in *Settings › Automations & scenes › Scripts*):

```yaml
alias: Ricoh – add person
fields:
  printer: {required: true, selector: {device: {integration: ricoh}}}
  name: {required: true, selector: {text: {}}}
  email: {selector: {text: {type: email}}}
  confirm: {default: false, selector: {boolean: {}}}
sequence:
  - action: ricoh.address_book_add
    data: {device_id: "{{ printer }}", name: "{{ name }}", email: "{{ email | default('') }}", confirm: "{{ confirm }}"}
    response_variable: result
  - action: persistent_notification.create
    data: {message: "{{ result }}"}
```

## 11. Restart, cancel and screen

- **Restart:** `websys/webArch/getMachineReset.cgi` is only a confirmation page (form1: `wimToken`, `accessConf`);
  its OK posts form1 to `setMachineReset.cgi` (`controls.restart_device`).
- **Cancel the current print job:** the home page links `webprinter/jobReset.cgi`. Not mapped: opening it may already
  act, so it was not opened. Job list actions: `jobListDelete.cgi`, `jobListSuspend.cgi`, `jobListCancelSuspend.cgi`
  (with `jobListConf*` confirmation pages) from `websys/jobList/jobListGetList.cgi`.
- **Remote shutdown** (IM C3000): `websys/webArch/getRemoteShutdown.cgi` → `setRemoteShutdown.cgi`; not offered,
  because switching on again needs the power switch or a smart plug.
- **Screen:** `websys/panelOperateGet.cgi` holds a `wimToken`; `panelOperateCapture.cgi?mode=0&wimToken=…&_=<ms>`
  returns the 800x480 panel image (MP generation). `mode=1` answers `TRY` or `ERR` when the image is not ready.
- **Wake:** the devices sleep with the network on and wake for a print job; there is no Wake-on-LAN. Fully off is the
  power switch or a smart plug.
- **Paper size:** Printer-MIB `43.8.2.1.{3,4,5}` (unit, feed and cross-feed dimension); the status page names size and
  type as the panel does (`A4 Plain 1`, `SRA3`).

## 12. Pages the explorer skips, and how they were mapped

The explorer never opens names that look like they act (`explore.UNSAFE`). On 01-12-2026 these were opened by hand,
one by one, as administrator on an idle MP C3003 (with the owner's consent). None of them acts on GET:

| Page | What GET shows | Action |
|---|---|---|
| `webprinter/jobReset.cgi` | "Reset Printer Job": form `hideform` (wimToken, operate=0, mode=1, kind=-1) | buttons call `Operate(1, kind, 0 \| 1)` (webprinter/common.js): POST with operate=1, kind=0 current job / 1 all jobs (`controls.cancel_print_job`) |
| `websys/webArch/getMachineReset.cgi` | confirmation (form1: wimToken, accessConf) | POST form1 to `setMachineReset.cgi` (`controls.restart_device`) |
| `uiCustom/confResetHome.cgi` | confirmation (form1: wimToken, accessConf, homeKind) | `resetHome.cgi` resets the panel home screen |
| `websys/prefsAutoImport/getAutoImportTest.cgi` | "Import Test" form (paramControl) | runs a settings-import test |
| `websys/config/webFirmwareUpdate.cgi` | firmware file field **and the full list of firmware modules with version and part number** (System/Copy, Network, Fax, Scanner, Web, Printer, PCL, PS3, PDF, Engine, OpePanel, ADF, …) | `webFirmwareUpdateExec.cgi` |
| `websys/config/getLogDownload.cgi` | which logs (szLogdl_kind) | `logCsvDownload.cgi` |
| `webprinter/setPDF2.cgi`, `setPDF3.cgi` | PDF group / fixed password forms (despite the name, GET only shows the form) | POST to the same name |

On 02-12-2026 the same pages were opened on the **IM C3000** (read only, with consent). They are the same, with these
differences:

- `jobReset.cgi`: identical `hideform` fields (kind, mode, operate, wimToken), so cancelling works the same way.
- `getLogDownload.cgi`: only "Security Logs" offered.
- `webFirmwareUpdate.cgi`: 28 firmware modules (System/Copy 9.03.1, Network 19.11.1, Printer 9.01, PCL 1.09,
  PS3/PDF 1.11, Engine 1.22:04, ADF, Bank1 = the paper bank, …) **plus an "Application Version" table** of the
  Smart Operation Panel apps (about 45, each with version, part number and "Activated" / "Not activated"; only
  `scanner` and `simplecopy` are active). The MP C3003 has no such table. This is a cheap source for installed options
  (Bank1 = extra tray, ADF, Fax, PS3/PDF languages).
- `setPDF2.cgi` / `setPDF3.cgi`: the page warns that SSL is off and the password would travel unencrypted.
- `getMachineReset.cgi` was read earlier on the IM C3000; `uiCustom/confResetHome.cgi` exists only on the MP C3003 (the IM C3000 links no such page).

With this, every page the explorer skips has been opened on the IM C3000 too.

`websys/config/getLogConfig.cgi` and `webprinter/config.cgi` take longer than 45 s on the MP C3003; they were read on
the IM C3000 and SP C360SNw.

**Names found only in the device's own script files** (served to every browser; the firmware itself is not read):
address book `adrsListLoadEntry`, `adrsGetUser`, `adrsGetGroup`, `adrsGetUserTemplate`, `adrsGetUserWizard`,
`adrsEditEntryList`, `adrsEditPassword`, `adrsDeleteEntry`, `adrsDeleteEntries`, `adrsConfDeleteEntry`,
`adrsDeleteLimitCount`, `adrsGetCertificate`, `adrsUploadCertificate`, `adrsDeleteCertificate`, `adrsFileDownload`
(export), `adrsUploadFile` / `adrsGetUploadResult` (import), `adrsMaintenance`, `urlInfo`; `connectTest` (connection
test, ajax.js); `storedJobProperty` (stored print jobs); password pages `mailConfGetPasswd`, `deliConfGetPasswd`,
`registAdminGetPasswd`. Pages that nothing links or scripts mention cannot be found without guessing; the firmware
is encrypted and licensed and is not analysed (see DISCLAIMER.md).

## 13. Jobs (`jobs.py`)

`websys/jobList/jobListGetList.cgi` (queue: "Waiting Job(s): n"; columns Status, Function, No., User Name, File Name,
Original, Quantity, Time Required) and `jobListGetHistory.cgi` (Function, No., User Name, File Name, Results, Result
Detail, Page(s), Quantity). Headers are `div.listTitle`, cells `td.listData`, the function is an icon's title. As
guest the device masks user and file names (`********`); as administrator they are shown. The integration reads both
every 2 minutes (sensors *Print queue* and *Last job*, the history as attributes).

## 15. "Needs attention": the printer's own messages

`binary_sensor.<printer>_needs_attention` collects every message the printer itself shows, from two places: the
SNMP alert table (`prtAlertDescription`, the `{code}` suffix removed) and the status page (`getStatus.cgi`: per
function its messages, plus the free-text `Messages1/2` rows). Routine messages (Energy Saver, Warming Up, Ready,
printing/scanning) are dropped. Known messages get a short translation and what to do (`_KNOWN` in
`binary_sensor.py`: paper out, misfeed/jam, toner low/empty, third-party toner, waste toner full, cover open,
staples); unknown ones are passed through unchanged, so nothing is lost. "Call Service" on the System line adds a
dealer line; a toner reported "near end" by SNMP adds a line only when no message already says it.

The printer often reports the same thing twice (e.g. "Independent-supplier Toner" in the alert table and
"Independent-supplier toner cartridge is set." on the status page); lines whose explanation is the same are merged.

Attributes: `reasons` (Home Assistant's language), `reasons_nl`, `reasons_en`, `reasons_es` (a dashboard picks its
own language), and `messages` (the raw texts). The same reasons are mirrored to a Repairs issue.

Seen on 02-12-2026: IM C3000 "No Paper: Tray 1", "Low: Magenta Toner"; MP C3003 "Call Service", "Low: Black Toner",
"Independent-supplier Toner". A real paper jam has not been observed yet; the jam patterns are from Ricoh's message
wording ("Paper Misfeed", "Jam") and are tested with sample texts only.

## 14. Lessons learned

- **Polling wakes a sleeping device.** Every web request (and an administrator login above all) takes a Ricoh out of its
  energy saver: it warms up, which is audible, and sleeps again a minute later. With the job list read every 2 minutes
  the MP C3003 woke all day (02-12-2026). SNMP is answered by the network card without waking it, so since 0.7.4 the
  integration reads SNMP first and, while the alert table shows "Energy Saver Mode", keeps the last web data (refreshed
  at most every 3 hours) and skips the job list.
- **A SOAP fault's code is not in its message:** `RicohSoapError.code` holds `COMMON_BAD_PARAMETER`; check both.

- Read before write; always log out; one administrator session at a time per device.
- Use the English pages; the labels are your stable keys.
- Labels are not unique (e.g. "minute(s)"): fall back to field names.
- Save targets and hidden fields live in JavaScript; check the explorer's `save` and `companions` before trusting a POST.
- Old devices are slow; budget 5–20 s per page.
- Device-specific settings (host name, location) should be protected against accidental changes: the integration's
  options have a list of protected labels.
