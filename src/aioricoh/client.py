"""Async client for Ricoh Web Image Monitor (WIM).

Reading works as guest for most pages (status, counters, device info, IPv4, Bonjour, AirPrint, email, webpage, SMB,
syslog). The administrator login unlocks the same pages as edit forms, plus security, SSL/TLS, SNMP, certificates and
the machine reset. Every change goes through `apply()`: it reads the edit form exactly as a browser would, changes only
the fields you name, submits it with the page's own one-time wimToken, and reads the page again so you can compare.

WIM allows only a few administrator sessions at once and keeps them until the auto-logout timer (default 30 min), so
always use the client as an async context manager or call `logout()`.
"""
from __future__ import annotations

import asyncio
import base64
import logging
import re
import time
import ssl
from dataclasses import dataclass, field
from typing import Any

import aiohttp

from .parse import Page, parse_login_form, parse_page, parse_status, text

_LOG = logging.getLogger(__name__)

# Guest/administrator pages that exist on every WIM generation we have seen (MP C3003 2013 up to IM C3000 2020).
PAGES: dict[str, str] = {
    "home": "websys/webArch/topPage.cgi",
    "status": "websys/webArch/getStatus.cgi",
    "device_info": "websys/status/configuration.cgi",
    "counter": "websys/status/getUnificationCounter.cgi",
    "inquiry": "websys/config/getInquiryInfo.cgi",
    "config_list": "websys/webArch/configList.cgi",
    "system": "websys/config/getSystemConfig.cgi",
    "date_time": "websys/config/getDateTimeConfig.cgi",
    "timer": "websys/config/getTimerConfig.cgi",
    "email": "websys/deliMail/mailConfGet.cgi",
    "interface": "websys/netw/getInterface.cgi",
    "wireless": "websys/interface/getWvLan.cgi",
    "ipv4": "websys/netw/getTcp.cgi",
    "ipv6": "websys/netw/getTcpIpV6.cgi",
    "smb": "websys/netw/getSmb.cgi",
    "bonjour": "websys/config/getRendezvousConfig.cgi",
    "airprint": "websys/config/airPrintGet.cgi",
    "syslog": "websys/netw/getSysLog.cgi",
    "ssh": "websys/netw/sshGetSSHConfig.cgi",
    "webpage": "websys/netw/getWebPage.cgi",
    "extended_security": "websys/extendedSecurity/getExtendedSecurity.cgi",
    "scan_send": "scanSetting/scanSetting_getSend.cgi",
    "printer_basic": "webprinter/config.cgi",
}


class RicohError(Exception):
    """Something the device refused or we could not understand."""


class RicohAuthError(RicohError):
    """Login failed, or the page needs the administrator."""


@dataclass
class ApplyResult:
    path: str
    sent: dict[str, str]
    changed: dict[str, tuple[Any, Any]]     # label -> (before, after) as shown on the page
    messages: list[str]
    related: dict[str, str] = field(default_factory=dict)   # other fields posted under the same name, unchanged


def _b64(s: str) -> str:
    return base64.b64encode(s.encode("utf-8")).decode("ascii")


