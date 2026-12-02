"""Map a device's Web Image Monitor: every page in its menus, what each shows, and how each one saves.

Read-only. Meant for people extending this library to new pages or new models: run it once against a device and
compare the result between models. Password-like values never leave this module.

    async with RicohWim(host, username="admin", password="...") as w:
        result = await explore(w)
"""
from __future__ import annotations

import asyncio
import re
import time
from typing import Any, Callable

from .parse import parse_page

# Pages every model has; the administrator menu (configList.cgi) adds the rest.
GUEST_PAGES = [
    "websys/webArch/topPage.cgi", "websys/webArch/getStatus.cgi", "websys/status/configuration.cgi",
    "websys/status/getUnificationCounter.cgi", "websys/config/getInquiryInfo.cgi", "websys/webArch/configList.cgi",
    "websys/webArch/jobList.cgi", "webprinter/storedJob.cgi", "webdocbox/folderListPage.cgi",
    "webdocbox/docListPage.cgi", "uiCustom/uiCustomList.cgi", "websys/webArch/linkPage.cgi",
]
# Never opened by the explorer, not even with GET: save targets and anything that acts.
UNSAFE = re.compile(r"^set[A-Z_]|^del[A-Z]|Set\.cgi$|Set[A-Z]\w*\.cgi$|(?i:logout|reset|reboot|restart|delete|init|format|exec|"
                    r"cancel|start|stop|test|regist(?!Admin)|update|upload|download|clear|apply)")
_SECRET = re.compile(r"pass|pwd|secret|community|key|psk", re.I)
# Pages that list people (user names, user codes, file and job names): their row values are left out of the result
# unless keep_personal=True, so a result can be shared.
PERSONAL = re.compile(r"(adrs|address|EcoCounter|UserCounter|jobHistory|jobList|docList|docPrint|docSend|storedJob|"
                      r"folderList|errorHistory|LimitCount)", re.I)
_SECRET_ROW = re.compile(r"community|pass|pwd|secret|key|psk|user name|login user", re.I)
_LINK = re.compile(r"""(?:href=|jumpUrl\(|location\.href\s*=\s*|window\.open\()\s*['"]([^'"#]+\.cgi)[^'"]*['"]""")


def _norm(base_path: str, ref: str) -> str | None:
    """A link on a page (relative, ../../x, /web/zone/lang/x) as a path below /web/<zone>/<lang>/."""
    if ref.startswith(("http:", "https:", "javascript:")):
        return None
    if ref.startswith("/"):
        m = re.match(r"/web/(?:guest|entry)/[a-z]{2}/(.+)", ref)
        return m.group(1) if m else None
    parts = base_path.split("/")[:-1]
    for seg in ref.split("/"):
        if seg == "..":
            if parts:
                parts.pop()
        elif seg and seg != ".":
            parts.append(seg)
    return "/".join(parts)


def save_candidates(path: str, page, scripts: dict[str, str]) -> list[str]:
    """Where a settings page most likely posts to, best guess first (see DEVELOPERS.md, 'Saving')."""
    name = path.rsplit("/", 1)[-1]
    mirrors = []
    if re.match(r"get[A-Z]", name):
        mirrors.append("set" + name[3:])
    if "Get" in name:
        mirrors.append(name.replace("Get", "Set", 1))
    refs = list(page.js_actions)
    for body in scripts.values():
        for ref in re.findall(r"['\"]([\w./-]+\.cgi)(?:\?[^'\"]*)?['\"]", body):
            if ref not in refs:
                refs.append(ref)
    out: list[str] = []
    for m in mirrors:
        out += [r for r in refs if r.rsplit("/", 1)[-1] == m]
    out += [r for r in refs if re.search(r"(^|/)set\w*\.cgi$|Set\w*\.cgi$|set[A-Z]\w*\.cgi$", r)]
    out += mirrors                                   # unreferenced mirror: the usual pattern, unconfirmed
    seen, res = set(), []
    for r in out:
        if r not in seen and r.rsplit("/", 1)[-1] != name:
            seen.add(r)
            res.append(r)
    return res


