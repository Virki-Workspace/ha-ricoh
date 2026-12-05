# Changelog

All notable changes to the Ricoh integration and the `aioricoh` library. The newest version is on top. Versions follow
[semantic versioning](https://semver.org/); each version is a tagged release on GitHub, which HACS offers as an update.

## Unreleased

## 0.7.9 – 2026-12-05

### Added
- Brand images (icon and logo, normal and high resolution, transparent background) in
  `custom_components/ricoh/brand/`, so Home Assistant 2026.3 or later and the Marketplace show the Ricoh logo. Made
  from the public-domain Ricoh wordmark on Wikimedia Commons; the wordmark is a trademark of Ricoh.
- README (English, Dutch, Spanish): a My Home Assistant button that opens this repository in the
  Marketplace (Home Assistant 2026.11 or later).

### Changed
- Access per user asks the device only for the list of restrictable fields (one call) instead of reading every
  application restriction; on the MP C3003 those entries refuse every field, which cost about 20 seconds.

## 0.7.8 – 2026-12-02

### Fixed
- **Access per user** answers on the MP C3003. Measured with the 0.7.7 log: login 8 s, about 25 calls of 1 s, total
  about 40 s; but one entry refused every field, and that failed the whole list. Such entries are now skipped (logged
  at debug level) and the other users are returned. Checked on the MP C3003 (Tuinlaan): answers in about 25 s, no
  errors; the list is empty there because the device uses no user codes.

## 0.7.7 – 2026-12-02

### Added
- Debug log of every call to Ricoh's device services (address book, user counters, access per user): method, HTTP
  status or fault code, and the time it took. Turn it on with the logger `custom_components.ricoh` at level debug.

## 0.7.6 – 2026-12-02

### Fixed
- Access per user (`ricoh.user_access`) learns the fields a device refuses on the first user and skips them for the
  others. (It still did not answer on the MP C3003; see 0.7.8.)

### Added
- The message "Not Detected: Tray n" (tray not pushed in) is explained in English, Dutch and Spanish.
- This changelog.

## 0.7.5 – 2026-12-02

### Changed
- Access per user reads only the fields it needs.

## 0.7.4 – 2026-12-02

### Fixed
- **No longer wakes a sleeping printer.** Every web request took the device out of its energy saver; it warmed up
  audibly and slept again a minute later. While SNMP reports "Energy Saver Mode" the web page and the job list are no
  longer read; the last status is kept and refreshed at most every 3 hours.
- The fallback for refused fields (0.7.3) now really applies: SOAP fault codes are checked in `RicohSoapError.code`.

## 0.7.3 – 2026-12-02

### Fixed
- Access per user failed with `COMMON_BAD_PARAMETER` on the MP C3003; refused fields are now skipped.

### Changed
- Library and integration version numbers aligned.
- COMPATIBILITY.md: what is mapped and what is still open.

## 0.7.2 – 2026-12-02 (first public release)

### Added
- *Needs attention* lists every message the printer shows (paper jam, paper out, cover open, toner low or empty,
  third-party toner, waste toner full, service call) with what to do, in English, Dutch and Spanish
  (`reasons`, `reasons_nl`, `reasons_en`, `reasons_es`), also under Settings › Repairs; duplicates merged.
- Library module `aioricoh.messages` with the same explanations for other clients.
- README in Dutch and Spanish; `PAGES.md`, every Web Image Monitor page and form field per model (no values).
- GitHub checks: hassfest, HACS and tests.

### Fixed
- *Show address book* failed when the administrator password is empty.
- Logout no longer raises on devices that answer it with a malformed redirect.

## 0.7.0 – 2026-12-01

### Added
- Buttons *Cancel current print job* and *Cancel all print jobs*; sensors *Print queue* and *Last job*.
- Image *Panel screen* (what the operation panel shows, MP generation).

## 0.6.x – 2026-12-01

### Added
- Image *Picture* (the device's own picture, background made transparent), sensors *Installed options*, *Waste toner
  bottle space left*, paper size and type per tray, binary sensor *Online*, event *Alert*.
- Buttons *Print test page*, *Print status report*, *Show address book*, *Restart printer*; action `ricoh.print`.
- Grouping on the device page (sensors, controls, configuration, diagnostics); statistics per week and month.

## 0.5.0 – 2026-12-01

### Added
- Controls: switches *Bonjour*, *SSDP*, *SMB*, *Hide personal data on web page*; numbers *Sleep timer*, *Web page
  logout time*; text *Time server*. Sensors *Clock offset* and *Privacy and security findings*.

## 0.4.x – 2026-12-01

### Added
- Address book, counters and access per user through Ricoh's device services; `ricoh.explore` and
  `ricoh.privacy_review`.

### Fixed
- Pages with repeated field names (DNS servers 1–3) were read as one field; saving the IPv4 page could have cleared
  DNS 2 and 3.

## 0.3.0 and earlier – 2026-12-01

- First versions: status, toner, paper, counters, settings pages and changes with preview (`ricoh.get_settings`,
  `ricoh.get_form`, `ricoh.set_settings`, `ricoh.wim_call`).
