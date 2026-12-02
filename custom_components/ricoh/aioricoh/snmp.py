"""SNMP reading for Ricoh devices (and the same hardware sold as Savin, Lanier, Gestetner, Nashuatec, Rex-Rotary, Infotec).

Standard Printer-MIB and Host-Resources-MIB first; Ricoh's private MIB (enterprise 367) for exact toner percentages,
which the standard MIB often reports only as -3 ("some remaining"). SNMPv3 (authPriv) is preferred; v2c works too.
Only reads: no public source documents which Ricoh OIDs are writable, so this module never sets anything.
"""
from __future__ import annotations

from dataclasses import dataclass

from pysnmp.hlapi.v3arch.asyncio import (CommunityData, ContextData, ObjectIdentity, ObjectType, SnmpEngine,
                                         UdpTransportTarget, UsmUserData, bulk_walk_cmd, get_cmd,
                                         usmHMACSHAAuthProtocol, usmHMAC192SHA256AuthProtocol, usmAesCfb128Protocol,
                                         usmDESPrivProtocol, usmHMACMD5AuthProtocol)

SYS_DESCR = "1.3.6.1.2.1.1.1.0"
SYS_NAME = "1.3.6.1.2.1.1.5.0"
SYS_LOCATION = "1.3.6.1.2.1.1.6.0"
SYS_UPTIME = "1.3.6.1.2.1.1.3.0"
HR_DEVICE_STATUS = "1.3.6.1.2.1.25.3.2.1.5.1"          # 1 unknown 2 running 3 warning 4 testing 5 down
HR_PRINTER_STATUS = "1.3.6.1.2.1.25.3.5.1.1.1"         # 1 other 2 unknown 3 idle 4 printing 5 warmup
PRT_SERIAL = "1.3.6.1.2.1.43.5.1.1.17.1"
PRT_LIFE_COUNT = "1.3.6.1.2.1.43.10.2.1.4.1.1"
PRT_SUPPLY_DESC = "1.3.6.1.2.1.43.11.1.1.6.1"
PRT_SUPPLY_MAX = "1.3.6.1.2.1.43.11.1.1.8.1"
PRT_SUPPLY_LEVEL = "1.3.6.1.2.1.43.11.1.1.9.1"
PRT_ALERT_DESC = "1.3.6.1.2.1.43.18.1.1.8.1"
PRT_ALERT_SEVERITY = "1.3.6.1.2.1.43.18.1.1.2.1"        # 1 other 3 critical 4 warning 5 warningBinaryChangeEvent
RICOH_TONER_NAME = "1.3.6.1.4.1.367.3.2.1.2.24.1.1.3"
RICOH_TONER_LEVEL = "1.3.6.1.4.1.367.3.2.1.2.24.1.1.5"  # 0-100, or -100 near end, -3 some remaining, -2 unknown
RICOH_COUNTER_TOTAL = "1.3.6.1.4.1.367.3.2.1.2.19.1.0"
RICOH_COUNTER_PRINTER = "1.3.6.1.4.1.367.3.2.1.2.19.2.0"
RICOH_COUNTER_COPIER = "1.3.6.1.4.1.367.3.2.1.2.19.4.0"
RICOH_SERIAL = "1.3.6.1.4.1.367.3.2.1.2.1.4.0"
PRT_OUTPUT_NAME = "1.3.6.1.2.1.43.9.2.1.7.1"           # output trays: internal tray, finisher trays
PRT_INPUT_UNIT = "1.3.6.1.2.1.43.8.2.1.3.1"            # 3 = 1/10000 inch, 4 = micrometre
PRT_INPUT_FEED = "1.3.6.1.2.1.43.8.2.1.4.1"            # paper dimension in feed direction
PRT_INPUT_XFEED = "1.3.6.1.2.1.43.8.2.1.5.1"           # and across
PAPER_SIZES = {(210, 297): "A4", (297, 420): "A3", (148, 210): "A5", (320, 450): "SRA3", (225, 320): "SRA4",
               (216, 279): "Letter", (216, 356): "Legal", (279, 432): "Ledger", (182, 257): "B5", (257, 364): "B4"}


def paper_size(mm: tuple[int, int]) -> str:
    """Name of a paper size within 2 mm, else the dimensions."""
    for (a, b), name in PAPER_SIZES.items():
        if abs(mm[0] - a) <= 2 and abs(mm[1] - b) <= 2:
            return name
    return f"{mm[0]} x {mm[1]} mm"


