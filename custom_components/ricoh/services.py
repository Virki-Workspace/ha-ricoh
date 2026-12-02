"""Actions (services) of the Ricoh integration: read any settings page, read an edit form, change settings, raw WIM call.

Changing is two-step: without `confirm: true` the action only previews (the form fields that would be sent); with
`confirm: true` it sends them, reads the page back and reports what changed. Only Home Assistant administrators may
change. Two guards come from the entry's options: protected labels (e.g. the host name) keep their current value, and
forbidden words may not appear in values on the email, scan and system pages (e.g. location names in scan mail).
Every change fires the event `ricoh_settings_changed` (shown in the logbook, with the user).
"""
from __future__ import annotations

import json
import os
import re

import voluptuous as vol
from homeassistant.core import HomeAssistant, ServiceCall, SupportsResponse
from homeassistant.exceptions import HomeAssistantError, ServiceValidationError, Unauthorized
from homeassistant.helpers import config_validation as cv, device_registry as dr

from .aioricoh import PAGES, RicohError, RicohWim, parse_page
from .aioricoh.explore import explore
from .aioricoh.review import review, review_device
from .aioricoh.soap import ACCESS_FIELDS, RicohSoap, RicohSoapError
from .const import (CONF_FORBIDDEN, CONF_PROTECTED, DEFAULT_PROTECTED, DOMAIN, EVENT_CHANGED, SERVICE_CALL, SERVICE_FORM,
                    SERVICE_GET, SERVICE_SET)

GUARDED_PAGES = re.compile(r"deliMail|scanSetting|SystemConfig|setSystem|^email$|^scan_send$|^system$", re.I)
MASK = re.compile(r"pass|pwd|secret|token|key|community", re.I)

BASE = {vol.Required("device_id"): cv.string}
SCHEMA_GET = vol.Schema({**BASE, vol.Required("page"): cv.string, vol.Optional("as_admin", default=True): cv.boolean})
SCHEMA_FORM = vol.Schema({**BASE, vol.Required("page"): cv.string})
SCHEMA_SET = vol.Schema({**BASE, vol.Required("page"): cv.string, vol.Required("changes"): dict,
                         vol.Optional("confirm", default=False): cv.boolean})
SCHEMA_CALL = vol.Schema({**BASE, vol.Required("method"): vol.In(["GET", "POST"]), vol.Required("path"): cv.string,
                          vol.Optional("data", default={}): dict, vol.Optional("form_page"): cv.string,
                          vol.Optional("raw", default=False): cv.boolean,
                          vol.Optional("confirm", default=False): cv.boolean})
SCHEMA_EXPLORE = vol.Schema({**BASE, vol.Optional("action", default="result"): vol.In(["start", "result"]),
                             vol.Optional("as_admin", default=True): cv.boolean,
                             vol.Optional("offset", default=0): vol.Coerce(int),
                             vol.Optional("limit", default=8): vol.All(vol.Coerce(int), vol.Range(1, 40))})


def _masked(d):
    if isinstance(d, dict):
        return {k: ("***" if MASK.search(str(k)) and v not in ("", None) else _masked(v)) for k, v in d.items()}
    if isinstance(d, list):
        return [_masked(x) for x in d]
    return d


def _entry(hass: HomeAssistant, device_id: str):
    dev = dr.async_get(hass).async_get(device_id)
    if dev is None:
        raise ServiceValidationError(f"unknown device {device_id}")
    ids = [getattr(dev, "config_entry_id", None)] if getattr(dev, "config_entry_id", None) else list(dev.config_entries)
    for eid in ids:
        e = hass.config_entries.async_get_entry(eid)
        if e and e.domain == DOMAIN and getattr(e, "runtime_data", None):
            return e
    raise ServiceValidationError("this device is not a loaded Ricoh printer")


async def _admin_only(hass: HomeAssistant, call: ServiceCall) -> None:
    uid = call.context.user_id
    if uid is None:
        return                                     # automations and scripts run as the system
    user = await hass.auth.async_get_user(uid)
    if user is None or not user.is_admin:
        raise Unauthorized(context=call.context)


