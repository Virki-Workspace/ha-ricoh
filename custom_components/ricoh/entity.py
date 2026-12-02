from __future__ import annotations

from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import CONF_ICON, DOMAIN
from .coordinator import RicohCoordinator


def device_info(coordinator: RicohCoordinator) -> DeviceInfo:
    entry = coordinator.config_entry
    m = coordinator.model
    snmp = (coordinator.data or {}).get("snmp", {})
    return DeviceInfo(
        identifiers={(DOMAIN, entry.unique_id or entry.entry_id)},
        manufacturer=(m.brand if m and m.brand else "Ricoh"), model=(m.model if m else None),
        serial_number=snmp.get("serial"), name=entry.title,
        configuration_url=coordinator.wim.base or f"http://{coordinator.host}/",
        sw_version=(snmp.get("description") or "").split(" / ")[0].split(" ")[-1] or None)


class RicohEntity(CoordinatorEntity[RicohCoordinator]):
    _attr_has_entity_name = True

    def __init__(self, coordinator: RicohCoordinator, key: str) -> None:
        super().__init__(coordinator)
        entry = coordinator.config_entry
        self._attr_unique_id = f"{entry.unique_id or entry.entry_id}_{key}"
        self._attr_device_info = device_info(coordinator)

    @property
    def device_icon(self) -> str:
        chosen = self.coordinator.config_entry.options.get(CONF_ICON, "auto")
        if chosen != "auto":
            return chosen
        return self.coordinator.model.icon if self.coordinator.model else "mdi:printer-outline"
