# Compatibility

Tested on 01-12-2026 against real devices (read only, as guest), plus what manuals and other projects report.

## Tested

| | IM C3000 | MP C3003 | SP C360SNw |
|---|---|---|---|
| Generation | IM (2019+), Smart Operation Panel | MP (2013–2019) | SP (small printer) |
| Firmware seen | System 9.03.1, NIB 19.11.1, WIM 10.02 | System 1.46, NIB 12.92, WIM 1.22 | not reached yet |
| Web Image Monitor layout | same frameset (`mainFrame.cgi`, `header.cgi`, `topPage.cgi`) | same | unknown; SP models often have a reduced WIM |
| HTTPS | optional | one device redirects http → https (self-signed), another has HTTPS off: both handled | — |
| Status page (`getStatus.cgi`) | toner bars `width/160`, attributes alt-then-width | same bars, attributes width-then-alt; extra *Messages* block (e.g. third-party toner) | — |
| Device info, counters, IPv4, Bonjour, AirPrint, email, SMB, syslog, webpage pages as guest | yes | yes | — |
| Wireless LAN, Extended Security pages | listed | not listed | — |
| Function Key Allocation, Paper, ssh pages | not listed | listed | — |
| Login form (`authForm.cgi` → `login.cgi`, base64 `userid`/`password`, `wimToken`) | yes | yes | — |
| SNMP v2c `public`, Ricoh toner OID `…367.3.2.1.2.24.1.1.5` | exact %, `-100` near end | exact %, `-2` unknown for a third-party cartridge | — |
| SNMP Ricoh counters (total, printer, copier) | yes | yes | — |
| SNMPv3 | on | on | on |
| Telnet (msh) port 23 | open | open | open |
| Device services `/DH/devicemanagement` (getProtocolVersion, no account) | version 214, over HTTP | version 213; on the device that redirects to HTTPS only over HTTPS (HTTP 404) | — |
| HTTPS with modern clients | refused: the device needs *unsafe legacy renegotiation* (OpenSSL 3 default off) | fine | — |

**Similarities:** the URL scheme, the login, the settings pages and the SNMP tree are the same from 2013 to 2020, so one
parser covers both generations. **Differences** are small and in markup: attribute order on the toner bars, an extra
messages block, and a few pages that exist on one generation only. The parser does not depend on attribute order.

## Measured differences (guest, 01-12-2026, explorer run on three devices)

| | IM C3000 | MP C3003 (2 devices) |
|---|---|---|
| Time per page | 0.2–1 s (printer settings 10 s) | 2–8 s (printer settings 13–17 s) |
| Pages found as guest | 49 | 50 |
| Only here | `funcAvailGet`, `getDeviceList`, `getWvLan`, `getExtendedSecurity` | `uiCustom/getApliLaunch`, `getHome`, `getSetting`, `getPaperConfig`, `sshGetSSHConfig` |
| eSCL scanning (`/eSCL/`) | yes, version 2.63 | no (404) |
| Open ports | 80 443 515 631 9100 3702 7443 53001 | 80 515 631 8080 9100 3702 7443 53001 (+443 on one) |
| IPv4 page section | "Ethernet + Wireless LAN" | "Ethernet" |
| DNS labels | `DNS Server1(DHCP)` when from DHCP | same; `DNS Server1` when set by hand |
| Web logout setting | "30minute(s)" | "30" |

## Administrator pages (explorer, 01-12-2026, four devices)

| | IM C3000 | MP C3003 (2 devices) | SP C360SNw |
|---|---|---|---|
| Pages as administrator | 86 | 81 and 83 (same firmware; one lacks the PS/RPDL tray pages) | 67 |
| Median time per page | 0.4 s | 3.6 s | 0.5 s |
| Only here | remote shutdown `getRemoteShutdown`, settings export/import `prefsImpExp`, security wizard `easySecurity`, syslog transfer `logTransfer`, central management `adrsCentraGet`, address-book search `getAdrsSearchSetting`, wireless LAN, USB device list, restrict functions | remote panel view `panelOperateGet`, home screen and function keys `uiCustom/*`, paper settings, ssh | — (no document server, no `uiCustom`) |
| Factory SNMP communities | `public` read-only, `admin` read-write, both active | `public`; `admin` read-write seen on one (the other was read with an older parser that merged the rows) | `public`, `admin` read-write |
| Administrator authentication on the panel | off | off | off |
| 3DES allowed | no | yes | yes |

The SP C360SNw, a small printer, uses the same Web Image Monitor (frameset, login, page names) as the large MFPs, so
the library works unchanged; it simply has fewer pages.

## Mapped since, and what is still open (02-12-2026)

- **SSL/TLS, SNMP, device and root certificate pages are mapped** as administrator on all three models (fields and
  choices in PAGES.md: `getSSLConfig`, `getSnmp`, `getSnmpV3`, `getMCertificateTop`, `getSiteCertConfig`). They can be
  read with `ricoh.get_settings` and changed with `ricoh.set_settings` (preview first). They are deliberately **not**
  switches in Home Assistant: a wrong TLS or SNMP setting can lock out the browser or the integration itself.
- **Machine reset** is a button (*Restart printer*); **cancel print jobs** too (DEVELOPERS.md section 11).
- **Certificates** (create a request on the device, install the signed certificate) are read-only mapped; installing is
  not built yet (needs a CA route and a test device).
- **Address book and user counters** through `/DH/` read correctly on the MP C3003 (tested 02-12-2026 with the
  administrator account). **Access per user** failed there with `COMMON_BAD_PARAMETER` because the device refuses one of
  the fields it lists itself; since 0.7.3 such fields are read one by one and the refused ones skipped. Writing (add,
  change, delete, reset) is implemented but not yet tested on a device.
- **`/DH/devicemanagement` `updateObject` for network settings** is not explored: it would mean changing a setting on a
  device to see what happens, and the web pages already change network settings with a preview and a read-back. A
  read-only look at which network objects `getObjects` lists is possible without risk.

## Reported by others (not tested here)

- The WIM login flow is the same on many MP, IM and Aficio models, and on Savin, Lanier and Gestetner versions of them.
  A few older firmwares accept the password in plain text instead of base64.
- Aficio-era models (before ~2012) use a different, older WIM and are not expected to work.
- The msh telnet command set (MP C6003 manual) covers host name, DHCP, IP, Bonjour and protocol switches, but not TLS
  versions, mail or certificates; this library does not use telnet.

Please report other models (model, firmware, what worked) so this table grows.
