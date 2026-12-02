"""Ricoh printers and MFPs (also sold as Savin, Lanier, Gestetner, Nashuatec, Rex-Rotary, Infotec), read and managed
locally through Web Image Monitor and SNMP, with the library aioricoh (bundled in this folder)."""
from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers import config_validation as cv

from .const import DOMAIN
from .coordinator import RicohCoordinator, RicohJobsCoordinator, RicohSettingsCoordinator
from .services import async_setup_services

PLATFORMS = [Platform.SENSOR, Platform.BINARY_SENSOR, Platform.SWITCH, Platform.NUMBER, Platform.TEXT, Platform.BUTTON, Platform.IMAGE, Platform.EVENT]
CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)


async def async_setup(hass: HomeAssistant, config) -> bool:
    await async_setup_services(hass)
    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    coordinator = RicohCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    # controls and the privacy review need the administrator account; read them in the background (older models
    # need up to a minute for the few pages involved)
    coordinator.settings = RicohSettingsCoordinator(hass, entry, coordinator) if coordinator.wim.username else None
    if coordinator.settings is not None:
        entry.async_create_background_task(hass, coordinator.settings.async_refresh(), f"ricoh settings {entry.title}")
        coordinator.jobs = RicohJobsCoordinator(hass, entry, coordinator)
        entry.async_create_background_task(hass, coordinator.jobs.async_refresh(), f"ricoh jobs {entry.title}")
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_on_unload(entry.add_update_listener(_reload))
    return True


async def _reload(hass: HomeAssistant, entry: ConfigEntry) -> None:
    await hass.config_entries.async_reload(entry.entry_id)


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if ok:
        if entry.runtime_data.settings is not None:
            await entry.runtime_data.settings.async_shutdown()
        if entry.runtime_data.jobs is not None:
            await entry.runtime_data.jobs.async_shutdown()
        await entry.runtime_data.async_shutdown()
    return ok