def _guard(entry, page: str, fields: dict) -> None:
    protected = {x.strip().lower() for x in (entry.options.get(CONF_PROTECTED, DEFAULT_PROTECTED) or "").split(",") if x.strip()}
    words = [w.strip() for w in (entry.options.get(CONF_FORBIDDEN) or "").split(",") if w.strip()]
    bad = re.compile("|".join(re.escape(w) for w in words), re.I) if words else None
    for name, v in fields.items():
        label, new, current = (v + (None,))[:3] if isinstance(v, tuple) else ("", v, None)
        if (label.lower() in protected or name.lower() in protected) and str(new) != str(current):
            raise ServiceValidationError(f"'{label or name}' is protected on this printer (options of the integration)")
        if bad and GUARDED_PAGES.search(page) and bad.search(str(new)):
            raise ServiceValidationError(f"'{label or name}' may not contain {bad.pattern!r} on this page (options)")


SCHEMA_AB = vol.Schema({**BASE})
SCHEMA_AB_ADD = vol.Schema({**BASE, vol.Required("name"): cv.string, vol.Optional("email"): cv.string,
                            vol.Optional("display_name"): cv.string, vol.Optional("user_code"): cv.string,
                            vol.Optional("confirm", default=False): cv.boolean})
SCHEMA_AB_UPDATE = vol.Schema({**BASE, vol.Required("entry_id"): vol.Coerce(int), vol.Required("changes"): dict,
                               vol.Optional("confirm", default=False): cv.boolean})
SCHEMA_AB_DELETE = vol.Schema({**BASE, vol.Required("entry_ids"): [vol.Coerce(int)],
                               vol.Optional("confirm", default=False): cv.boolean})
SCHEMA_UC_RESET = vol.Schema({**BASE, vol.Optional("users"): [vol.Coerce(int)], vol.Optional("confirm", default=False): cv.boolean})
SCHEMA_UA_SET = vol.Schema({**BASE, vol.Required("user"): vol.Coerce(int), vol.Required("allow"): {vol.In(list(ACCESS_FIELDS)): cv.boolean},
                            vol.Optional("confirm", default=False): cv.boolean})
PREVIEW = "Show this to the person; after their yes call again with confirm: true"


async def _soap(entry) -> RicohSoap:
    c = entry.runtime_data
    if not c.wim.username:
        raise ServiceValidationError("this needs the printer's administrator account (Reconfigure the printer)")
    base = await c.wim.detect()
    return RicohSoap(base, c._session, c.wim.username, c.wim._password or "")


def _wim(entry) -> RicohWim:
    c = entry.runtime_data
    # older models need up to ~20 s for a heavy page: allow 60 s per request for actions
    return RicohWim(c.host, c._session, username=c.wim.username, password=c.wim._password, timeout=60.0)


