from __future__ import annotations

from datetime import timedelta

from homeassistant.components.sensor import SensorDeviceClass, SensorEntity, SensorStateClass
from homeassistant.const import PERCENTAGE, EntityCategory
from homeassistant.util import dt as dt_util

from .entity import RicohEntity
from .settings_entity import RicohSettingEntity, add_when_ready


async def async_setup_entry(hass, entry, async_add_entities):
    c = entry.runtime_data
    ents = [RicohStatus(c), RicohCounter(c, "total", "Total pages"), RicohCounter(c, "printer", "Printer pages"),
            RicohCounter(c, "copier", "Copier pages")]
    toner = (c.data.get("snmp") or {}).get("toner") or (c.data.get("web") or {}).get("toner") or {}
    ents += [RicohToner(c, name) for name in toner]
    snmp = c.data.get("snmp") or {}
    extra = {"color_total": "Colour pages", "bw_total": "Black and white pages", "fax_total": "Fax pages"}
    ents += [RicohCounter(c, k, n) for k, n in extra.items() if (snmp.get("counters") or {}).get(k)]
    ents += [RicohTray(c, name) for name in (snmp.get("trays") or {})]
    for f in ((c.data.get("web") or {}).get("functions") or {}):
        if f not in ("System",) and not f.startswith("Messages"):
            ents.append(RicohFunction(c, f))
    ents += [RicohFirmware(c), RicohBoot(c), RicohOptions(c)]
    ents += [RicohWaste(c, n) for n in (snmp.get("supplies") or {}) if "waste" in n.lower()]
    async_add_entities(ents)
    if c.jobs is not None:
        from homeassistant.core import callback

        @callback
        def _jobs_ready():
            if c.jobs.data is not None and not getattr(c.jobs, "_ents", False):
                c.jobs._ents = True
                async_add_entities([RicohQueue(c), RicohLastJobs(c)])
        c.jobs.async_add_listener(_jobs_ready)
    if c.settings is not None:
        add_when_ready(c.settings, async_add_entities,
                       lambda d: ([RicohClockOffset(c.settings)] if "clock_offset" in d.get("controls", {}) else [])
                       + [RicohFindings(c.settings)])


class RicohTray(RicohEntity, SensorEntity):
    """Paper level of one input tray (Printer-MIB), with the paper type and sheet count as attributes."""
    _attr_native_unit_of_measurement = PERCENTAGE
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_icon = "mdi:tray-full"

    def __init__(self, c, name):
        super().__init__(c, f"tray_{name.lower().replace(' ', '_')}")
        self._tray = name
        self._attr_name = name if name.lower().startswith("paper") else f"Paper {name}"

    def _t(self):
        return ((self.coordinator.data.get("snmp") or {}).get("trays") or {}).get(self._tray) or {}

    @property
    def native_value(self):
        return self._t().get("level")

    @property
    def icon(self):
        st = self._t().get("state")
        return "mdi:tray-remove" if st == "empty" else "mdi:tray" if st == "some" else "mdi:tray-full"

    @property
    def extra_state_attributes(self):
        t = self._t()
        # the status page names size and type as the panel does ("A4 Plain 1", "SRA3")
        web = ((self.coordinator.data.get("web") or {}).get("input_trays") or {}).get(self._tray) or ""
        parts = web.split(" ", 1)
        return {"state": t.get("state"), "size": t.get("size") or (parts[0] or None),
                "paper_type": (parts[1] if len(parts) > 1 else None) or t.get("media") or None,
                "size_mm": t.get("size_mm"), "sheets": t.get("sheets"), "capacity": t.get("capacity")}


class RicohFunction(RicohEntity, SensorEntity):
    """State of one function (Printer, Copier, Scanner, Fax) as the web page shows it, with its messages."""
    _attr_icon = "mdi:list-status"
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(self, c, name):
        super().__init__(c, f"function_{name.lower()}")
        self._f, self._attr_name = name, f"{name} status"

    def _d(self):
        return ((self.coordinator.data.get("web") or {}).get("functions") or {}).get(self._f) or {}

    @property
    def native_value(self):
        return self._d().get("state")

    @property
    def extra_state_attributes(self):
        return {"messages": self._d().get("messages")}