class RicohWim:
    """One device. `host` is an IP or name; http is tried first and followed to https when the device redirects."""

    def __init__(self, host: str, session: aiohttp.ClientSession | None = None, *, username: str | None = None,
                 password: str | None = None, language: str = "en", verify_ssl: bool = False,
                 timeout: float = 20.0) -> None:
        self.host = host
        self._own_session = session is None
        self._session = session
        self.username, self._password = username, password
        self.language = language
        self._ssl: ssl.SSLContext | bool = True if verify_ssl else False
        self._timeout = aiohttp.ClientTimeout(total=timeout, connect=8)
        self.base: str | None = None
        self.logged_in = False
        self._lock = asyncio.Lock()            # one request at a time per device: WIM is slow and single-minded

    # ---------- session ----------
    async def __aenter__(self) -> "RicohWim":
        if self._session is None:
            self._session = aiohttp.ClientSession(cookie_jar=aiohttp.CookieJar(unsafe=True))
        return self

    async def __aexit__(self, *exc) -> None:
        await self.close()

    async def close(self) -> None:
        try:
            if self.logged_in:
                await self.logout()
        finally:
            if self._own_session and self._session is not None:
                await self._session.close()
                self._session = None

    def _zone(self, admin: bool) -> str:
        return f"/web/{'entry' if admin else 'guest'}/{self.language}/"

    async def _request(self, method: str, url: str, **kw) -> tuple[int, str, str]:
        if self._session is None:
            self._session = aiohttp.ClientSession(cookie_jar=aiohttp.CookieJar(unsafe=True))
            self._own_session = True
        headers = {"User-Agent": "Mozilla/5.0 (aioricoh)", "Referer": url}
        async with self._lock:
            async with self._session.request(method, url, ssl=self._ssl, timeout=self._timeout, headers=headers,
                                             allow_redirects=True, **kw) as r:
                body = await r.text(errors="replace")
                return r.status, str(r.url), body

    async def detect(self) -> str:
        """The scheme and host the device wants (some redirect http to https)."""
        if self.base:
            return self.base
        status, url, _ = await self._request("GET", f"http://{self.host}/web/guest/{self.language}/websys/webArch/mainFrame.cgi")
        if status >= 400:
            raise RicohError(f"{self.host}: Web Image Monitor answered HTTP {status}")
        self.base = url.split("/web/")[0]
        return self.base

    async def raw(self, path: str, admin: bool | None = None, method: str = "GET", data=None) -> str:
        """A page by its path below /web/<zone>/<lang>/ (or an absolute /web/... path)."""
        base = await self.detect()
        adm = self.logged_in if admin is None else admin
        if adm and not self.logged_in:
            await self.login()
        url = base + (path if path.startswith("/") else self._zone(adm) + path)
        status, final, body = await self._request(method, url, data=data)
        if status >= 400:
            raise RicohError(f"{self.host}: {path} answered HTTP {status}")
        if adm and ("authForm.cgi" in final or 'name="password_work"' in body):
            self.logged_in = False
            raise RicohAuthError(f"{self.host}: the administrator session expired or was refused")
        return body

    async def page(self, name_or_path: str, admin: bool | None = None) -> Page:
        return parse_page(await self.raw(PAGES.get(name_or_path, name_or_path), admin))

    # ---------- login ----------
    async def login(self) -> None:
        if not self.username:
            raise RicohAuthError(f"{self.host}: no administrator account configured for this device")
        base = await self.detect()
        form = parse_login_form(await self.raw("websys/webArch/authForm.cgi", admin=False))
        data = dict(form["fields"])
        data.update(userid_work="", password_work="", userid=_b64(self.username), password=_b64(self._password or ""))
        data.setdefault("open", "")
        status, final, body = await self._request("POST", f"{base}{self._zone(False)}websys/webArch/{form['action']}", data=data)
        sid = next((c.value for c in self._session.cookie_jar if c.key == "risessionid"), None)
        failed = re.search(r"(Login user name or login password is not correct|Authentication has failed|"
                           r"could not be authenticated|already logged in)", body, re.I)
        if failed or 'name="password_work"' in body or (sid is not None and not str(sid).lstrip("-").isdigit()) \
                or (sid is not None and int(sid) <= 0):
            raise RicohAuthError(f"{self.host}: login refused ({failed.group(1) if failed else 'login form shown again'})")
        self.logged_in = True
        try:                                            # prove it: an administrator page must not show the login form
            await self.raw("websys/webArch/topPage.cgi", admin=True)
        except RicohAuthError:
            self.logged_in = False
            raise RicohAuthError(f"{self.host}: login refused (no administrator session after login)")
        _LOG.debug("%s: logged in as %s", self.host, self.username)

    async def logout(self) -> None:
        if not self.logged_in:
            return
        try:
            await self.raw("websys/webArch/logout.cgi", admin=True, method="POST", data={})
        except Exception:  # noqa: BLE001 - some models answer logout with a malformed redirect; the session ends anyway
            pass
        finally:
            self.logged_in = False

    # ---------- reading ----------
    async def status(self) -> dict:
        st = parse_status(await self.raw(PAGES["status"]))
        home_raw = await self.raw(PAGES["home"])
        home = parse_page(home_raw)
        st["summary"] = {r.label: r.value for r in home.rows if r.section == "Summary"}
        # the device's own picture on its home page, e.g. /images/machineImageARDF.jpg (ARDF = reversing document
        # feeder, ADF = document feeder); served by the device itself, never copied into this project
        m = re.search(r"""src=['"](/images/machineImage(\w*)\.(?:jpg|gif|png))['"]""", home_raw)
        st["picture"] = m.group(1) if m else None
        st["document_feeder"] = {"ARDF": "reversing document feeder (duplex)", "ADF": "document feeder",
                                 "SPDF": "single-pass duplex document feeder"}.get(m.group(2).upper(), m.group(2) or None) if m else None
        return st

    async def panel_screen(self) -> bytes | None:
        """The operation panel as the device shows it now (\"Screen Monitoring\", MP generation; administrator).
        Returns image bytes, or None when the device has no such page."""
        try:
            page = await self.raw("websys/panelOperateGet.cgi", admin=True)
        except RicohError:
            return None
        m = re.search(r'name="wimToken" value="([^"]+)"', page)
        if not m:
            return None
        base = await self.detect()
        url = f"{base}{self._zone(True)}websys/panelOperateCapture.cgi?mode=0&wimToken={m.group(1)}&_={int(time.time() * 1000)}"
        async with self._lock:
            async with self._session.get(url, ssl=self._ssl, timeout=self._timeout, headers={"User-Agent": "Mozilla/5.0 (aioricoh)"}) as r:
                body = await r.read()
                if r.status != 200 or not r.headers.get("Content-Type", "").startswith("image/"):
                    return None
                return body

    async def device_info(self) -> dict:
        d = (await self.page("device_info")).as_dict()
        sysd = d.get("System", {})
        return {"model": sysd.get("Model Name"), "serial": sysd.get("Machine ID"), "memory": sysd.get("Total Memory"),
                "versions": d.get("Version", {}), "all": d}

    async def settings(self, name_or_path: str) -> dict[str, dict[str, str]]:
        return (await self.page(name_or_path)).as_dict()

    async def counters(self) -> dict:
        raw = await self.raw(PAGES["counter"])
        m = re.search(r"Total Counter.*?(\d[\d,.]*)", re.sub(r"<[^>]+>", " ", raw), re.S)
        return {"total": int(re.sub(r"\D", "", m.group(1))) if m else None, "all": parse_page(raw).as_dict()}

    async def check_login(self) -> bool:
        """Log in and straight out again; True when the account works."""
        await self.login()
        await self.logout()
        return True

    # ---------- changing ----------
    async def edit_form(self, name_or_path: str) -> tuple[Page, str]:
        """The administrator's edit page and the URL its form posts to."""
        path = PAGES.get(name_or_path, name_or_path)
        raw = await self.raw(path, admin=True)
        page = parse_page(raw)
        form = page.forms.get("form1") or next((f for f in page.forms.values() if f.controls), None)
        if form is None or not form.controls:
            raise RicohError(f"{self.host}: {path} has no edit form for this account")
        from .explore import save_candidates, _norm   # local import: explore imports parse only
        scripts = {}
        for src in re.findall(r"<script[^>]+src=['\"]([^'\"]+)['\"]", raw, re.I):
            sp = _norm(path, src.split("?")[0])
            if sp and not re.search(r"(common|disableControls|jquery)", sp, re.I) and len(scripts) < 4:
                try:
                    scripts[sp] = await self.raw(sp, admin=True)
                except RicohError:
                    pass
        cands = save_candidates(path, page, scripts)
        action = cands[0] if cands else form.action
        if not action:
            raise RicohError(f"{self.host}: {path}: could not find where the form posts to")
        if not action.startswith("/"):
            action = path.rsplit("/", 1)[0] + "/" + action
        return page, action

    def _resolve(self, page: Page, form_controls: dict, key: str, value: Any) -> tuple[str, str]:
        """Map a label ('Host Name') or a field name ('hostName') and a shown option ('Active') to what the form sends."""
        if key in form_controls:
            name = key
        else:
            names = page.field_for(key)
            names = [n for n in names if form_controls.get(n) and form_controls[n].kind not in ("hidden",)]
            if not names:
                raise RicohError(f"no field for {key!r} on this page; known labels: "
                                 + ", ".join(sorted({r.label for r in page.rows if r.controls}))[:600])
            if len(names) > 1:
                raise RicohError(f"{key!r} has several fields ({', '.join(names)}): name the field itself")
            name = names[0]
        c = form_controls[name]
        v = str(value)
        if c.kind in ("select", "radio") and c.options:
            vals = {o[0] for o in c.options}
            if v not in vals:
                by_label = {o[1].lower(): o[0] for o in c.options if o[1]}
                if v.lower() in by_label:
                    v = by_label[v.lower()]
                else:
                    raise RicohError(f"{key!r}: {value!r} is not one of {[o[1] or o[0] for o in c.options]}")
        if c.kind == "checkbox":
            on = str(value).lower() in ("1", "true", "on", "yes", "active")
            v = ((c.options[0][0] if c.options else "on") or "on") if on else ""
        return name, v

    async def apply(self, name_or_path: str, changes: dict[str, Any], *, dry_run: bool = False,
                    check=None) -> ApplyResult:
        """Change fields on one settings page. Keys are labels as shown in WIM or the form's field names.
        `check`, if given, is called with {field name: (label, new value, current value)} before anything
        is sent; raise in it to stop."""
        page, action = await self.edit_form(name_or_path)
        form = page.forms.get("form1") or next(f for f in page.forms.values() if f.controls)
        sent: dict[str, str] = {}
        for k, v in changes.items():
            n, val = self._resolve(page, form.controls, k, v)
            sent[n] = val
        # JavaScript normally copies visible fields into hidden "post" fields before submit; do the same
        from .explore import _companions
        for hidden, visible in _companions(form.controls).items():
            if hidden in sent:
                continue
            if any(v in sent for v in visible):
                mins, secs = sent.get(hidden + "_min"), sent.get(hidden + "_sec")
                bol, edit = hidden + "_boolean", hidden + "_edit"
                if bol in form.controls and edit in form.controls:
                    # set_dwsBooleanEditProperty: the number when the first choice is on, else "disable"
                    b = sent.get(bol, form.controls[bol].value)
                    first = form.controls[bol].options[0][0] if form.controls[bol].options else "true"
                    sent[hidden] = sent.get(edit, form.controls[edit].value) if b == first else "disable"
                elif mins is not None or secs is not None:
                    # set_sicTimeout in the page script: min.value + ":" + sec.value, exactly as typed
                    m = mins if mins is not None else (form.controls[hidden + "_min"].value
                                                       if hidden + "_min" in form.controls else "0")
                    sc = secs if secs is not None else (form.controls[hidden + "_sec"].value
                                                        if hidden + "_sec" in form.controls else "0")
                    sent[hidden] = f"{m}:{sc}"
                else:
                    src = next(v for v in visible if v in sent)
                    if not src.endswith(("_hour", "_day", "_month", "_year", "_boolean")):
                        sent[hidden] = sent[src]
        labels = {n: r.label for r in page.rows for n in r.controls}
        if check is not None:
            check({n: (labels.get(n, ""), v, form.controls[n].value) for n, v in sent.items()})
        payload = [(n, v) for n, v in form.payload() if n not in sent and not (form.controls[n].kind == "checkbox")]
        payload += [(n, v) for n, v in form.payload() if form.controls[n].kind == "checkbox" and n not in sent]
        payload += [(n, v) for n, v in sent.items() if v != "" or form.controls[n].kind != "checkbox"]
        order = {n: i for i, n in enumerate(form.controls)}            # page order matters for repeated names
        payload = form.post_pairs(sorted(payload, key=lambda kv: order.get(kv[0], 10**6)))
        related = {n: c.value or "" for n, c in form.controls.items() if n not in sent and
                   c.field_name in {form.controls[k].field_name for k in sent}}
        if dry_run:
            return ApplyResult(PAGES.get(name_or_path, name_or_path), sent, {}, ["dry run: nothing sent"], related)
        before = page.as_dict()
        msgs: list[str] = []
        try:
            answer = parse_page(await self.raw(action, admin=True, method="POST", data=payload))
            msgs = [m for m in answer.messages if m] + [r.label for r in answer.rows if not r.value][:5]
        except RicohError as err:
            # Seen on IM C3000 and MP C3003: the device takes the change, then answers 503 for a while as it applies
            # it (e.g. a new time server). Do not resend; read the page back below to see what happened.
            if "HTTP 503" not in str(err):
                raise
            msgs = ["the device answered 503 (busy applying the change)"]
        after = None
        for wait in (2, 4, 6, 8, 10):
            await asyncio.sleep(wait)
            try:
                after = (await self.page(name_or_path, admin=True)).as_dict()
                break
            except RicohAuthError:
                await self.login()               # some changes end the session
            except RicohError as err:
                if "HTTP 503" not in str(err):
                    raise
        if after is None:
            raise RicohError(f"{self.host}: change sent, but the page could not be read back (device busy); "
                             "check it again in a minute")
        changed = {}
        for sec in set(before) | set(after):
            for k in set(before.get(sec, {})) | set(after.get(sec, {})):
                a, b = before.get(sec, {}).get(k), after.get(sec, {}).get(k)
                if a != b:
                    changed[f"{sec} / {k}"] = (a, b)
        return ApplyResult(PAGES.get(name_or_path, name_or_path), sent, changed, msgs[:10])
