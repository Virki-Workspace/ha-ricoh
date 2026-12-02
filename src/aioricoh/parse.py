"""Parsers for Ricoh Web Image Monitor (WIM) pages.

WIM is machine-generated HTML that has looked the same since about 2010 (MP, IM and most SP models, and the same
devices sold as Savin, Lanier, Gestetner, Nashuatec, Rex-Rotary and Infotec). We use the standard library only, so the
package stays light enough for Home Assistant.

Two shapes cover almost every page:
  * settings pages: table rows "label : value", with section headers as one-cell rows. On the administrator's edit
    pages the value cell holds the form control (input, select, radio), so a row also tells us the field name.
  * the home and status pages: <dl><dt>label</dt><dd>: value</dd></dl> lists and <li> messages.
"""
from __future__ import annotations

import html as _html
import re
from dataclasses import dataclass, field

_WS = re.compile(r"\s+")
_TAG = re.compile(r"<[^>]+>")
_SCRIPT = re.compile(r"<(script|style)\b.*?</\1>", re.S | re.I)
_ATTR = re.compile(r'([\w:-]+)\s*=\s*("([^"]*)"|\'([^\']*)\'|([^\s>]+))')


def text(fragment: str) -> str:
    """Visible text of an HTML fragment, whitespace collapsed."""
    t = _html.unescape(_TAG.sub(" ", fragment)).replace("\xa0", " ")
    return _WS.sub(" ", t).strip()


def attrs(tag: str) -> dict[str, str]:
    out = {}
    for m in _ATTR.finditer(tag):
        v = m.group(3) if m.group(3) is not None else m.group(4) if m.group(4) is not None else m.group(5)
        out[m.group(1).lower()] = _html.unescape(v or "")
    if re.search(r"\schecked\b", tag, re.I):
        out.setdefault("checked", "checked")
    if re.search(r"\sselected\b", tag, re.I):
        out.setdefault("selected", "selected")
    if re.search(r"\sdisabled\b", tag, re.I):
        out.setdefault("disabled", "disabled")
    return out


@dataclass
class Control:
    """One form control as the browser would submit it."""
    name: str
    kind: str                      # text, password, hidden, radio, checkbox, select, textarea, file
    value: str | None              # current value (for radio: the checked one; for select: the selected one)
    options: list[tuple[str, str]] = field(default_factory=list)   # (value, label) for select and radio
    disabled: bool = False
    post: str | None = None        # the real field name when several controls share it (kept as name#2, name#3...)

    @property
    def field_name(self) -> str:
        return self.post or self.name


@dataclass
class Row:
    section: str
    label: str
    value: str
    controls: list[str] = field(default_factory=list)   # names of the form controls in this row


@dataclass
class Form:
    name: str
    action: str
    method: str
    controls: dict[str, Control]

    def payload(self) -> list[tuple[str, str]]:
        """What a browser would send for this form unchanged (radio: checked one; checkbox: only when checked)."""
        out = []
        for c in self.controls.values():
            if c.disabled or c.kind == "file" or c.value is None:
                continue
            out.append((c.name, c.value))
        return out

    def post_pairs(self, pairs) -> list[tuple[str, str]]:
        """Turn (control key, value) pairs into what is sent: name#2 -> name, in page order."""
        return [(self.controls[k].field_name if k in self.controls else k, v) for k, v in pairs]


@dataclass
class Page:
    title: str
    rows: list[Row]
    forms: dict[str, Form]
    js_actions: list[str]          # form actions set from JavaScript (document.form1.action = "setX.cgi")
    messages: list[str]

    def get(self, label: str, section: str | None = None, default: str | None = None) -> str | None:
        """Value of the first row with this label (case-insensitive), optionally within a section."""
        lab = label.lower()
        for r in self.rows:
            if r.label.lower() == lab and (section is None or r.section.lower() == section.lower()):
                return r.value
        return default

    def as_dict(self) -> dict[str, dict[str, str]]:
        """{section: {label: value}}; repeated labels get a number."""
        out: dict[str, dict[str, str]] = {}
        for r in self.rows:
            sec = out.setdefault(r.section or "General", {})
            k, n = r.label, 2
            while k in sec:
                k, n = f"{r.label} ({n})", n + 1
            sec[k] = r.value
        return out

    def field_for(self, label: str, section: str | None = None) -> list[str]:
        lab = label.lower()
        for r in self.rows:
            if r.label.lower() == lab and (section is None or r.section.lower() == section.lower()) and r.controls:
                return r.controls
        return []


_SKIP_LABELS = {"refresh", "back", "ok", "cancel", "details", "apply", "logout", "login", "help"}


