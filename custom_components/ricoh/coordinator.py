"""Polls one device: SNMP for exact toner, counters and alerts; the guest web page for status and trays.

Sleep-aware (0.7.4): a web request wakes a sleeping Ricoh (it warms up and goes back to sleep a minute later, which
is audible). SNMP is answered by the network card without waking it. So while SNMP reports the energy saver, the web
page and the job list are not read; the last web data is kept, and refreshed at most every WEB_REFRESH_WHILE_ASLEEP."""
from __future__ import annotations

import logging

import aiohttp
from datetime import timedelta

from .aioricoh import RicohError, RicohWim
from .aioricoh.models import identify
from .aioricoh.snmp import RicohSnmp, SnmpAuth
from homeassistant.const import CONF_HOST, CONF_PASSWORD, CONF_USERNAME
from homeassistant.helpers.aiohttp_client import async_create_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import CONF_SNMP_AUTH, CONF_SNMP_COMMUNITY, CONF_SNMP_PRIV, CONF_SNMP_USER, DEFAULT_SCAN_INTERVAL, DOMAIN

_LOGGER = logging.getLogger(__name__)
WEB_REFRESH_WHILE_ASLEEP = timedelta(hours=3)


def asleep(snmp: dict | None) -> bool:
    """True when the device reports its energy saver (sleep) mode over SNMP."""
    return any("energy saver" in (a.get("text") or "").lower() or "sleep" in (a.get("text") or "").lower()
               for a in (snmp or {}).get("alerts", []))


class RicohCoordinator(DataUpdateCoordinator[dict]):
    def __init__(self, hass, entry) -> None:
        super().__init__(hass, _LOGGER, name=f"{DOMAIN} {entry.data[CONF_HOST]}",
                         update_interval=timedelta(seconds=DEFAULT_SCAN_INTERVAL), config_entry=entry)
        d = entry.data
        self.host = d[CONF_HOST]
        self._session = async_create_clientsession(hass, verify_ssl=False, cookie_jar=aiohttp.CookieJar(unsafe=True))  # WIM sets cookies on an IP address
        self.wim = RicohWim(self.host, self._session, username=d.get(CONF_USERNAME), password=d.get(CONF_PASSWORD))
        auth = (SnmpAuth(community=None, user=d[CONF_SNMP_USER], auth_key=d.get(CONF_SNMP_AUTH), priv_key=d.get(CONF_SNMP_PRIV))
                if d.get(CONF_SNMP_USER) else SnmpAuth(community=d.get(CONF_SNMP_COMMUNITY) or "public"))
        self._auth = auth
        self.snmp: RicohSnmp | None = None        # created in an executor: pysnmp reads MIB files at start
        self.model = None
        self.info: dict = {}               # model, serial, firmware versions; read every 12th update (once an hour)
        self._polls = 0
        self.settings = None               # RicohSettingsCoordinator when an administrator account is set
        self.jobs = None                   # RicohJobsCoordinator likewise

    async def _async_update_data(self) -> dict:
        data: dict = {"snmp": {}, "web": {}}
        try:
            if self.snmp is None:
                self.snmp = await self.hass.async_add_executor_job(RicohSnmp, self.host, self._auth)
            data["snmp"] = await self.snmp.status()
        except Exception as err:            # noqa: BLE001 - SNMP may be off; the web page still gives a lot
            _LOGGER.debug("%s: SNMP failed: %s", self.host, err)
        from homeassistant.util import dt as dt_util
        now = dt_util.utcnow()
        prev = self.data or {}
        data["asleep"] = asleep(data["snmp"])
        if data["asleep"] and prev.get("web") and now - prev.get("web_read", now) < WEB_REFRESH_WHILE_ASLEEP:
            data["web"], data["web_read"] = prev["web"], prev["web_read"]       # do not wake it for the web page
        else:
            try:
                data["web"] = await self.wim.status()
                data["web_read"] = now
            except (RicohError, OSError, TimeoutError) as err:
                _LOGGER.debug("%s: web status failed: %s", self.host, err)
        if data["web"] and data.get("web_read") == now and (not self.info or self._polls % 12 == 0):
            try:
                self.info = await self.wim.device_info()
            except (RicohError, OSError, TimeoutError) as err:
                _LOGGER.debug("%s: device info failed: %s", self.host, err)
        self._polls += 1
        data["info"] = self.info
        if not data["snmp"] and not data["web"]:
            raise UpdateFailed(f"{self.host} answers neither SNMP nor its web page")
        self.model = identify(data["snmp"].get("description") or (data["web"].get("summary") or {}).get("Device Name"))
        return data

    async def async_shutdown(self) -> None:
        await super().async_shutdown()
        await self.wim.logout()
        if self.snmp is not None:
            self.snmp.close()


class RicohSettingsCoordinator(DataUpdateCoordinator[dict]):
    """The controls (switches, numbers, text) and the privacy review: read every 6 hours and on demand.

    Uses its own short administrator session each time (always logged out), so the panel and the browser are not
    blocked between reads. Only created when an administrator account is configured."""

    def __init__(self, hass, entry, main: RicohCoordinator) -> None:
        super().__init__(hass, _LOGGER, name=f"{DOMAIN} settings {entry.data[CONF_HOST]}",
                         update_interval=timedelta(hours=6), config_entry=entry)
        self.main = main

    def wim(self) -> RicohWim:
        m = self.main
        return RicohWim(m.host, m._session, username=m.wim.username, password=m.wim._password, timeout=60.0)

    async def _async_update_data(self) -> dict:
        from homeassistant.util import dt as dt_util
        from .aioricoh.controls import read_controls
        from .aioricoh.review import review_device
        now = dt_util.now()
        w = self.wim()
        try:
            values = await read_controls(w, now)
            if self.data is None or "panel_screen" not in (self.data or {}).get("controls", {}):
                try:                                     # "Screen Monitoring" exists on the MP generation only
                    await w.raw("websys/panelOperateGet.cgi", admin=True)
                    values["panel_screen"] = True
                except RicohError:
                    pass
            elif self.data["controls"].get("panel_screen"):
                values["panel_screen"] = True
        except (RicohError, OSError, TimeoutError) as err:
            raise UpdateFailed(f"{self.main.host}: settings could not be read: {err}") from err
        finally:
            await w.logout()
        g = self.wim()
        g.username = None                        # the review reads guest pages only
        try:
            findings = await review_device(g, now)
        except Exception as err:                 # noqa: BLE001 - the controls are still useful
            _LOGGER.debug("%s: privacy review failed: %s", self.main.host, err)
            findings = (self.data or {}).get("findings", [])
        return {"controls": values, "findings": findings, "checked": now}


class RicohJobsCoordinator(DataUpdateCoordinator[dict]):
    """The job queue and history (with user and file names: administrator), every 2 minutes while the device is awake."""

    def __init__(self, hass, entry, main: RicohCoordinator) -> None:
        super().__init__(hass, _LOGGER, name=f"{DOMAIN} jobs {entry.data[CONF_HOST]}",
                         update_interval=timedelta(minutes=2), config_entry=entry)
        self.main = main

    async def _async_update_data(self) -> dict:
        from .aioricoh.jobs import job_list
        m = self.main
        if (m.data or {}).get("asleep") and self.data is not None:
            return self.data                     # nothing prints while it sleeps; do not wake it
        w = RicohWim(m.host, m._session, username=m.wim.username, password=m.wim._password, timeout=60.0)
        try:
            return await job_list(w, admin=True)
        except (RicohError, OSError, TimeoutError) as err:
            raise UpdateFailed(f"{m.host}: job list could not be read: {err}") from err
        finally:
            await w.logout()