PRT_INPUT_NAME = "1.3.6.1.2.1.43.8.2.1.13.1"
PRT_INPUT_LEVEL = "1.3.6.1.2.1.43.8.2.1.10.1"       # -3 some remaining, -2 unknown, 0 empty
PRT_INPUT_MAX = "1.3.6.1.2.1.43.8.2.1.9.1"
PRT_INPUT_MEDIA = "1.3.6.1.2.1.43.8.2.1.12.1"
RICOH_COUNTER_TYPE = "1.3.6.1.4.1.367.3.2.1.2.19.5.1.2"    # Ricoh's counter table: type code, name, value
RICOH_COUNTER_NAME = "1.3.6.1.4.1.367.3.2.1.2.19.5.1.5"
RICOH_COUNTER_VALUE = "1.3.6.1.4.1.367.3.2.1.2.19.5.1.9"
# Type codes seen on IM C3000 and MP C3003 (01-12-2026): 10 machine total, 200 copy total, 201 copy b&w, 203 copy full colour,
# 300 fax total, 400 print total, 401 print b&w, 403 print full colour, 608 all prints colour, 609 all prints b&w.
COUNTER_CODES = {10: "total", 200: "copy_total", 201: "copy_bw", 203: "copy_color", 300: "fax_total", 400: "print_total",
                 401: "print_bw", 403: "print_color", 608: "color_total", 609: "bw_total"}

DEVICE_STATUS = {1: "unknown", 2: "running", 3: "warning", 4: "testing", 5: "down"}
PRINTER_STATUS = {1: "other", 2: "unknown", 3: "idle", 4: "printing", 5: "warmup"}
_AUTH = {"MD5": usmHMACMD5AuthProtocol, "SHA": usmHMACSHAAuthProtocol, "SHA256": usmHMAC192SHA256AuthProtocol}
_PRIV = {"DES": usmDESPrivProtocol, "AES": usmAesCfb128Protocol}


@dataclass
class SnmpAuth:
    """v2c: community only. v3: user plus auth/priv keys (authPriv recommended)."""
    community: str | None = "public"
    user: str | None = None
    auth_key: str | None = None
    priv_key: str | None = None
    auth_protocol: str = "SHA"
    priv_protocol: str = "AES"

    def data(self):
        if self.user:
            return UsmUserData(self.user, self.auth_key, self.priv_key,
                               authProtocol=_AUTH[self.auth_protocol.upper()] if self.auth_key else None,
                               privProtocol=_PRIV[self.priv_protocol.upper()] if self.priv_key else None)
        return CommunityData(self.community or "public", mpModel=1)


def _val(v):
    s = v.prettyPrint()
    try:
        return int(s)
    except ValueError:
        if s.startswith("0x"):
            try:
                return bytes.fromhex(s[2:]).decode("utf-8", "replace").strip("\x00 ")
            except ValueError:
                return s
        return s.strip()


