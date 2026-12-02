# Credits and sources

aioricoh is our own code, but it would have taken much longer without the people who documented Ricoh's interfaces before
us. Thank you. Projects without a licence were read for facts only; no code was copied from them.

## Projects

- **gheeres/Ricoh.NET** by Gerald Heeres (MIT): the WSDLs of `/DH/devicemanagement` and `/DH/udirectory`, the object
  classes for per-user counters (`usageCounter.userCounter`) and access control (`usageControl.userRestrict`,
  `usageControl.applRestrict`), the access-control field names per function, and the lesson that `*Account` and `*Total`
  counters are not writable on older firmware. Our `aioricoh.soap` follows its way of working. https://github.com/gheeres/Ricoh.NET
- **MeyerOppelt/ricoh-ldap-sync** by Meyer Oppelt (MIT): a clear written description of the address-book protocol
  (sessions, searchObjects paging, entry properties, index tabs, model differences), which `aioricoh.soap` follows.
  https://github.com/MeyerOppelt/ricoh-ldap-sync
- **desjardinsm/RicohAddressBook**: the PowerShell module ricoh-ldap-sync learned the address-book service from.
  https://github.com/desjardinsm/RicohAddressBook
- **adam-nielsen/libmfd** and **python-aficio2060** (fsmi, Karlsruhe): the early pioneers Ricoh.NET credits.
- **DSorlov/snmp_printer** (MIT): Home Assistant SNMP printer integration that shows what users expect from a printer card.
  https://github.com/DSorlov/snmp_printer
- **epiphany40223/epiphany**: the Web Image Monitor login flow (wimToken, base64 fields, session cookies).
  https://github.com/epiphany40223/epiphany
- **phannguyenbuu/printagent**: the get-page/set-page pattern for changing a WIM setting.
- **Seiiyes/ricoh**, **lanyen007/FLGPQT**, **WTFox/printers**: login variants and success checks across firmware.
- **WhatWeb** (`ricoh-photocopier` plugin): the read-only WIM pages that identify a device.
- **fawno/WAMP-Tools** and **Observium MIB database**: public copies of the Ricoh private MIB (toner and counter OIDs).
- **jasoncheng7115/jt-doc-tools** (AGPL) and **fsmi/python-aficio2060** (GPL): other `/DH/` services; read only, not used.

## Documentation

- Ricoh user and network manuals, in particular the telnet (msh) command reference of the MP C6003 series
  (manuals.ricoh.com), and the Security Reference that confirms certificates can only be installed through WIM.
- RFC 3805 (Printer-MIB) and RFC 2790 (Host-Resources-MIB).
- Model cross-references between Ricoh, Savin, Lanier, Gestetner, Nashuatec, Rex-Rotary and Infotec (e.g. precisionroller.com).

## Built and tested by

Virki, on a Ricoh IM C3000 and two MP C3003s (2026). Code written with Claude (Anthropic).
