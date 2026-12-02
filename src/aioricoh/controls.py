"""A small, safe set of settings as controls (switch, number, text), plus a test page and the clock offset.

Only settings that cannot take the device off the network are here: no IP, DNS, DHCP or host name (those stay with
`RicohWim.apply()` and its preview). Each control is one field on one administrator page; the page is read, only that
field changes, and the whole form is sent back the way the browser does (see DEVELOPERS.md, 'Saving').
Field names were checked on IM C3000, MP C3003 and SP C360SNw (December 2026); a control whose field a model lacks is
simply not offered.
"""
from __future__ import annotations

import asyncio
import datetime as dt
from dataclasses import dataclass

from .client import PAGES, RicohError

SSDP = "websys/netw/getSsdp.cgi"


@dataclass(frozen=True)
class ControlSpec:
    key: str
    page: str            # named page or WIM path
    field: str           # form field name
    kind: str            # switch | number | text
    on: str = "true"     # switch: option values
    off: str = "false"
    minimum: float = 0
    maximum: float = 0
    unit: str | None = None
    icon: str | None = None


CONTROLS: list[ControlSpec] = [
    ControlSpec("bonjour", "bonjour", "enableProtocolIPv4", "switch", icon="mdi:bonjour"),
    ControlSpec("ssdp", SSDP, "ssdp", "switch", icon="mdi:lan-connect"),
    ControlSpec("smb", "smb", "smb", "switch", icon="mdi:folder-network"),
    ControlSpec("hide_personal_info", "webpage", "webPersonalHideSet", "switch", icon="mdi:incognito"),
    ControlSpec("sleep_timer", "timer", "autoOffTimeout_min", "number", minimum=1, maximum=240, unit="min",
                icon="mdi:power-sleep"),
    ControlSpec("web_logout", "webpage", "logoutTime", "number", minimum=3, maximum=60, unit="min",
                icon="mdi:logout"),
    ControlSpec("time_server", "date_time", "sntpServerAddress", "text", icon="mdi:clock-check-outline"),
]


def _pages() -> dict[str, list[ControlSpec]]:
    out: dict[str, list[ControlSpec]] = {}
    for c in CONTROLS:
        out.setdefault(PAGES.get(c.page, c.page), []).append(c)
    return out


def clock_offset(controls: dict, now: dt.datetime) -> float | None:
    """Minutes the device clock is ahead (+) or behind (-), from the date/time page's form fields."""
    try:
        g = {k: int(controls[k].value) for k in ("rtcDate_day", "rtcDate_month", "rtcDate_year", "rtcTime_hour",
                                                   "rtcTime_min")}
    except (KeyError, TypeError, ValueError):
        return None
    dev = dt.datetime(g["rtcDate_year"], g["rtcDate_month"], g["rtcDate_day"], g["rtcTime_hour"], g["rtcTime_min"])
    return round((dev - now.replace(tzinfo=None, second=0, microsecond=0)).total_seconds() / 60)


async def read_controls(w, now: dt.datetime | None = None) -> dict:
    """Current value of every control the device has (as administrator), plus 'clock_offset' in minutes."""
    values: dict = {}
    for path, specs in _pages().items():
        try:
            page = await w.page(path, admin=True)
        except RicohError:
            continue
        controls = {n: c for f in page.forms.values() for n, c in f.controls.items()}
        for s in specs:
            c = controls.get(s.field)
            if c is None:
                continue
            if s.kind == "switch":
                values[s.key] = None if c.value is None else c.value == s.on
            elif s.kind == "number":
                try:
                    values[s.key] = float(c.value)
                except (TypeError, ValueError):
                    values[s.key] = None
            else:
                values[s.key] = c.value or ""
        if path == PAGES["date_time"] and now is not None:
            values["clock_offset"] = clock_offset(controls, now)
    return values


