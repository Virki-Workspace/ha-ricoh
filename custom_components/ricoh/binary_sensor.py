from __future__ import annotations

import re

from homeassistant.components.binary_sensor import BinarySensorDeviceClass, BinarySensorEntity
from homeassistant.const import EntityCategory

from .entity import RicohEntity


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([RicohProblem(entry.runtime_data), RicohOnline(entry.runtime_data)])


_ROUTINE = re.compile(r"energy saver|warming up|status ok|^ready|^online|sleep mode|low power|"
                      r"^printing|^scanning|^copying|^processing|cooling down", re.I)


def _explain(m: str, t: dict) -> str:
    """The printer's own message, with a short translation and what to do for the common ones."""
    for pat, key in _KNOWN:
        mt = pat.search(m)
        if mt:
            parts = [_local(g, t) for g in mt.groups()]
            return f"{t[key].format(*parts)} ({m})"
    return m


def _local(word: str, t: dict) -> str:
    """Tray and colour names in the user's language ('Tray 2' -> 'Lade 2', 'Black' -> 'zwarte')."""
    w = word.strip()
    c = t["colours"].get(w.lower())
    if c:
        return c
    return re.sub(r"(?i)^(paper )?tray", t.get("tray", "Tray"), re.sub(r"(?i)^bypass tray", t.get("bypass", "Bypass tray"), w))


_KNOWN = [(re.compile(r"no paper:?\s*(.*)", re.I), "no_paper"), (re.compile(r"(?:misfeed|paper jam|jam)\b:?\s*(.*)", re.I), "jam"),
          (re.compile(r"low:?\s*(\w+) toner", re.I), "low_toner"), (re.compile(r"(?:replace|empty|toner end):?\s*(\w+) toner", re.I), "toner_out"),
          (re.compile(r"independent-supplier toner|independent-supplier toner cartridge", re.I), "third_party"),
          (re.compile(r"waste toner.*(?:full|almost full)()", re.I), "waste"), (re.compile(r"cover open:?\s*(.*)", re.I), "cover"),
          (re.compile(r"(?:add|load) staples()", re.I), "staples"),
          (re.compile(r"not detected:?\s*(.*)", re.I), "not_detected"), (re.compile(r"check you have a toner cartridge replacement()", re.I), "spare")]

_TEXT = {
    "en": {"service": "the printer asks for a service visit (Call Service): contact the dealer; the code is on the "
                      "printer's screen",
           "toner": "{colour} toner almost empty: order a new cartridge", "alert": "{text}",
           "colours": {"black": "black", "cyan": "cyan", "magenta": "magenta", "yellow": "yellow"},
           "no_paper": "paper out: {} – load paper", "jam": "paper jam {} – open the printer and remove the paper; "
           "the screen shows where", "low_toner": "{} toner low", "toner_out": "{} toner empty – replace the cartridge",
           "third_party": "a cartridge from another supplier is fitted; the printer cannot read its level",
           "waste": "waste toner bottle (almost) full – replace it", "cover": "a cover is open {} – close it",
           "staples": "add staples", "tray": "Tray", "bypass": "Bypass tray", "spare": "make sure a spare cartridge is at hand",
           "not_detected": "{} not detected – push it in fully"},
    "nl": {"service": "de printer vraagt om een monteur (Call Service): bel de leverancier; de code staat op het "
                      "scherm van de printer",
           "toner": "{colour} toner bijna op: bestel een nieuwe cartridge", "alert": "{text}",
           "colours": {"black": "zwarte", "cyan": "cyaan", "magenta": "magenta", "yellow": "gele"},
           "no_paper": "papier op: {} – vul papier bij", "jam": "papierstoring {} – open de printer en haal het papier "
           "eruit; het scherm laat zien waar", "low_toner": "{} toner bijna op", "toner_out": "{} toner op – "
           "vervang de cartridge", "third_party": "er zit een cartridge van een andere leverancier in; de printer kan "
           "het niveau niet lezen", "waste": "restonerfles (bijna) vol – vervangen", "cover": "er staat een klep "
           "open {} – sluit hem", "staples": "nietjes bijvullen", "tray": "lade", "bypass": "handinvoer", "spare": "zorg dat er een reservecartridge klaarligt",
           "not_detected": "{} niet gevonden – duw hem helemaal dicht"},
    "es": {"service": "la impresora pide una visita técnica (Call Service): llame al distribuidor; el código aparece "
                      "en la pantalla de la impresora",
           "toner": "tóner {colour} casi vacío: pida un cartucho nuevo", "alert": "{text}",
           "colours": {"black": "negro", "cyan": "cian", "magenta": "magenta", "yellow": "amarillo"},
           "no_paper": "sin papel: {} – cargue papel", "jam": "atasco de papel {} – abra la impresora y retire el papel; "
           "la pantalla indica dónde", "low_toner": "tóner {} bajo", "toner_out": "tóner {} agotado – cambie el "
           "cartucho", "third_party": "hay un cartucho de otro proveedor; la impresora no puede leer su nivel",
           "waste": "botella de tóner residual (casi) llena – cámbiela", "cover": "hay una tapa abierta {} – ciérrela",
           "staples": "reponga grapas", "tray": "bandeja", "bypass": "bandeja manual", "spare": "tenga un cartucho de repuesto a mano",
           "not_detected": "{} no detectada – empújela hasta el fondo"},
}


