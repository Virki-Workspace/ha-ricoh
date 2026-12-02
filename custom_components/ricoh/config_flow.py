"""Set-up per printer: address, optionally the printer's own administrator account (needed to change settings) and SNMP
credentials. The account can be added or changed later with *Reconfigure*. Options: icon, protected labels, forbidden words."""
from __future__ import annotations

import aiohttp
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.const import CONF_HOST, CONF_PASSWORD, CONF_USERNAME
from homeassistant.core import callback
from homeassistant.helpers.aiohttp_client import async_create_clientsession

from .aioricoh import RicohAuthError, RicohError, RicohWim
from .aioricoh.snmp import RicohSnmp, SnmpAuth
from .const import (CONF_FORBIDDEN, CONF_ICON, CONF_PROTECTED, CONF_SNMP_AUTH, CONF_SNMP_COMMUNITY, CONF_SNMP_PRIV,
                    CONF_SNMP_USER, DEFAULT_PROTECTED, DOMAIN, ICON_CHOICES)

CRED_FIELDS = {
    vol.Optional(CONF_USERNAME): str,
    vol.Optional(CONF_PASSWORD): str,
    vol.Optional(CONF_SNMP_COMMUNITY, default="public"): str,
    vol.Optional(CONF_SNMP_USER): str,
    vol.Optional(CONF_SNMP_AUTH): str,
    vol.Optional(CONF_SNMP_PRIV): str,
}


async def _probe(hass, host: str, data: dict) -> tuple[str | None, str]:
    """(serial, title); raises RicohAuthError for a refused account, ConnectionError when nothing answers."""
    session = async_create_clientsession(hass, verify_ssl=False, cookie_jar=aiohttp.CookieJar(unsafe=True))
    wim = RicohWim(host, session, username=data.get(CONF_USERNAME) or None, password=data.get(CONF_PASSWORD))
    try:
        info = await wim.device_info()
        if wim.username:
            await wim.check_login()
        return info.get("serial"), f"Ricoh {info.get('model') or host}"
    except RicohAuthError:
        raise
    except (RicohError, OSError, TimeoutError):
        snmp = await hass.async_add_executor_job(RicohSnmp, host, SnmpAuth(community=data.get(CONF_SNMP_COMMUNITY) or "public"))
        try:
            st = await snmp.status()
            return st.get("serial"), f"Ricoh {st.get('name') or host}"
        except Exception as err:   # noqa: BLE001
            raise ConnectionError(str(err)) from err
        finally:
            snmp.close()


class RicohConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            host = user_input[CONF_HOST].strip()
            try:
                serial, title = await _probe(self.hass, host, user_input)
            except RicohAuthError:
                errors["base"] = "invalid_auth"
            except ConnectionError:
                errors["base"] = "cannot_connect"
            else:
                await self.async_set_unique_id(serial or host)
                self._abort_if_unique_id_configured(updates={CONF_HOST: host})
                return self.async_create_entry(title=title, data={**user_input, CONF_HOST: host})
        return self.async_show_form(step_id="user", data_schema=vol.Schema({vol.Required(CONF_HOST): str, **CRED_FIELDS}),
                                    errors=errors)

    async def async_step_reconfigure(self, user_input=None):
        """Change the address or the accounts of an existing printer (e.g. add the administrator account later)."""
        entry = self._get_reconfigure_entry()
        errors = {}
        if user_input is not None:
            host = user_input[CONF_HOST].strip()
            try:
                await _probe(self.hass, host, user_input)
            except RicohAuthError:
                errors["base"] = "invalid_auth"
            except ConnectionError:
                errors["base"] = "cannot_connect"
            else:
                return self.async_update_reload_and_abort(entry, data={**entry.data, **user_input, CONF_HOST: host})
        schema = vol.Schema({vol.Required(CONF_HOST, default=entry.data.get(CONF_HOST)): str,
                             vol.Optional(CONF_USERNAME, default=entry.data.get(CONF_USERNAME, "")): str,
                             vol.Optional(CONF_PASSWORD): str,
                             vol.Optional(CONF_SNMP_COMMUNITY, default=entry.data.get(CONF_SNMP_COMMUNITY, "public")): str,
                             vol.Optional(CONF_SNMP_USER, default=entry.data.get(CONF_SNMP_USER, "")): str,
                             vol.Optional(CONF_SNMP_AUTH): str,
                             vol.Optional(CONF_SNMP_PRIV): str})
        return self.async_show_form(step_id="reconfigure", data_schema=schema, errors=errors)

    @staticmethod
    @callback
    def async_get_options_flow(entry):
        return RicohOptionsFlow()


class RicohOptionsFlow(config_entries.OptionsFlow):
    """Icon (auto = chosen from the model), protected labels and forbidden words for the change actions."""

    async def async_step_init(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(data=user_input)
        o = self.config_entry.options
        return self.async_show_form(step_id="init", data_schema=vol.Schema({
            vol.Optional(CONF_ICON, default=o.get(CONF_ICON, "auto")): vol.In(ICON_CHOICES),
            vol.Optional(CONF_PROTECTED, default=o.get(CONF_PROTECTED, DEFAULT_PROTECTED)): str,
            vol.Optional(CONF_FORBIDDEN, default=o.get(CONF_FORBIDDEN, "")): str,
        }))
