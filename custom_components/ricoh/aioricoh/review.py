"""Privacy and hygiene review of a device's network settings: read-only, with suggested changes.

The suggestions are only advice: every change still goes through `RicohWim.apply()` (preview first). Defaults prefer
local or privacy-respecting services:

- time: the local router or `nl.pool.ntp.org` style pool servers (NTP Pool, volunteer-run) over vendor/cloud servers;
- DNS: the local router or resolver first, then Quad9 (9.9.9.9, no IP logging, Swiss law) or DNS4EU (86.54.11.x)
  over Google (8.8.8.8) and other ad-funded resolvers.
"""
from __future__ import annotations

import datetime as dt
import ipaddress
import re
from typing import Any

PRIVATE_DNS = {"9.9.9.9", "149.112.112.112", "9.9.9.11", "86.54.11.1", "86.54.11.11", "86.54.11.100", "86.54.11.13",
               "194.242.2.2", "194.242.2.3"}       # Quad9, DNS4EU, Mullvad
TRACKING_DNS = {"8.8.8.8": "Google", "8.8.4.4": "Google", "208.67.222.222": "OpenDNS (Cisco)",
                "208.67.220.220": "OpenDNS (Cisco)", "4.2.2.2": "Level3/Lumen", "4.2.2.1": "Level3/Lumen"}
DEFAULT_NTP = "nl.pool.ntp.org"
DEFAULT_DNS = "9.9.9.9"


def _rows(pages: dict, path: str) -> dict[str, str]:
    p = pages.get(path) or {}
    rows = p.get("rows", p) if isinstance(p, dict) else {}
    return {k.split(" / ")[-1]: v for k, v in rows.items()}


def _ip(v: str | None) -> str | None:
    try:
        return str(ipaddress.ip_address((v or "").strip()))
    except ValueError:
        return None