class RicohSnmp:
    def __init__(self, host: str, auth: SnmpAuth | None = None, port: int = 161, timeout: float = 3.0, retries: int = 1):
        self.host, self.port, self.auth = host, port, auth or SnmpAuth()
        self.timeout, self.retries = timeout, retries
        self._engine = SnmpEngine()
        self._warm_up()

    def _warm_up(self) -> None:
        """Load pysnmp's MIB modules now, so the first request does no file I/O. The constructor reads files: create the
        object in an executor (Home Assistant: hass.async_add_executor_job(RicohSnmp, host, auth))."""
        try:
            builder = self._engine.get_mib_builder()
            builder.load_modules()
            from pysnmp.smi import view
            self._engine.cache["mibViewController"] = view.MibViewController(builder)
        except Exception:                     # warming up is an optimisation only
            pass

    async def _target(self):
        return await UdpTransportTarget.create((self.host, self.port), timeout=self.timeout, retries=self.retries)

    async def get(self, *oids: str) -> dict[str, object]:
        err, status, _, binds = await get_cmd(self._engine, self.auth.data(), await self._target(), ContextData(),
                                              *(ObjectType(ObjectIdentity(o)) for o in oids))
        if err:
            raise ConnectionError(f"{self.host}: SNMP {err}")
        out = {}
        for name, v in binds:
            if v.__class__.__name__ in ("NoSuchObject", "NoSuchInstance", "EndOfMibView"):
                continue
            out[str(name)] = _val(v)
        return out

    async def walk(self, oid: str) -> dict[str, object]:
        out = {}
        async for err, status, _, binds in bulk_walk_cmd(self._engine, self.auth.data(), await self._target(),
                                                          ContextData(), 0, 25, ObjectType(ObjectIdentity(oid)),
                                                          lexicographicMode=False):
            if err or status:
                break
            for name, v in binds:
                out[str(name)[len(oid) + 1:]] = _val(v)
        return out

    async def status(self) -> dict:
        """Everything a dashboard needs, in one dict. Missing parts are left out rather than guessed."""
        g = await self.get(SYS_DESCR, SYS_NAME, SYS_LOCATION, SYS_UPTIME, HR_DEVICE_STATUS, HR_PRINTER_STATUS,
                           PRT_SERIAL, PRT_LIFE_COUNT, RICOH_COUNTER_TOTAL, RICOH_COUNTER_PRINTER,
                           RICOH_COUNTER_COPIER, RICOH_SERIAL)
        out = {
            "description": g.get(SYS_DESCR), "name": g.get(SYS_NAME), "location": g.get(SYS_LOCATION),
            "uptime_s": (g[SYS_UPTIME] // 100) if isinstance(g.get(SYS_UPTIME), int) else None,
            "device_status": DEVICE_STATUS.get(g.get(HR_DEVICE_STATUS), g.get(HR_DEVICE_STATUS)),
            "printer_status": PRINTER_STATUS.get(g.get(HR_PRINTER_STATUS), g.get(HR_PRINTER_STATUS)),
            "serial": g.get(RICOH_SERIAL) or g.get(PRT_SERIAL),
            "counters": {k: g.get(o) for k, o in (("total", RICOH_COUNTER_TOTAL), ("printer", RICOH_COUNTER_PRINTER),
                                                   ("copier", RICOH_COUNTER_COPIER), ("engine", PRT_LIFE_COUNT))
                         if isinstance(g.get(o), int)},
        }
        names, levels = await self.walk(RICOH_TONER_NAME), await self.walk(RICOH_TONER_LEVEL)
        toner = {}
        for i, lvl in levels.items():
            name = str(names.get(i) or f"toner {i}")
            toner[name] = {"level": lvl if isinstance(lvl, int) and lvl >= 0 else None,
                           "state": {-100: "near end", -3: "some remaining", -2: "unknown"}.get(lvl, "ok" if isinstance(lvl, int) and lvl >= 0 else str(lvl))}
        if not toner:                                   # standard Printer-MIB as fallback
            desc, mx, lv = await self.walk(PRT_SUPPLY_DESC), await self.walk(PRT_SUPPLY_MAX), await self.walk(PRT_SUPPLY_LEVEL)
            for i, d in desc.items():
                m, v = mx.get(i), lv.get(i)
                toner[str(d)] = {"level": round(v * 100 / m) if isinstance(v, int) and isinstance(m, int) and m > 0 and v >= 0 else None,
                                 "state": "some remaining" if v == -3 else "ok" if isinstance(v, int) and v >= 0 else str(v)}
        out["toner"] = toner
        # every supply of the standard Printer-MIB (toner and the waste toner bottle; these models report no drum)
        desc, mx, lv = await self.walk(PRT_SUPPLY_DESC), await self.walk(PRT_SUPPLY_MAX), await self.walk(PRT_SUPPLY_LEVEL)
        supplies = {}
        for i, d in desc.items():
            m, v = mx.get(i), lv.get(i)
            supplies[str(d)] = {"level": round(v * 100 / m) if isinstance(v, int) and isinstance(m, int) and m > 0 and v >= 0 else None,
                                "state": {-3: "some remaining", -2: "unknown", -1: "other"}.get(v, "ok") if isinstance(v, int) else "unknown"}
        out["supplies"] = supplies
        out["outputs"] = [str(v) for _, v in sorted((await self.walk(PRT_OUTPUT_NAME)).items()) if str(v).strip()]
        names, levels, maxes, media = (await self.walk(PRT_INPUT_NAME), await self.walk(PRT_INPUT_LEVEL),
                                       await self.walk(PRT_INPUT_MAX), await self.walk(PRT_INPUT_MEDIA))
        units, feed, xfeed = (await self.walk(PRT_INPUT_UNIT), await self.walk(PRT_INPUT_FEED),
                              await self.walk(PRT_INPUT_XFEED))
        trays = {}
        for i, n in names.items():
            lv, mx = levels.get(i), maxes.get(i)
            pct = round(lv * 100 / mx) if isinstance(lv, int) and isinstance(mx, int) and lv >= 0 and mx > 0 else None
            state = ("empty" if lv == 0 else {-3: "some", -2: "unknown"}.get(lv, "ok")) if isinstance(lv, int) else "unknown"
            div = {3: 254, 4: 1000}.get(units.get(i))          # ten-thousandths of an inch / micrometres -> mm
            f, x = feed.get(i), xfeed.get(i)
            mm = (round(min(f, x) / div), round(max(f, x) / div)) if div and isinstance(f, int) and isinstance(x, int) and f > 0 and x > 0 else None
            trays[str(n)] = {"level": pct, "state": state, "sheets": lv if isinstance(lv, int) and lv >= 0 else None,
                             "capacity": mx if isinstance(mx, int) and mx > 0 else None, "media": media.get(i),
                             "size_mm": f"{mm[0]} x {mm[1]}" if mm else None, "size": paper_size(mm) if mm else None}
        out["trays"] = trays
        types, cnames, values = (await self.walk(RICOH_COUNTER_TYPE), await self.walk(RICOH_COUNTER_NAME),
                                 await self.walk(RICOH_COUNTER_VALUE))
        table = {}
        for i, code in types.items():
            v = values.get(i)
            if isinstance(v, int) and isinstance(code, int):
                table.setdefault(code, {"name": str(cnames.get(i, code)), "value": v})
        out["counter_table"] = {str(k): v for k, v in sorted(table.items())}
        for code, key in COUNTER_CODES.items():
            if code in table and key not in out["counters"]:
                out["counters"][key] = table[code]["value"]
        alerts = await self.walk(PRT_ALERT_DESC)
        sev = await self.walk(PRT_ALERT_SEVERITY)
        out["alerts"] = [{"text": str(t), "severity": {3: "critical", 4: "warning"}.get(sev.get(i), "other")}
                         for i, t in alerts.items() if str(t).strip()]
        return out

    def close(self) -> None:
        try:
            self._engine.close_dispatcher()
        except Exception:
            pass
