"""A plain-text status report: what the configuration page and counter list would show, from data already read."""
from __future__ import annotations

import datetime as dt


def status_report(title: str, host: str, data: dict, options: dict, controls: dict | None = None,
                  findings: list | None = None, now: dt.datetime | None = None) -> str:
    snmp, web, info = data.get("snmp") or {}, data.get("web") or {}, data.get("info") or {}
    lines = [f"STATUS REPORT - {title}", f"{(now or dt.datetime.now()):%d-%m-%Y %H:%M}", ""]

    def sec(name, items):
        items = [(k, v) for k, v in items if v not in (None, "", {}, [])]
        if items:
            lines.append(name.upper())
            lines.extend(f"  {k:<28} {v}" for k, v in items)
            lines.append("")
    sec("Device", [("Model", info.get("model")), ("Serial number", snmp.get("serial") or info.get("serial")),
                   ("Address", host), ("Status", web.get("system") or snmp.get("device_status"))])
    sec("Firmware", list((info.get("versions") or {}).items())[:8])
    sec("Installed options", list(options.items()))
    sec("Toner and supplies", [(k, f"{v['level']} %" if v.get("level") is not None else v.get("state"))
                               for k, v in (snmp.get("supplies") or snmp.get("toner") or {}).items()])
    sec("Paper", [(k, f"{v['level']} %  {v.get('media') or ''}".strip() if v.get("level") is not None else v.get("state"))
                  for k, v in (snmp.get("trays") or {}).items()])
    sec("Counters", [(v["name"], v["value"]) for v in (snmp.get("counter_table") or {}).values()]
        or list((snmp.get("counters") or {}).items()))
    if controls:
        sec("Settings", [(k.replace("_", " "), "on" if v is True else "off" if v is False else v)
                         for k, v in controls.items()])
    if findings:
        sec("Findings", [(f["level"], f["what"]) for f in findings if f.get("level") in ("warning", "advice")])
    return "\n".join(lines).rstrip() + "\n"