def _companions(controls: dict) -> dict[str, list[str]]:
    """Visible fields whose value JavaScript copies into a hidden field before submit (XUi -> X, X_min+X_sec -> X)."""
    out: dict[str, list[str]] = {}
    for n, c in controls.items():
        if c.kind != "hidden":
            continue
        vis = [v for v in (n + "Ui", n + "UiRadio", n + "_edit", n + "_boolean", n + "_min", n + "_sec",
                           n + "_hour", n + "_day", n + "_month", n + "_year") if v in controls]
        if vis:
            out[n] = vis
    return out


async def explore(w, paths: list[str] | None = None, *, admin: bool | None = None, limit: int = 150,
                  page_timeout: float = 45.0, keep_personal: bool = False, progress: Callable[[int, int, str], None] | None = None) -> dict[str, Any]:
    """Visit the guest pages, the menus and every page they link to (once). Returns a dict per page:
    title, ms, rows (label: value, passwords masked), forms (fields with kind and options), links, script files,
    save candidates and hidden companions. Errors are recorded per page, never raised."""
    admin = bool(w.username) if admin is None else admin
    queue = list(paths or GUEST_PAGES)
    seen: set[str] = set()
    pages: dict[str, Any] = {}
    script_cache: dict[str, str] = {}
    i = 0
    while queue and i < limit:
        path = queue.pop(0)
        if path in seen or UNSAFE.search(path.rsplit("/", 1)[-1]):
            seen.add(path)
            continue
        seen.add(path)
        i += 1
        if progress:
            progress(i, len(queue) + i, path)
        t0 = time.monotonic()
        try:
            html = await asyncio.wait_for(w.raw(path, admin=admin), page_timeout)
        except Exception as err:                     # noqa: BLE001 - record and go on
            pages[path] = {"error": f"{type(err).__name__}: {err}"[:300], "ms": int((time.monotonic() - t0) * 1000)}
            continue
        ms = int((time.monotonic() - t0) * 1000)
        p = parse_page(html)
        srcs = []
        for s in re.findall(r"<script[^>]+src=['\"]([^'\"]+)['\"]", html, re.I):
            sp = _norm(path, s.split("?")[0])
            if sp and not re.search(r"(common|disableControls|jquery|wimcommon)", sp, re.I):
                srcs.append(sp)
        scripts = {}
        for sp in srcs[:6]:
            if sp not in script_cache:
                try:
                    script_cache[sp] = await asyncio.wait_for(w.raw(sp, admin=admin), page_timeout)
                except Exception:                    # noqa: BLE001
                    script_cache[sp] = ""
            scripts[sp] = script_cache[sp]
        links = []
        for ref in _LINK.findall(html):
            n = _norm(path, ref)
            if n and n not in links:
                links.append(n)
        rows = {}
        personal = bool(PERSONAL.search(path)) and not keep_personal
        for r in p.rows:
            key = f"{r.section} / {r.label}" if r.section else r.label
            secret = any(_SECRET.search(n) for n in r.controls) or _SECRET_ROW.search(key)
            default = re.match(r"(public|private|admin)\b", r.value or "")   # factory defaults are no secret
            rows[key] = ("***" if secret and r.value and not default else
                         "<left out: personal data>" if personal and r.value else r.value)
        forms = {}
        for fname, f in p.forms.items():
            forms[fname] = {"action": f.action, "fields": {
                n: {"kind": c.kind, **({"options": [o[1] or o[0] for o in c.options][:30]} if c.options else {}),
                    **({"value": ("***" if _SECRET.search(n) or (personal and c.value) else (c.value or "")[:80])}
                       if c.kind != "hidden" or not _SECRET.search(n) else {})}
                for n, c in f.controls.items() if n != "wimToken"}}
        controls = {n: c for f in p.forms.values() for n, c in f.controls.items()}
        pages[path] = {
            "title": p.title, "ms": ms, "bytes": len(html), "rows": rows, "forms": forms, "links": links,
            "scripts": srcs, "js_actions": p.js_actions[:40], "save": save_candidates(path, p, scripts),
            "companions": _companions(controls), "messages": p.messages[:10],
            "login_form": 'name="password_work"' in html,
        }
        for n in links:
            if n not in seen and n not in queue and re.search(r"\.cgi$", n) and not n.endswith(("help.cgi",)):
                queue.append(n)
    return {"pages": pages, "visited": i, "left": queue[:200], "as": "administrator" if admin else "guest"}