def _controls_in(fragment: str) -> list[tuple[str, str, str | None, list[tuple[str, str]], bool]]:
    """(name, kind, value, options, disabled) for the controls in a fragment, in document order."""
    found = []
    pat = r"<select\b([^>]*)>(.*?)</select>|<textarea\b([^>]*)>(.*?)</textarea>|<input\b([^>]*)>"
    for m in re.finditer(pat, fragment, re.S | re.I):
        if m.group(1) is not None:
            tag, a, inner = "select", attrs(m.group(1)), m.group(2) + "</select>"
        elif m.group(3) is not None:
            tag, a, inner = "textarea", attrs(m.group(3)), m.group(4) + "</textarea>"
        else:
            tag, a, inner = "input", attrs(m.group(5)), ""
        name = a.get("name")
        if not name:
            continue
        dis = "disabled" in a
        if tag == "select":
            opts, sel = [], None
            for o in re.finditer(r"<option\b([^>]*)>(.*?)(?=<option\b|</select>)", inner, re.S | re.I):
                oa = attrs(o.group(1))
                v = oa.get("value", text(o.group(2)))
                opts.append((v, text(o.group(2))))
                if "selected" in oa:
                    sel = v
            if sel is None and opts:
                sel = opts[0][0]
            found.append((name, "select", sel, opts, dis))
        elif tag == "textarea":
            body = re.sub(r"</textarea>$", "", inner, flags=re.I)
            found.append((name, "textarea", _html.unescape(body), [], dis))
        else:
            kind = a.get("type", "text").lower()
            if kind in ("button", "submit", "reset", "image"):
                continue
            val = a.get("value", "on" if kind == "checkbox" else "")
            if kind in ("radio", "checkbox"):
                nxt = re.search(r"<input\b|</td>|<br", fragment[m.end():], re.I)
                lab = text(fragment[m.end(): m.end() + (nxt.start() if nxt else 120)])[:60]
                found.append((name, kind, val if "checked" in a else None, [(val, lab)], dis))
            else:
                found.append((name, kind, val, [], dis))
    return found


def _merge(controls: dict[str, Control], items) -> list[str]:
    names = []
    for name, kind, value, options, dis in items:
        c = controls.get(name)
        if c is not None and kind != "radio":
            # A second text/select/hidden/checkbox with the same name (e.g. DNS Server 1-3 all named dnsServers):
            # keep each one, the browser sends them all in order.
            n = 2
            while f"{name}#{n}" in controls:
                n += 1
            key = f"{name}#{n}"
            controls[key] = Control(key, kind, value, list(options), dis, post=name)
            names.append(key)
            continue
        if c is None:
            c = controls[name] = Control(name, kind, value if kind != "checkbox" else value, list(options), dis)
        else:
            if kind in ("radio",):
                c.options.extend(options)
                if value is not None:
                    c.value = value
            elif kind == "checkbox" and value is not None:
                c.value = value
        if name not in names:
            names.append(name)
    return names


