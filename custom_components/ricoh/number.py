"""Numbers for safe timer settings (sleep timer, web page logout time)."""
from __future__ import annotations

from homeassistant.components.number import NumberEntity, NumberMode

from .aioricoh.controls import CONTROLS
from .settings_entity import RicohSettingEntity, add_when_ready, apply_control


async def async_setup_entry(hass, entry, async_add_entities):
    s = entry.runtime_data.settings
    if s is None:
        return
    add_when_ready(s, async_add_entities, lambda d: [RicohNumber(s, c) for c in CONTROLS
                                                    if c.kind == "number" and c.key in d.get("controls", {})])


class RicohNumber(RicohSettingEntity, NumberEntity):
    _attr_mode = NumberMode.BOX
    _attr_native_step = 1

    def __init__(self, settings, spec):
        super().__init__(settings, spec.key)
        self._spec = spec
        self._attr_icon = spec.icon
        self._attr_native_min_value = spec.minimum
        self._attr_native_max_value = spec.maximum
        self._attr_native_unit_of_measurement = spec.unit

    @property
    def native_value(self):
        return self._value

    async def async_set_native_value(self, value: float) -> None:
        await apply_control(self, self._spec, int(value))