class RicohFirmware(RicohEntity, SensorEntity):
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_icon = "mdi:chip"

    def __init__(self, c):
        super().__init__(c, "firmware")
        self._attr_name = "Firmware"

    @property
    def native_value(self):
        v = (self.coordinator.data.get("info") or {}).get("versions") or {}
        return v.get("System")

    @property
    def extra_state_attributes(self):
        i = self.coordinator.data.get("info") or {}
        return {**(i.get("versions") or {}), "memory": i.get("memory")}


class RicohBoot(RicohEntity, SensorEntity):
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_device_class = SensorDeviceClass.TIMESTAMP
    _attr_icon = "mdi:restart"

    def __init__(self, c):
        super().__init__(c, "last_boot")
        self._attr_name = "Last start"

    @property
    def native_value(self):
        up = (self.coordinator.data.get("snmp") or {}).get("uptime_s")
        if not isinstance(up, int):
            return None
        return (dt_util.utcnow() - timedelta(seconds=up)).replace(second=0, microsecond=0)


class RicohStatus(RicohEntity, SensorEntity):
    _attr_translation_key = "status"

    def __init__(self, c):
        super().__init__(c, "status")
        self._attr_name = "Status"

    @property
    def icon(self):
        return self.device_icon

    @property
    def native_value(self):
        web, snmp = self.coordinator.data.get("web") or {}, self.coordinator.data.get("snmp") or {}
        return web.get("system") or snmp.get("printer_status")

    @property
    def extra_state_attributes(self):
        web, snmp = self.coordinator.data.get("web") or {}, self.coordinator.data.get("snmp") or {}
        return {"alerts": [a["text"] for a in snmp.get("alerts", [])], "functions": web.get("functions"),
                "trays": web.get("input_trays"), "device_status": snmp.get("device_status")}


class RicohCounter(RicohEntity, SensorEntity):
    _attr_state_class = SensorStateClass.TOTAL_INCREASING
    _attr_native_unit_of_measurement = "pages"
    _attr_icon = "mdi:counter"
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(self, c, key, name):
        super().__init__(c, f"counter_{key}")
        self._key, self._attr_name = key, name

    @property
    def native_value(self):
        return ((self.coordinator.data.get("snmp") or {}).get("counters") or {}).get(self._key)


class RicohToner(RicohEntity, SensorEntity):
    _attr_native_unit_of_measurement = PERCENTAGE
    _attr_state_class = SensorStateClass.MEASUREMENT

    def __init__(self, c, name):
        super().__init__(c, f"toner_{name.lower().replace(' ', '_')}")
        self._toner = name
        self._attr_name = name if "toner" in name.lower() else f"{name} toner"
        colour = name.split()[0].lower()
        self._attr_icon = {"black": "mdi:water", "cyan": "mdi:water", "magenta": "mdi:water", "yellow": "mdi:water"}.get(colour, "mdi:water-outline")

    def _t(self):
        d = self.coordinator.data
        return ((d.get("snmp") or {}).get("toner") or {}).get(self._toner) or ((d.get("web") or {}).get("toner") or {}).get(self._toner) or {}

    @property
    def native_value(self):
        # Ricoh's own MIB first (exact %); when it only says "near end" (-100), the standard Printer-MIB supply level
        # and then the status page bar still give a percentage. Unknown stays unknown (e.g. a third-party cartridge).
        d = self.coordinator.data
        for src in (self._t(), ((d.get("snmp") or {}).get("supplies") or {}).get(self._toner) or {},
                    ((d.get("web") or {}).get("toner") or {}).get(self._toner) or {}):
            if isinstance(src.get("level"), (int, float)):
                return src["level"]
        return None

    @property
    def extra_state_attributes(self):
        return {"state": self._t().get("state")}


class RicohClockOffset(RicohSettingEntity, SensorEntity):
    """How many minutes the device clock is ahead (+) or behind (-); set a time server when this grows."""
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_native_unit_of_measurement = "min"
    _attr_icon = "mdi:clock-alert-outline"

    def __init__(self, settings):
        super().__init__(settings, "clock_offset")

    @property
    def native_value(self):
        return self._value