class RicohProblem(RicohEntity, BinarySensorEntity):
    """On when the device needs a person: Call Service, toner near end, or a critical alert."""
    _attr_device_class = BinarySensorDeviceClass.PROBLEM

    def __init__(self, c):
        super().__init__(c, "problem")
        self._attr_name = "Needs attention"

    def _messages(self) -> list[str]:
        """Every message the printer itself shows (status page and SNMP alert table), without the routine ones."""
        web, snmp = self.coordinator.data.get("web") or {}, self.coordinator.data.get("snmp") or {}
        raw = [re.sub(r"\s*\{\d+\}$", "", a.get("text", "")) for a in snmp.get("alerts", [])]
        for name, f in (web.get("functions") or {}).items():
            raw += f.get("messages") or []
            if name.lower().startswith("messages") and f.get("state"):
                raw.append(f["state"])
        out: list[str] = []
        for m in raw:
            m = m.strip()
            if m and not _ROUTINE.search(m) and m.lower() not in (x.lower() for x in out):
                out.append(m)
        return out

    def _reasons(self, lang: str | None = None):
        """What needs a person, in `lang` (default: Home Assistant's language). One line per distinct problem: the
        printer often reports the same thing on two pages, so lines with the same explanation are merged."""
        lang = (lang or (self.hass.config.language if self.hass else "en"))[:2]
        t = _TEXT.get(lang, _TEXT["en"])
        web, snmp = self.coordinator.data.get("web") or {}, self.coordinator.data.get("snmp") or {}
        r: list[str] = []
        if (web.get("system") or "").lower().startswith("call service"):
            r.append(t["service"])
        msgs = self._messages()
        for k, v in (snmp.get("toner") or {}).items():
            colour = k.replace(" Toner", "").strip()
            if v.get("state") == "near end" and not any(colour.lower() in m.lower() and "toner" in m.lower() for m in msgs):
                r.append(t["toner"].format(colour=t["colours"].get(colour.lower(), colour)))
        seen = {x.split(" (")[0] for x in r}
        for m in msgs:
            line = _explain(m, t)
            key = line.split(" (")[0]
            if key not in seen:
                seen.add(key)
                r.append(line)
        return r

    @property
    def is_on(self):
        return bool(self._reasons())

    def _handle_coordinator_update(self) -> None:
        """Mirror the state as a Repairs issue, so faults show under Settings without opening the device."""
        from homeassistant.helpers import issue_registry as ir
        from .const import DOMAIN
        entry = self.coordinator.config_entry
        issue = f"needs_attention_{entry.entry_id}"
        reasons = self._reasons()
        if reasons:
            ir.async_create_issue(self.hass, DOMAIN, issue, is_fixable=False, is_persistent=False,
                                  severity=ir.IssueSeverity.WARNING, translation_key="needs_attention",
                                  translation_placeholders={"printer": entry.title, "reasons": ", ".join(reasons)})
        else:
            ir.async_delete_issue(self.hass, DOMAIN, issue)
        super()._handle_coordinator_update()

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        self._handle_coordinator_update()

    async def async_will_remove_from_hass(self) -> None:
        from homeassistant.helpers import issue_registry as ir
        from .const import DOMAIN
        ir.async_delete_issue(self.hass, DOMAIN, f"needs_attention_{self.coordinator.config_entry.entry_id}")
        await super().async_will_remove_from_hass()

    @property
    def extra_state_attributes(self):
        # 'reasons' follows Home Assistant's language; the per-language lists let a dashboard pick its own
        return {"reasons": self._reasons(), "reasons_nl": self._reasons("nl"), "reasons_en": self._reasons("en"),
                "reasons_es": self._reasons("es"), "messages": self._messages()}


class RicohOnline(RicohEntity, BinarySensorEntity):
    """Whether the device answers (SNMP or its web page). Stays available itself, so history shows the outages."""
    _attr_device_class = BinarySensorDeviceClass.CONNECTIVITY
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_translation_key = "online"

    def __init__(self, c):
        super().__init__(c, "online")

    @property
    def available(self) -> bool:
        return True

    @property
    def is_on(self):
        return bool(self.coordinator.last_update_success)
