"""Buttons: print a test page, check settings and privacy now, map all pages (explorer)."""
from __future__ import annotations

from homeassistant.components.button import ButtonEntity
from homeassistant.components.persistent_notification import async_create as notify
from homeassistant.const import EntityCategory
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers import device_registry as dr
from homeassistant.util import dt as dt_util

from .aioricoh.controls import print_test_page
from .const import DOMAIN
from .entity import RicohEntity


async def async_setup_entry(hass, entry, async_add_entities):
    c = entry.runtime_data
    ents = [RicohTestPage(c), RicohReport(c)]
    if c.settings is not None:
        ents += [RicohCheckNow(c), RicohExplore(c), RicohAddressBook(c), RicohRestart(c), RicohCancelJob(c, False),
                 RicohCancelJob(c, True)]
    async_add_entities(ents)


class RicohTestPage(RicohEntity, ButtonEntity):
    """Prints one plain-text page (raw port 9100): proves the printer prints and is reachable (block Controls)."""
    _attr_icon = "mdi:printer-check"
    _attr_translation_key = "test_page"

    def __init__(self, c):
        super().__init__(c, "test_page")

    async def async_press(self) -> None:
        text = (f"Test page\n\n{self.coordinator.config_entry.title}\n{dt_util.now():%d-%m-%Y %H:%M}\n\n"
                "Sent by Home Assistant (integration Ricoh).\n")
        try:
            await print_test_page(self.coordinator.host, text)
        except (OSError, TimeoutError) as err:
            raise HomeAssistantError(f"{self.coordinator.host}: the printer did not accept the test page: {err}") from err


class RicohCheckNow(RicohEntity, ButtonEntity):
    """Reads the settings and runs the privacy review now; the findings appear as a notification."""
    _attr_icon = "mdi:shield-search"
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_translation_key = "check_now"

    def __init__(self, c):
        super().__init__(c, "check_now")

    async def async_press(self) -> None:
        s = self.coordinator.settings
        await s.async_refresh()
        f = (s.data or {}).get("findings", [])
        lines = [f"- **{x['level']}** – {x['what']}: {x['why']}" for x in f] or ["- nothing to report"]
        notify(self.hass, "\n".join(lines), title=f"Ricoh – {self.coordinator.config_entry.title}",
               notification_id=f"{DOMAIN}_review_{self.coordinator.config_entry.entry_id}")


class RicohExplore(RicohEntity, ButtonEntity):
    """Starts the explorer (all pages, read-only, in the background); result in /config/ricoh_explore."""
    _attr_icon = "mdi:map-search"
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_translation_key = "explore"
    _attr_entity_registry_enabled_default = False      # for developers

    def __init__(self, c):
        super().__init__(c, "explore")

    async def async_press(self) -> None:
        entry = self.coordinator.config_entry
        dev = dr.async_get(self.hass).async_get_device(identifiers={(DOMAIN, entry.unique_id or entry.entry_id)})
        await self.hass.services.async_call(DOMAIN, "explore", {"device_id": dev.id, "action": "start"},
                                            blocking=True, context=self._context, return_response=True)


def _report_text(c) -> str:
    from .aioricoh.options import installed_options
    from .aioricoh.report import status_report
    d = c.data
    opts = installed_options(d.get("info") or {}, d.get("snmp") or {}, d.get("web") or {})
    sd = (c.settings.data or {}) if c.settings is not None else {}
    return status_report(c.config_entry.title, c.host, d, opts, sd.get("controls"), sd.get("findings"), dt_util.now())


class RicohReport(RicohEntity, ButtonEntity):
    """Prints a status report: device, firmware, installed options, supplies, paper, counters, settings, findings.
    (The device's own configuration page and counter list can only be printed from its panel.)"""
    _attr_icon = "mdi:file-chart-outline"
    _attr_translation_key = "print_report"

    def __init__(self, c):
        super().__init__(c, "print_report")

    async def async_press(self) -> None:
        try:
            await print_test_page(self.coordinator.host, _report_text(self.coordinator))
        except (OSError, TimeoutError) as err:
            raise HomeAssistantError(f"{self.coordinator.host}: the printer did not accept the report: {err}") from err


class RicohAddressBook(RicohEntity, ButtonEntity):
    """Shows the address book (names, e-mail, user code) as a notification, only when pressed."""
    _attr_icon = "mdi:card-account-mail-outline"
    _attr_entity_category = EntityCategory.CONFIG
    _attr_translation_key = "show_address_book"

    def __init__(self, c):
        super().__init__(c, "show_address_book")

    async def async_press(self) -> None:
        from .aioricoh.soap import RicohSoap, RicohSoapError
        c = self.coordinator
        soap = RicohSoap(c.wim.base or await c.wim.detect(), c._session, c.wim.username, c.wim._password)
        try:
            entries = await soap.address_book()
        except RicohSoapError as err:
            raise HomeAssistantError(str(err)) from err
        rows = [f"| {e.get('id', '')} | {e.get('name', '')} | {e.get('mail:address', '') or ''} | "
                f"{e.get('auth:name', '') or ''} |" for e in entries]
        text = ("| no. | name | e-mail | user code |\n|---|---|---|---|\n" + "\n".join(rows)) if rows else "empty"
        notify(self.hass, text + "\n\nAdd or remove people with the scripts *Ricoh – add person* and "
               "*Ricoh – remove person*. Dismiss this message when done (it contains personal data).",
               title=f"Address book – {c.config_entry.title} ({len(entries)})",
               notification_id=f"{DOMAIN}_addressbook_{c.config_entry.entry_id}")


class RicohRestart(RicohEntity, ButtonEntity):
    """Restarts the device (\"Reset the Machine\"). It is unreachable for a few minutes; jobs in progress stop."""
    _attr_icon = "mdi:restart-alert"
    _attr_entity_category = EntityCategory.CONFIG
    _attr_translation_key = "restart"
    _attr_device_class = "restart"

    def __init__(self, c):
        super().__init__(c, "restart")

    async def async_press(self) -> None:
        from .aioricoh import RicohError
        from .aioricoh.controls import restart_device
        from .const import EVENT_CHANGED
        w = self.coordinator.settings.wim()
        try:
            await restart_device(w)
        except RicohError as err:
            raise HomeAssistantError(str(err)) from err
        self.hass.bus.async_fire(EVENT_CHANGED, {"entry_id": self.coordinator.config_entry.entry_id,
                                                 "page": "restart", "fields": [], "entity_id": self.entity_id},
                                 context=self._context)


class RicohCancelJob(RicohEntity, ButtonEntity):
    """Cancels the current print job, or all print jobs (\"Reset Printer Job\")."""
    _attr_icon = "mdi:printer-off"

    def __init__(self, c, all_jobs: bool):
        key = "cancel_all_jobs" if all_jobs else "cancel_job"
        super().__init__(c, key)
        self._attr_translation_key = key
        self._all = all_jobs

    async def async_press(self) -> None:
        from .aioricoh import RicohError
        from .aioricoh.controls import cancel_print_job
        w = self.coordinator.settings.wim()
        try:
            await cancel_print_job(w, self._all)
        except RicohError as err:
            raise HomeAssistantError(str(err)) from err
        finally:
            await w.logout()
        if self.coordinator.jobs is not None:
            await self.coordinator.jobs.async_request_refresh()