async def set_control(w, spec: ControlSpec, value, *, check=None):
    """Change one control; returns the ApplyResult (page read back and differences)."""
    if spec.kind == "switch":
        v = spec.on if value else spec.off
    elif spec.kind == "number":
        n = int(round(float(value)))
        if not spec.minimum <= n <= spec.maximum:
            raise RicohError(f"{spec.key}: {n} is outside {spec.minimum:g}-{spec.maximum:g}")
        v = str(n)
    else:
        v = str(value).strip()
    return await w.apply(spec.page, {spec.field: v}, check=check)


def make_test_page_job(text: str) -> bytes:
    """A plain-text job wrapped in PJL, accepted by Ricoh printers on port 9100 (raw)."""
    uel = b"\x1b%-12345X"
    body = text.replace("\n", "\r\n").encode("ascii", "replace")
    return (uel + b"@PJL JOB NAME=\"Test page\"\r\n@PJL ENTER LANGUAGE=PCL\r\n" + b"\x1bE" + body + b"\x0c\x1bE"
            + uel + b"@PJL EOJ\r\n" + uel)


async def print_test_page(host: str, text: str, port: int = 9100, timeout: float = 15.0) -> None:
    """Send one plain-text page to the printer (raw port 9100)."""
    reader, writer = await asyncio.wait_for(asyncio.open_connection(host, port), timeout)
    try:
        writer.write(make_test_page_job(text))
        await asyncio.wait_for(writer.drain(), timeout)
    finally:
        writer.close()
        try:
            await writer.wait_closed()
        except OSError:
            pass


def file_job(data: bytes, kind: str, copies: int = 1) -> bytes:
    """A PDF, PostScript or PCL file wrapped in PJL for port 9100 (the device must have that language; see the
    installed options)."""
    lang = {"pdf": "PDF", "ps": "POSTSCRIPT", "pcl": "PCL"}[kind]
    uel = b"\x1b%-12345X"
    head = f"@PJL JOB NAME=\"Home Assistant\"\r\n@PJL SET COPIES={max(1, min(int(copies), 99))}\r\n" \
           f"@PJL ENTER LANGUAGE={lang}\r\n"
    return uel + head.encode() + data + uel + b"@PJL EOJ\r\n" + uel


async def send_raw(host: str, job: bytes, port: int = 9100, timeout: float = 30.0) -> None:
    reader, writer = await asyncio.wait_for(asyncio.open_connection(host, port), timeout)
    try:
        writer.write(job)
        await asyncio.wait_for(writer.drain(), timeout)
    finally:
        writer.close()
        try:
            await writer.wait_closed()
        except OSError:
            pass


async def restart_device(w) -> None:
    """Restart the device ("Reset the Machine", as administrator): read the confirmation page
    (websys/webArch/getMachineReset.cgi, form1 with wimToken and accessConf) and post it to setMachineReset.cgi,
    exactly as its OK button does. The device is unreachable for a few minutes afterwards."""
    from .parse import parse_page
    page = parse_page(await w.raw("websys/webArch/getMachineReset.cgi", admin=True))
    form = page.forms.get("form1")
    if form is None or "wimToken" not in form.controls:
        raise RicohError("this device offers no 'Reset the Machine' page for this account")
    try:
        await w.raw("websys/webArch/setMachineReset.cgi", admin=True, method="POST",
                    data=form.post_pairs(form.payload()))
    except (RicohError, OSError, asyncio.TimeoutError):
        pass                                     # the device may drop the connection while it restarts
    w.logged_in = False                          # the session ends with the restart


async def cancel_print_job(w, all_jobs: bool = False) -> None:
    """"Reset Printer Job" (as administrator): webprinter/jobReset.cgi shows a form (hideform: wimToken, operate,
    mode, kind) whose buttons call Operate(1, kind, 0 | 1): operate=1 and kind=0 for the current job, 1 for all."""
    from .parse import parse_page
    page = parse_page(await w.raw("webprinter/jobReset.cgi", admin=True))
    form = page.forms.get("hideform")
    if form is None or "wimToken" not in form.controls:
        raise RicohError("this device offers no 'Reset Printer Job' page for this account")
    data = dict(form.payload())
    data.update(operate="1", kind="1" if all_jobs else "0")
    await w.raw("webprinter/jobReset.cgi", admin=True, method="POST", data=data)
