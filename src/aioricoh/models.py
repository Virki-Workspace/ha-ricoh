"""Model family and a fitting icon from what the device tells about itself (SNMP sysDescr or the WIM model name).

Ricoh names say a lot: IM/MP/MP C = office MFP (A3, floor), IM C/MP C = colour, SP = smaller printers and MFPs
(SP C = colour, SP ...SF/SFNw = MFP), P/M/Pro = printers. Rebrands carry the same model numbers with other prefixes
(Savin, Lanier, Gestetner, Nashuatec, Rex-Rotary, Infotec), so we look at the number pattern, not the brand word.
Icons are Material Design Icons names, as Home Assistant uses them; users can override them per device.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

BRANDS = ("RICOH", "SAVIN", "LANIER", "GESTETNER", "NASHUATEC", "REX-ROTARY", "REX ROTARY", "INFOTEC", "NRG", "IKON")


@dataclass
class ModelInfo:
    brand: str | None
    model: str | None
    colour: bool | None
    mfp: bool | None
    kind: str           # "office_mfp", "small_mfp", "printer", "production", "unknown"
    icon: str


ICONS = {
    "office_mfp": "mdi:printer-pos-cog",       # large floor MFP with scanner
    "small_mfp": "mdi:printer-pos",
    "printer": "mdi:printer",
    "production": "mdi:printer-3d-nozzle-outline",
    "unknown": "mdi:printer-outline",
}
STATE_ICONS = {"down": "mdi:printer-off", "warning": "mdi:printer-alert", "error": "mdi:printer-alert",
               "printing": "mdi:printer-check"}


def identify(descr: str | None) -> ModelInfo:
    """'RICOH IM C3000 9.03.1 / RICOH Network Printer C model / RICOH Network Scanner C model' -> ModelInfo."""
    d = (descr or "").strip()
    up = d.upper()
    brand = next((b.title().replace("Rex Rotary", "Rex-Rotary") for b in BRANDS if up.startswith(b) or f" {b} " in f" {up} "), None)
    m = re.search(r"\b((?:IM|MP|SP|P|M|Pro|Aficio\s+\w+|LD|DSm|DSc|MPC)\s?C?\s?\d{3,5}\w*)", d, re.I)
    model = m.group(1).upper().replace("  ", " ") if m else None
    colour = None
    if model:
        colour = bool(re.match(r"(IM|MP|SP|P|M|PRO)\s?C\s?\d", model)) or "C MODEL" in up
    mfp = None
    if "SCANNER" in up or "COPIER" in up:
        mfp = True
    elif model and re.match(r"(IM|MP)\b", model):
        mfp = True
    elif model and re.search(r"SF\w*$|SFNW$", model):
        mfp = True
    elif model:
        mfp = False
    if model and model.startswith("PRO"):
        kind = "production"
    elif model and re.match(r"(IM|MP)\b", model):
        kind = "office_mfp"
    elif mfp:
        kind = "small_mfp"
    elif model:
        kind = "printer"
    else:
        kind = "unknown"
    return ModelInfo(brand, model, colour, mfp, kind, ICONS[kind])
