"""Base for the control and diagnostic entities that come from the settings coordinator."""
from __future__ import annotations

from homeassistant.const import EntityCategory
from homeassistant.core import callback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .coordinator import RicohSettingsCoordinator
from .entity import device_info


class RicohSettingEntity(CoordinatorEntity[RicohSettingsCoordinator]):
    _attr_has_entity_name = True
    _attr_entity_category = EntityCategory.CONFIG

    def __init__(self, settings: RicohSettingsCoordinator, key: str) -> None:
        super().__init__(settings)
        entry = settings.config_entry
        self._key = key
        self._attr_unique_id = f"{entry.unique_id or entry.entry_id}_{key}"
        self._attr_translation_key = key
        self._attr_device_info = device_info(settings.main)

    @property
    def _value(self):
        return ((self.coordinator.data or {}).get("controls") or {}).get(self._key)

    @property
    def available(self) -> bool:
        return super().available and self._key in ((self.coordinator.data or {}).get("controls") or {})


def add_when_ready(settings: RicohSettingsCoordinator, async_add_entities, build) -> None:
    """Add entities once the first settings read is in (it runs in the background at start)."""
    if settings.data:
        async_add_entities(build(settings.data))
        return
    remove = None

    @callback
    def _first():
        if settings.data:
            remove()
            async_add_entities(build(settings.data))
    remove = settings.async_add_listener(_first)


async def apply_control(entity: RicohSettingEntity, spec, value) -> None:
    """Change one control on the device (guards from the options apply), log it, show the new value."""
    from homeassistant.exceptions import HomeAssistantError
    from .aioricoh import PAGES, RicohError
    from .aioricoh.controls import set_control
    from .const import DOMAIN, EVENT_CHANGED
    from .services import _guard
    settings = entity.coordinator
    entry = settings.config_entry
    path = PAGES.get(spec.page, spec.page)
    w = settings.wim()
    try:
        await set_control(w, spec, value, check=lambda f: _guard(entry, path, f))
    except RicohError as err:
        raise HomeAssistantError(str(err)) from err
    finally:
        await w.logout()
    dev = next(iter(entity.device_info["identifiers"]))[1] if entity.device_info else None
    entity.hass.bus.async_fire(EVENT_CHANGED, {"entry_id": entry.entry_id, "device": dev, "page": path,
                                               "fields": [spec.field], "entity_id": entity.entity_id},
                               context=entity._context)
    data = dict(settings.data or {})
    data["controls"] = {**data.get("controls", {}), spec.key: value}
    settings.async_set_updated_data(data)
