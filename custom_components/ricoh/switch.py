"""Switches for a few safe device settings (Bonjour, SSDP, SMB, hiding personal data on the web page)."""
from __future__ import annotations

from homeassistant.components.switch import SwitchEntity

from .aioricoh.controls import CONTROLS
from .settings_entity import RicohSettingEntity, add_when_ready, apply_control


async def async_setup_entry(hass, entry, async_add_entities):
    s = entry.runtime_data.settings
    if s is None:
        return
    add_when_ready(s, async_add_entities, lambda d: [RicohSwitch(s, c) for c in CONTROLS
                                                    if c.kind == "switch" and c.key in d.get("controls", {})])


class RicohSwitch(RicohSettingEntity, SwitchEntity):
    def __init__(self, settings, spec):
        super().__init__(settings, spec.key)
        self._spec = spec
        self._attr_icon = spec.icon

    @property
    def is_on(self):
        return self._value

    async def async_turn_on(self, **kwargs):
        await apply_control(self, self._spec, True)

    async def async_turn_off(self, **kwargs):
        await apply_control(self, self._spec, False)