async def async_setup_services(hass: HomeAssistant) -> None:
    if hass.services.has_service(DOMAIN, SERVICE_GET):
        return

    async def get_settings(call: ServiceCall):
        entry = _entry(hass, call.data["device_id"])
        w = _wim(entry)
        admin = bool(call.data["as_admin"] and w.username)
        try:
            p = await w.page(call.data["page"], admin=admin)
        except RicohError as err:
            raise HomeAssistantError(str(err)) from err
        finally:
            await w.logout()
        return {"page": PAGES.get(call.data["page"], call.data["page"]), "as": "administrator" if admin else "guest",
                "values": _masked(p.as_dict())}

    async def get_form(call: ServiceCall):
        await _admin_only(hass, call)
        entry = _entry(hass, call.data["device_id"])
        w = _wim(entry)
        try:
            p, action = await w.edit_form(call.data["page"])
        except RicohError as err:
            raise HomeAssistantError(str(err)) from err
        finally:
            await w.logout()
        f = p.forms.get("form1") or next(iter(p.forms.values()))
        labels = {n: r.label for r in p.rows for n in r.controls}
        return {"posts_to": action, "fields": [
            {"name": c.name, "posted_as": c.field_name, "label": labels.get(c.name), "kind": c.kind,
             "value": "***" if MASK.search(c.name) and c.value else c.value,
             "choices": [o[1] or o[0] for o in c.options] if c.kind in ("select", "radio") else None}
            for c in f.controls.values() if c.kind != "hidden"]}

    async def set_settings(call: ServiceCall):
        await _admin_only(hass, call)
        entry = _entry(hass, call.data["device_id"])
        page, changes = call.data["page"], call.data["changes"]
        path = PAGES.get(page, page)
        w = _wim(entry)
        try:
            r = await w.apply(page, changes, dry_run=not call.data["confirm"], check=lambda f: _guard(entry, path, f))
        except RicohError as err:
            raise HomeAssistantError(str(err)) from err
        finally:
            await w.logout()
        if not call.data["confirm"]:
            return {"preview": True, "page": path, "would_send": _masked(r.sent),
                    "unchanged_same_name": _masked(r.related),
                    "next": "Show this to the person; after their yes call again with confirm: true"}
        hass.bus.async_fire(EVENT_CHANGED, {"device_id": call.data["device_id"], "page": path, "fields": sorted(r.sent)},
                            context=call.context)
        await entry.runtime_data.async_request_refresh()
        return {"done": True, "page": path, "sent": _masked(r.sent),
                "changed": {k: list(v) for k, v in _masked(r.changed).items()}, "messages": r.messages}

    async def wim_call(call: ServiceCall):
        entry = _entry(hass, call.data["device_id"])
        path, method = call.data["path"], call.data["method"]
        if not re.fullmatch(r"[A-Za-z0-9_/.-]{3,120}\.cgi", path) or ".." in path:
            raise ServiceValidationError("path must be a WIM .cgi path below /web/<zone>/<lang>/")
        w = _wim(entry)
        try:
            if method == "GET":
                html = await w.raw(path, admin=bool(w.username))
                p = parse_page(html)
                out = {"values": _masked(p.as_dict()), "forms": {k: {"action": f.action, "fields": sorted(f.controls)}
                                                                 for k, f in p.forms.items()},
                       "js_actions": p.js_actions[:40], "messages": p.messages[:20]}
                if call.data.get("raw"):
                    await _admin_only(hass, call)
                    # for mapping new pages: the page itself, with every password-like input value blanked
                    out["html"] = re.sub(r'(<input[^>]*name="[^"]*pass[^"]*"[^>]*value=")[^"]*', r"\1", html, flags=re.I)[:60000]
                return out
            await _admin_only(hass, call)
            data = dict(call.data["data"])
            _guard(entry, path, data)
            if not call.data["confirm"]:
                return {"preview": True, "post": path, "data": _masked(data),
                        "next": "Show this to the person; after their yes call again with confirm: true"}
            if call.data.get("form_page"):
                fp = parse_page(await w.raw(PAGES.get(call.data["form_page"], call.data["form_page"]), admin=True))
                tok = next((c.value for f in fp.forms.values() for n, c in f.controls.items() if n == "wimToken"), None)
                if tok:
                    data["wimToken"] = tok
            # keys like dnsServers#2 (from get_form) are sent under their real name, in the given order
            post = [(k.split("#", 1)[0], v) for k, v in data.items()] if any("#" in k for k in data) else data
            ans = parse_page(await w.raw(path, admin=True, method="POST", data=post))
            hass.bus.async_fire(EVENT_CHANGED, {"device_id": call.data["device_id"], "page": path, "fields": sorted(data)},
                                context=call.context)
            return {"done": True, "answer": _masked(ans.as_dict()), "messages": ans.messages[:20]}
        except RicohError as err:
            raise HomeAssistantError(str(err)) from err
        finally:
            await w.logout()

    def _soap_errors(fn):
        async def run(call: ServiceCall):
            try:
                return await fn(call)
            except RicohSoapError as err:
                raise HomeAssistantError(f"{err} ({err.code})" if err.code else str(err)) from err
        return run

    @_soap_errors
    async def address_book(call: ServiceCall):
        await _admin_only(hass, call)
        soap = await _soap(_entry(hass, call.data["device_id"]))
        entries = await soap.address_book()
        return {"count": len(entries), "entries": entries}

    @_soap_errors
    async def address_book_add(call: ServiceCall):
        await _admin_only(hass, call)
        entry = _entry(hass, call.data["device_id"])
        props = RicohSoap.entry_props(call.data["name"], call.data.get("email"), display=call.data.get("display_name"),
                                      user_code=call.data.get("user_code"))
        if not call.data["confirm"]:
            return {"preview": True, "add": dict(props), "next": PREVIEW}
        ans = await (await _soap(entry)).add_entry(props)
        hass.bus.async_fire(EVENT_CHANGED, {"device_id": call.data["device_id"], "page": "address book: add",
                                            "fields": [call.data["name"]]}, context=call.context)
        return {"done": True, **ans}

    @_soap_errors
    async def address_book_update(call: ServiceCall):
        await _admin_only(hass, call)
        entry = _entry(hass, call.data["device_id"])
        changes = {str(k): str(v) for k, v in call.data["changes"].items()}
        if any("password" in k.lower() for k in changes):
            raise ServiceValidationError("passwords are not changed through this action")
        if not call.data["confirm"]:
            return {"preview": True, "entry": call.data["entry_id"], "change": changes, "next": PREVIEW}
        ans = await (await _soap(entry)).update_entry(call.data["entry_id"], list(changes.items()))
        hass.bus.async_fire(EVENT_CHANGED, {"device_id": call.data["device_id"], "page": "address book: change",
                                            "fields": sorted(changes)}, context=call.context)
        return {"done": True, **ans}

    @_soap_errors
    async def address_book_delete(call: ServiceCall):
        await _admin_only(hass, call)
        entry = _entry(hass, call.data["device_id"])
        if not call.data["confirm"]:
            return {"preview": True, "delete": call.data["entry_ids"], "next": PREVIEW + " (cannot be undone)"}
        ans = await (await _soap(entry)).delete_entries(call.data["entry_ids"])
        hass.bus.async_fire(EVENT_CHANGED, {"device_id": call.data["device_id"], "page": "address book: delete",
                                            "fields": [str(i) for i in call.data["entry_ids"]]}, context=call.context)
        return {"done": True, **ans}

    @_soap_errors
    async def user_counters(call: ServiceCall):
        await _admin_only(hass, call)
        rows = await (await _soap(_entry(hass, call.data["device_id"]))).user_counters()
        return {"count": len(rows), "users": rows}

    @_soap_errors
    async def user_counters_reset(call: ServiceCall):
        await _admin_only(hass, call)
        entry = _entry(hass, call.data["device_id"])
        users = call.data.get("users")
        if not call.data["confirm"]:
            return {"preview": True, "reset": users or "all users", "next": PREVIEW + " (counters cannot be restored)"}
        ans = await (await _soap(entry)).reset_user_counters(users)
        hass.bus.async_fire(EVENT_CHANGED, {"device_id": call.data["device_id"], "page": "user counters: reset",
                                            "fields": [str(u) for u in (users or ["all"])]}, context=call.context)
        return {"done": True, **ans}

    @_soap_errors
    async def user_access(call: ServiceCall):
        await _admin_only(hass, call)
        soap = await _soap(_entry(hass, call.data["device_id"]))
        return {"functions_restrictable": await soap.access_capabilities(), "users": await soap.user_access()}

    @_soap_errors
    async def user_access_set(call: ServiceCall):
        await _admin_only(hass, call)
        entry = _entry(hass, call.data["device_id"])
        if not call.data["confirm"]:
            return {"preview": True, "user": call.data["user"], "allow": call.data["allow"], "next": PREVIEW}
        ans = await (await _soap(entry)).set_user_access(call.data["user"], call.data["allow"])
        hass.bus.async_fire(EVENT_CHANGED, {"device_id": call.data["device_id"], "page": "user access",
                                            "fields": sorted(call.data["allow"])}, context=call.context)
        return {"done": True, **ans}

    for name, fn, schema in (("address_book", address_book, SCHEMA_AB), ("address_book_add", address_book_add, SCHEMA_AB_ADD),
                             ("address_book_update", address_book_update, SCHEMA_AB_UPDATE),
                             ("address_book_delete", address_book_delete, SCHEMA_AB_DELETE),
                             ("user_counters", user_counters, SCHEMA_AB), ("user_counters_reset", user_counters_reset, SCHEMA_UC_RESET),
                             ("user_access", user_access, SCHEMA_AB), ("user_access_set", user_access_set, SCHEMA_UA_SET)):
        hass.services.async_register(DOMAIN, name, fn, schema, supports_response=SupportsResponse.ONLY)

    hass.services.async_register(DOMAIN, SERVICE_GET, get_settings, SCHEMA_GET, supports_response=SupportsResponse.ONLY)
    hass.services.async_register(DOMAIN, SERVICE_FORM, get_form, SCHEMA_FORM, supports_response=SupportsResponse.ONLY)
    hass.services.async_register(DOMAIN, SERVICE_SET, set_settings, SCHEMA_SET, supports_response=SupportsResponse.ONLY)
    async def explore_pages(call: ServiceCall):
        """Map every page of the device in the background (read-only); read the result in slices."""
        await _admin_only(hass, call)
        entry = _entry(hass, call.data["device_id"])
        runs = hass.data.setdefault(DOMAIN + "_explore", {})
        run = runs.get(entry.entry_id)
        if call.data["action"] == "start":
            if run and not run.get("done"):
                return {"running": True, "at": run.get("at"), "visited": run.get("visited")}
            run = runs[entry.entry_id] = {"done": False, "visited": 0, "at": None, "result": None}

            async def _go():
                w = _wim(entry)
                if not call.data["as_admin"]:
                    w.username = None

                def _progress(i, total, path):
                    run.update(visited=i, at=path, total=total)
                try:
                    res = await explore(w, progress=_progress)
                    run["result"] = res
                    folder = hass.config.path("ricoh_explore")

                    def _save():
                        os.makedirs(folder, exist_ok=True)
                        name = re.sub(r"\W+", "_", f"{entry.title}_{res['as']}").strip("_").lower()
                        with open(os.path.join(folder, name + ".json"), "w", encoding="utf-8") as fh:
                            json.dump(res, fh, indent=1, ensure_ascii=False)
                        return name + ".json"
                    run["file"] = await hass.async_add_executor_job(_save)
                except Exception as err:            # noqa: BLE001 - report, never crash HA
                    run["error"] = f"{type(err).__name__}: {err}"
                finally:
                    run["done"] = True
                    await w.logout()
            entry.async_create_background_task(hass, _go(), f"ricoh explore {entry.title}")
            return {"started": True, "next": "call again with action: result (it takes minutes on older models)"}
        if not run:
            return {"started": False, "next": "call with action: start first"}
        if not run.get("done") or not run.get("result"):
            return {k: v for k, v in run.items() if k != "result"}
        pages = run["result"]["pages"]
        keys = sorted(pages)
        o, n = call.data["offset"], call.data["limit"]
        return {"done": True, "as": run["result"]["as"], "file": run.get("file"), "count": len(keys),
                "offset": o, "next_offset": o + n if o + n < len(keys) else None,
                "pages": {k: pages[k] for k in keys[o:o + n]}}

    async def privacy_review(call: ServiceCall):
        """Read-only advice on DNS, time server, discovery and old protocols; suggestions go through set_settings."""
        entry = _entry(hass, call.data["device_id"])
        from homeassistant.util import dt as dt_util
        run = hass.data.get(DOMAIN + "_explore", {}).get(entry.entry_id) or {}
        if run.get("result") and run["result"].get("as") == "administrator":
            findings = review(run["result"]["pages"], dt_util.now())    # deeper: includes administrator pages
        else:
            w = _wim(entry)
            w.username = None                        # guest pages are enough: no administrator session
            findings = await review_device(w, dt_util.now())
        return {"findings": findings, "how": "apply a suggestion with ricoh.set_settings (page, changes); it previews "
                                             "first and only sends after confirm: true"}

    hass.services.async_register(DOMAIN, "privacy_review", privacy_review, vol.Schema({**BASE}),
                                 supports_response=SupportsResponse.ONLY)
    async def print_job(call: ServiceCall):
        """Print plain text, or a PDF / PostScript / PCL file from a folder Home Assistant may read."""
        from .aioricoh.controls import file_job, make_test_page_job, send_raw
        entry = _entry(hass, call.data["device_id"])
        host = entry.runtime_data.host
        if call.data.get("file"):
            path = call.data["file"]
            if not hass.config.is_allowed_path(path):
                raise ServiceValidationError(f"{path} is not in a folder Home Assistant may read "
                                             "(allowlist_external_dirs, e.g. /config/www or /media)")
            kind = path.rsplit(".", 1)[-1].lower()
            if kind not in ("pdf", "ps", "pcl"):
                raise ServiceValidationError("only .pdf, .ps or .pcl files")

            def _read():
                with open(path, "rb") as fh:
                    return fh.read(50_000_000)
            job = file_job(await hass.async_add_executor_job(_read), kind, call.data["copies"])
        elif call.data.get("text"):
            job = make_test_page_job(call.data["text"]) * max(1, min(call.data["copies"], 20))
        else:
            raise ServiceValidationError("give text or file")
        try:
            await send_raw(host, job)
        except (OSError, TimeoutError) as err:
            raise HomeAssistantError(f"{host}: the printer did not accept the job: {err}") from err
        return {"sent": True, "bytes": len(job)}

    hass.services.async_register(DOMAIN, "print", print_job, vol.Schema(
        {**BASE, vol.Optional("text"): cv.string, vol.Optional("file"): cv.string,
         vol.Optional("copies", default=1): vol.All(vol.Coerce(int), vol.Range(1, 99))}),
        supports_response=SupportsResponse.OPTIONAL)
    hass.services.async_register(DOMAIN, "explore", explore_pages, SCHEMA_EXPLORE, supports_response=SupportsResponse.ONLY)
    hass.services.async_register(DOMAIN, SERVICE_CALL, wim_call, SCHEMA_CALL, supports_response=SupportsResponse.ONLY)