class RicohFindings(RicohSettingEntity, SensorEntity):
    """Number of privacy and security findings (warnings and advice); the findings themselves as attributes."""
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_icon = "mdi:shield-alert-outline"

    _attr_device_class = "enum"
    _attr_options = ["ok", "advice", "warning"]

    def __init__(self, settings):
        super().__init__(settings, "privacy_findings")

    @property
    def available(self) -> bool:
        return self.coordinator.last_update_success and self.coordinator.data is not None

    def _f(self):
        return [x for x in (self.coordinator.data or {}).get("findings", []) if x.get("level") in ("warning", "advice")]

    @property
    def native_value(self):
        # the most serious level as text (a count would be drawn as a graph); the list is in the attributes
        levels = {x.get("level") for x in self._f()}
        return "warning" if "warning" in levels else "advice" if "advice" in levels else "ok"

    @property
    def extra_state_attributes(self):
        d = self.coordinator.data or {}
        return {"findings": [f"{x['level']}: {x['what']}" for x in self._f()],
                "suggestions": [x["suggest"] for x in self._f() if x.get("suggest")],
                "checked": d.get("checked").isoformat() if d.get("checked") else None}


class RicohWaste(RicohEntity, SensorEntity):
    """Space left in the waste toner bottle (Printer-MIB reports the free space of a receptacle)."""
    _attr_native_unit_of_measurement = PERCENTAGE
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_icon = "mdi:delete-variant"
    _attr_translation_key = "waste_toner"

    def __init__(self, c, name):
        super().__init__(c, "waste_toner")
        self._n = name

    def _s(self):
        return ((self.coordinator.data.get("snmp") or {}).get("supplies") or {}).get(self._n) or {}

    @property
    def native_value(self):
        return self._s().get("level")

    @property
    def extra_state_attributes(self):
        return {"state": self._s().get("state")}


class RicohOptions(RicohEntity, SensorEntity):
    """Installed options as the device reports them; the number as state, the list as attributes."""
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_icon = "mdi:puzzle-outline"
    _attr_translation_key = "installed_options"

    def __init__(self, c):
        super().__init__(c, "installed_options")

    def _o(self):
        from .aioricoh.options import installed_options
        d = self.coordinator.data
        return installed_options(d.get("info") or {}, d.get("snmp") or {}, d.get("web") or {})

    @property
    def native_value(self):
        # a short text, not a number: a count of options would be drawn as a graph
        o = self._o()
        parts = []
        if "Paper trays" in o:
            parts.append(f"{o['Paper trays']} trays")
        if "Finisher" in o:
            parts.append("finisher")
        if "Hard disk (document server)" in o:
            parts.append(f"{o['Hard disk (document server)']} disk")
        if any(k.startswith(("Adobe PostScript", "PS 3")) for k in o):
            parts.append("PostScript")
        if "Fax" in o:
            parts.append("fax")
        return ", ".join(parts)[:250] or "none reported"

    @property
    def extra_state_attributes(self):
        from urllib.parse import quote_plus
        m = self.coordinator.model
        model = m.model if m and m.model else ""
        # Ricoh's own support site (drivers, manuals, firmware); the model name is the search term there
        return {**self._o(), "drivers_and_manuals": "https://support.ricoh.com/",
                "driver_search": f"https://www.ricoh.com/search?q={quote_plus(model + ' driver')}" if model else None}


class _JobEntity(RicohEntity, SensorEntity):
    def __init__(self, c, key):
        super().__init__(c, key)
        self._attr_translation_key = key

    @property
    def _d(self):
        return self.coordinator.jobs.data or {}

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        self.async_on_remove(self.coordinator.jobs.async_add_listener(self.async_write_ha_state))


class RicohQueue(_JobEntity):
    """Jobs waiting or printing now, with user and file name."""
    _attr_icon = "mdi:tray-full"
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_native_unit_of_measurement = "jobs"

    def __init__(self, c):
        super().__init__(c, "print_queue")

    @property
    def native_value(self):
        d = self._d
        return d.get("waiting") if d.get("waiting") is not None else len(d.get("current") or [])

    @property
    def extra_state_attributes(self):
        return {"jobs": (self._d.get("current") or [])[:20]}


class RicohLastJobs(_JobEntity):
    """The most recent job (file name, user) as state; the job history as attributes."""
    _attr_icon = "mdi:history"

    def __init__(self, c):
        super().__init__(c, "last_jobs")

    @property
    def native_value(self):
        h = self._d.get("history") or []
        if not h:
            return None
        j = h[0]
        return f"{j.get('File Name') or '?'} – {j.get('User Name') or '?'}"[:250]

    @property
    def extra_state_attributes(self):
        return {"history": (self._d.get("history") or [])[:20]}
