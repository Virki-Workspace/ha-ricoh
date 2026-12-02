"""What is installed in a device, from what it reports anyway: configuration page, SNMP trays and outputs, functions."""
from __future__ import annotations

import re


def installed_options(info: dict, snmp: dict, web: dict) -> dict:
    """{option: detail}. Only what the device itself reports; nothing is guessed from the model name."""
    allp = (info or {}).get("all") or {}
    sysd = allp.get("System", {})
    langs = allp.get("Printer Language", {})
    out: dict = {}
    if info and info.get("memory"):
        out["Memory"] = info["memory"]
    ds = sysd.get("Document Server")
    if ds:
        m = re.search(r"Capacity\s*:\s*([\d.]+\s*[GMT]B)", ds)
        out["Hard disk (document server)"] = m.group(1) if m else ds
    for name, ver in langs.items():
        if ver and not set(str(ver)) <= {"-"} and re.search(r"PostScript|PS ?3|PDF|XPS|IPDS", name, re.I):
            out[name] = ver
    trays = [t for t in (snmp or {}).get("trays", {}) if not re.search(r"bypass", t, re.I)]
    if trays:
        out["Paper trays"] = len(trays)
        if len(trays) > 2:
            out["Paper feed unit"] = f"{len(trays) - 2} extra tray(s)"
    outs = (snmp or {}).get("outputs") or []
    fin = [o for o in outs if re.search(r"finisher", o, re.I)]
    if fin:
        out["Finisher"] = ", ".join(fin)
    if outs:
        out["Output trays"] = ", ".join(outs)
    if (web or {}).get("document_feeder"):
        out["Document feeder"] = web["document_feeder"]
    funcs = (web or {}).get("functions") or {}
    if any(re.match(r"fax", f, re.I) for f in funcs):
        out["Fax"] = "installed"
    return out