def parse_page(raw: str) -> Page:
    """Parse any WIM page into rows (section, label, value, controls), forms and messages."""
    title_m = re.search(r"<title>(.*?)</title>", raw, re.S | re.I)
    js_actions = re.findall(r"\.action\s*=\s*['\"]([^'\"]+\.cgi[^'\"]*)['\"]", raw)
    # Newer WIM pages name the save target only inside script code (e.g. a submit helper called with 'xxxSet.cgi'):
    # keep every .cgi the scripts mention, in order, after the explicit form actions.
    for script in re.findall(r"<script\b[^>]*>(.*?)</script>", raw, re.S | re.I):
        for ref in re.findall(r"['\"]([\w./-]+\.cgi)(?:\?[^'\"]*)?['\"]", script):
            if ref not in js_actions:
                js_actions.append(ref)
    body = _SCRIPT.sub("", raw)
    forms: dict[str, Form] = {}
    rows: list[Row] = []
    messages: list[str] = []
    for fm in re.finditer(r"<form\b([^>]*)>(.*?)</form>", body, re.S | re.I):
        fa = attrs(fm.group(1))
        f = Form(fa.get("name", f"form{len(forms) + 1}"), fa.get("action", ""), fa.get("method", "get").lower(), {})
        _merge(f.controls, _controls_in(fm.group(2)))
        forms[f.name] = f
    section = ""
    all_controls: dict[str, Control] = {}
    for tr in re.finditer(r"<tr\b[^>]*>((?:(?!<tr\b).)*?)</tr>", body, re.S | re.I):   # innermost rows only
        cells_raw = re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", tr.group(1), re.S | re.I)
        if not cells_raw:
            continue
        cells = [text(c) for c in cells_raw]
        visible = [c for c in cells if c and c != ":"]
        ctrl_names = _merge(all_controls, _controls_in(tr.group(1)))
        if not visible and not ctrl_names:
            continue
        has_colon = any(c == ":" or c.startswith(":") for c in cells) or any(c.lstrip().startswith(":") for c in cells[1:])
        if len(visible) == 1 and not ctrl_names and not has_colon:
            if visible[0].lower() not in _SKIP_LABELS:
                section = visible[0]
            continue
        if not visible or any(v.lower() == "refresh" for v in visible):
            continue                                   # empty, or the page's own title bar
        label = visible[0].lstrip(": ").strip()
        if label.lower() in _SKIP_LABELS:
            continue
        value = " ".join(v.lstrip(": ").strip() for v in visible[1:]).strip()
        if ctrl_names:
            # an edit page: show what is chosen or filled in, not every choice the form offers
            shown = []
            for n in ctrl_names:
                c = all_controls[n]
                if c.kind in ("hidden",):
                    continue
                if "pass" in n.lower():
                    shown.append("***" if c.value else "")
                elif c.kind in ("select", "radio"):
                    shown.append(next((lab or v for v, lab in c.options if v == c.value), c.value or ""))
                elif c.kind == "checkbox":
                    shown.append("on" if c.value else "off")
                else:
                    shown.append(c.value or "")
            shown = [x for x in shown if x not in (None,)]
            if any(shown):
                labels = [o[1] for n in ctrl_names for o in all_controls[n].options if o[1]]
                unit = visible[-1] if len(visible) > 1 and not any(lab in visible[-1] for lab in labels) else ""
                value = " ".join(x for x in shown if x).strip()
                if unit and unit not in value and len(unit) < 25 and not unit.lower().startswith(("on", "off", "active", "inactive")):
                    value = f"{value} {unit}".strip()
        rows.append(Row(section, label, value, ctrl_names))
    for dl in re.finditer(r"<dl\b[^>]*>\s*<dt\b[^>]*>(.*?)</dt>\s*<dd\b[^>]*>(.*?)</dd>\s*</dl>", body, re.S | re.I):
        label, value = text(dl.group(1)), text(dl.group(2)).lstrip(":").strip()
        if label and len(label) < 80 and not re.search(r"<(ul|dl)\b", dl.group(2), re.I):
            rows.append(Row("Summary", label, value, []))
    for li in re.finditer(r"<li\b[^>]*>([^<]{2,200})</li>", body, re.I):
        t = text(li.group(1))
        if t:
            messages.append(t)
    return Page(text(title_m.group(1)) if title_m else "", rows, forms, js_actions, messages)


# ---------- status page ----------
_TONER_FULL_WIDTH = 160   # the toner bar is 160 px at 100 % on every WIM generation we have seen


def parse_status(raw: str) -> dict:
    """getStatus.cgi: per function (Printer, Copier, Scanner, Fax) its state and messages; toner bars; trays."""
    body = _SCRIPT.sub("", raw)
    out: dict = {"functions": {}, "toner": {}, "input_trays": {}, "output_trays": {}, "system": None}
    for blk in re.finditer(r'<dt class="listboxdtm">([^<]+)</dt>\s*<dd\b[^>]*>(.*?)</dd>', body, re.S):
        name, dd = text(blk.group(1)), blk.group(2)
        bar = re.search(r'<img\b[^>]*deviceStTnBar[^>]*>', dd)
        if bar or 'class="tonerArea"' in dd:
            a = attrs(bar.group(0)) if bar else {}
            lvl = round(int(a["width"]) * 100 / _TONER_FULL_WIDTH) if a.get("width", "").isdigit() else None
            out["toner"][name] = {"level": min(100, lvl) if lvl is not None else None,
                                  "state": a.get("alt") or text(dd) or None}
            continue
        state_m = re.search(r'<div class="float-l[^"]*">(?:<img[^>]*>)?([^<]*)</div>', dd)
        msgs = [text(x) for x in re.findall(r"<li>(.*?)</li>", dd, re.S)]
        state = text(state_m.group(1)) if state_m else text(dd)
        out["functions"][name] = {"state": state, "messages": msgs}
    for sec, key in (("linkInTray", "input_trays"), ("linkOutTray", "output_trays")):
        i = body.find(f'name="{sec}"')
        if i < 0:
            continue
        j = body.find('<a name="link', i + 10)
        part = body[i: j if j > 0 else None]
        for blk in re.finditer(r'<dt class="listboxdtm">([^<]+)</dt>\s*<dd\b[^>]*>(.*?)</dd>', part, re.S):
            out[key][text(blk.group(1))] = text(blk.group(2))
    out["system"] = (out["functions"].get("System") or {}).get("state")
    for f in list(out["functions"]):
        if f in out["toner"] or f in out["input_trays"] or f in out["output_trays"]:
            out["functions"].pop(f)
    return out


def parse_login_form(raw: str) -> dict:
    """authForm.cgi: the wimToken and the field names (userid/password are base64 encoded by the page's JavaScript)."""
    p = parse_page(raw)
    f = p.forms.get("form1") or next(iter(p.forms.values()), None)
    if not f:
        raise ValueError("no login form on this page")
    return {"action": f.action, "fields": {k: c.value for k, c in f.controls.items()}}
