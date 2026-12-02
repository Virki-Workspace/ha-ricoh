"""Text settings: the time server (NTP)."""
from __future__ import annotations

from homeassistant.components.text import TextEntity

from .aioricoh.controls import CONTROLS
from .settings_entity import RicohSettingEntity, add_when_ready, apply_control


async def async_setup_entry(hass, entry, async_add_entities):
    s = entry.runtime_data.settings
    if s is None:
        return
    add_when_ready(s, async_add_entities, lambda d: [RicohText(s, c) for c in CONTROLS
                                                    if c.kind == "text" and c.key in d.get("controls", {})])


class RicohText(RicohSettingEntity, TextEntity):
    _attr_native_max = 127
    _attr_pattern = r"^[A-Za-z0-9.:\-]*$"          # a host name or address, nothing else

    def __init__(self, settings, spec):
        super().__init__(settings, spec.key)
        self._spec = spec
        self._attr_icon = spec.icon

    @property
    def native_value(self):
        return self._value

    async def async_set_value(self, value: str) -> None:
        await apply_control(self, self._spec, value)
