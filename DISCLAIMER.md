# Disclaimer

**No affiliation.** aioricoh and the Home Assistant integration "Ricoh" are an independent community project.
They are not made, sponsored, endorsed, reviewed or supported by Ricoh Company, Ltd. or any of its subsidiaries,
distributors or service partners, nor by Savin, Lanier, Gestetner, Nashuatec, Rex-Rotary, Infotec or any other brand
named here. Do not contact Ricoh or your dealer about this software.

**Trademarks.** Ricoh, Web Image Monitor, @Remote, Savin, Lanier, Gestetner, Nashuatec, Rex-Rotary, Infotec and other
names are trademarks or registered trademarks of their owners. They are used here only to say which devices this
software works with (nominative use). No logos of these companies are included or distributed with this project.

**Copyright.** All code here is written for this project and published under the MIT licence (see LICENSE). It contains
no Ricoh firmware, documentation, scripts or other copyrighted material. Page names, field names and protocol details
are described only as far as needed for interoperability with devices you own or manage. Other projects that inspired
this work are credited in CREDITS.md under their own licences.

**No warranty, own risk.** The software is provided "as is", without warranty of any kind (see LICENSE). Changing
settings on a printer can make it unreachable on the network, stop scanning or printing, or lock out users. Every change
is shown as a preview first and only sent after an explicit confirmation, but you remain responsible for what you
confirm. Make a note of the current settings before changing them.

**Not for professional or critical use.** This is a hobby and home-lab project, meant for small offices and personal
use. It is not certified, audited or supported for production, regulated, medical, legal or other critical
environments, and it does not replace Ricoh's own management tools or your service contract. Changing settings that a
service technician manages may affect your maintenance agreement; check with your dealer first.

**Service and factory menus.** This project does not open, unlock or change the service (SP) or factory menus, does not
bypass any security on the device, and does not use undocumented maintenance interfaces. It only uses what the device
offers to an administrator over the network: its web pages, SNMP and the device services its own tools use.

**Privacy.** The software runs locally; it sends nothing to the authors or to any third party. It can read personal data
stored on the device (address book, user codes, per-user counters, job and document lists). It only does so when you
ask for it, never stores passwords in logs or results, and never downloads documents from the document server. If you
manage a device that other people use, you are the controller of their data under the GDPR (AVG) or similar laws:
inform them and only read what you need.

**Security.** Many devices ship with a default administrator account and an empty or well-known password. Change it on
the device before connecting this software. Store the account only in Home Assistant (or another secret store), never
in scripts or repositories.