def review(pages: dict[str, Any], now: dt.datetime | None = None) -> list[dict[str, Any]]:
    """Findings for pages as returned by `explore()` (or {path: {label: value}} from `settings()`).
    Each finding: {topic, level (info|advice|warning), what, why, suggest: {page, changes} or None}."""
    out: list[dict[str, Any]] = []
    tcp = _rows(pages, "websys/netw/getTcp.cgi")
    dtm = _rows(pages, "websys/config/getDateTimeConfig.cgi")
    bon = _rows(pages, "websys/config/getRendezvousConfig.cgi")
    v6 = _rows(pages, "websys/netw/getTcpIpV6.cgi")

    gateway = _ip(tcp.get("Default Gateway Address"))
    full = (pages.get("websys/netw/getTcp.cgi") or {})
    full = full.get("rows", full) if isinstance(full, dict) else {}
    mode = next((v for k, v in full.items() if k.endswith("/ DNS Server") or k == "DNS Server"), None)
    if mode in ("Specify", "Auto-Obtain (DHCP)"):
        # administrator page: both sections are shown; the radio says which one is used
        sec = "Specify / " if mode == "Specify" else "Auto-Obtain (DHCP) / "
        dns = {k[len(sec):]: _ip(v) for k, v in full.items() if k.startswith(sec + "DNS Server")}
        from_dhcp = mode != "Specify"
    else:
        dns = {k: _ip(v) for k, v in tcp.items() if k.startswith("DNS Server") and k != "DNS Server"}
        from_dhcp = any("(DHCP)" in k for k in dns)
    for k, ip in dns.items():
        if ip and ip in TRACKING_DNS:
            out.append({"topic": "dns", "level": "advice",
                        "what": f"{k} is {ip} ({TRACKING_DNS[ip]})",
                        "why": "every name the device looks up (mail server, scan destinations) is seen by an "
                               "ad-funded resolver; prefer the local router or a non-logging resolver",
                        "suggest": None if from_dhcp else {"page": "ipv4", "changes": {k: DEFAULT_DNS}}})
    if from_dhcp:
        out.append({"topic": "dns", "level": "info", "what": "DNS servers come from DHCP",
                    "why": "change them on the DHCP server (router), not on the device", "suggest": None})

    sntp = (dtm.get("SNTP Server Name") or "").strip()
    if not sntp:
        out.append({"topic": "time", "level": "warning", "what": "no time server set",
                    "why": "the clock drifts; file names, logs and certificates depend on it",
                    "suggest": {"page": "date_time", "changes": {"SNTP Server Name": DEFAULT_NTP}},
                    "note": f"or the router ({gateway}) if it serves NTP" if gateway else None})
    elif re.search(r"(google|windows|apple|facebook|cloudflare)", sntp, re.I):
        out.append({"topic": "time", "level": "advice", "what": f"time server {sntp}",
                    "why": "a pool or local server reveals less", "suggest":
                        {"page": "date_time", "changes": {"SNTP Server Name": DEFAULT_NTP}}})
    m_d = re.search(r"(\d+)\D+(\d+)\D+(\d{4})", dtm.get("Set Date", ""))
    m_t = re.search(r"(\d+)\D+(\d+)", dtm.get("Set Time", ""))
    if m_d and m_t and now is not None:
        try:
            dev = dt.datetime(int(m_d.group(3)), int(m_d.group(2)), int(m_d.group(1)), int(m_t.group(1)), int(m_t.group(2)))
            off = abs((dev - now.replace(tzinfo=None, second=0, microsecond=0)).total_seconds()) / 60
            if off > 10:
                out.append({"topic": "time", "level": "warning", "what": f"device clock is {off:.0f} minutes off",
                            "why": "set a time server (above) or the clock by hand", "suggest": None})
        except ValueError:
            pass

    for label, page in (("DDNS", "ipv4"), ("WINS", "ipv4")):
        if tcp.get(label) == "Active":
            out.append({"topic": "discovery", "level": "advice", "what": f"{label} is active",
                        "why": "announces the host name to other servers; rarely needed in a small office",
                        "suggest": {"page": page, "changes": {label: "Inactive"}}})
    if v6.get("DDNS") == "Active" and v6.get("IPv6") != "Active":
        out.append({"topic": "discovery", "level": "info", "what": "IPv6 DDNS active while IPv6 is off",
                    "why": "no effect now", "suggest": None})
    for label in ("Computer Name", "Location"):
        v = bon.get(label) or ""
        if v and not re.match(r"^(RICOH|RNP|SAVIN|LANIER|GESTETNER|NRG)\b", v, re.I):
            out.append({"topic": "discovery", "level": "info", "what": f"Bonjour {label}: {v!r}",
                        "why": "shown to every device on the network (AirPrint, Mac and phone printer lists); keep "
                               "names and locations here only if that is intended", "suggest": None})
    for label in ("RSH/RCP", "FTP", "DIPRINT", "LPR"):
        if tcp.get(label) == "Active":
            out.append({"topic": "protocols", "level": "advice", "what": f"{label} is active",
                        "why": "old unencrypted protocol; switch off if nobody prints or scans that way "
                               "(IPP and port 9100 cover printing)",
                        "suggest": {"page": "ipv4", "changes": {label: "Inactive"}}})
    # Pages only an administrator can read (present when the input is an explorer result as administrator)
    snmp = (pages.get("websys/netw/getSnmp.cgi") or {}).get("rows", {})
    if any(str(v).startswith("public") and "Active" in str(v) for v in snmp.values()):
        out.append({"topic": "security", "level": "advice", "what": "SNMP community 'public' is active",
                    "why": "anyone on the network can read the device (status, counters, names); use SNMPv3 or a "
                           "non-default read-only community limited to your monitoring host", "suggest": None})
    if any("read-write" in str(v) and "Active" in str(v) for v in snmp.values()):
        out.append({"topic": "security", "level": "warning", "what": "an SNMP community with write access is active",
                    "why": "anyone on the network who knows (or guesses) the community name can change settings; "
                           "the factory default is 'admin'. Switch it off or limit it to one manager address",
                    "suggest": None})
    ssl = _rows(pages, "websys/config/getSSLConfig.cgi")
    if ssl.get("RC4", "").startswith("on"):
        out.append({"topic": "security", "level": "warning", "what": "RC4 encryption allowed", "why": "broken cipher",
                    "suggest": None})
    if ssl.get("3DES", "").startswith("on"):
        out.append({"topic": "security", "level": "advice", "what": "3DES encryption allowed",
                    "why": "weak cipher (Sweet32); AES alone is enough for current browsers", "suggest": None})
    adm = _rows(pages, "websys/config/getAdminAuthenticationManager.cgi")
    if adm.get("On Off") == "Off":
        out.append({"topic": "security", "level": "warning", "what": "administrator authentication is off",
                    "why": "machine and network settings can be changed on the operation panel without a login",
                    "suggest": None})
    rc = _rows(pages, "websys/atRemote/atRemoteSetupGet.cgi")
    if rc.get("Status") and rc.get("Status") != "Not Programmed":
        out.append({"topic": "privacy", "level": "info", "what": f"@Remote (RC Gate): {rc['Status']}",
                    "why": "the device reports counters and errors to Ricoh or the dealer; usual under a service "
                           "contract, check that it is agreed", "suggest": None})
    return out


REVIEW_PAGES = ["websys/netw/getTcp.cgi", "websys/config/getDateTimeConfig.cgi", "websys/config/getRendezvousConfig.cgi",
                "websys/netw/getTcpIpV6.cgi"]


async def review_device(w, now: dt.datetime | None = None) -> list[dict[str, Any]]:
    """Read the few pages the review needs (as guest: no login) and review them."""
    pages = {}
    for path in REVIEW_PAGES:
        try:
            pages[path] = (await w.page(path, admin=False)).as_dict()
            pages[path] = {f"{sec} / {k}": v for sec, d in pages[path].items() for k, v in d.items()}
        except Exception:                           # noqa: BLE001 - a missing page just gives fewer findings
            pages[path] = {}
    return review(pages, now or dt.datetime.now())
