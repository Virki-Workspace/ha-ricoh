"""One event per new alert the device reports (paper jam, toner, Call Service ...), so the logbook and history show
how often each one happens."""
from __future__ import annotations

from homeassistant.components.event import EventEntity

from .entity import RicohEntity

TYPES = ["critical", "warning", "other"]


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([RicohAlertEvent(entry.runtime_data)])


class RicohAlertEvent(RicohEntity, EventEntity):
    _attr_event_types = TYPES
    _attr_translation_key = "alert"
    _attr_icon = "mdi:alert-circle-outline"

    def __init__(self, c):
        super().__init__(c, "alert")
        self._seen: set[str] | None = None

    def _current(self) -> dict[str, str]:
        d = self.coordinator.data or {}
        out = {a["text"]: a.get("severity", "other") for a in (d.get("snmp") or {}).get("alerts", []) if a.get("text")}
        sysmsg = (d.get("web") or {}).get("system")
        if sysmsg and sysmsg.lower() not in ("status ok", "ok", "ready", "energy saver mode"):
            out.setdefault(sysmsg, "warning")
        return out

    def _handle_coordinator_update(self) -> None:
        cur = self._current()
        if self._seen is not None:                # not at start-up: only alerts that are new since the last poll
            for text, sev in cur.items():
                if text not in self._seen:
                    self._trigger_event(sev if sev in TYPES else "other", {"message": text})
        self._seen = set(cur)
        super()._handle_coordinator_update()

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        self._seen = set(self._current())
