"""Ricoh's device web services (SOAP under /DH/): the address book and per-user counters and access control.

These are the services Ricoh's own management tools use. Ricoh does not publish them; the way of calling them is taken
from two MIT-licensed projects (see CREDITS.md): Ricoh.NET by Gerald Heeres (devicemanagement and udirectory) and
ricoh-ldap-sync by Meyer Oppelt (udirectory, with a written protocol description). Our own code, async, standard
library XML only.

Every call needs the printer's administrator account (the same one as for Web Image Monitor). A session is opened with
startSession and must always be closed: an open exclusive session blocks address book edits on the panel until its
time limit runs out. Use the async context managers, which always close.

  address book   /DH/udirectory       list, add, change, delete entries (scan-to-mail destinations, user codes)
  device         /DH/devicemanagement  per-user counters (read, reset), per-user access (copier, printer, scanner,
                                       fax, document server: allowed or restricted), which access controls exist
"""
from __future__ import annotations

import logging
import time
import base64
import contextlib
import re
import unicodedata
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from typing import Any

import aiohttp

NS_ENV = "http://schemas.xmlsoap.org/soap/envelope/"
NS_ENC = "http://schemas.xmlsoap.org/soap/encoding/"
NS_XS = "http://www.w3.org/2001/XMLSchema"
NS_XSI = "http://www.w3.org/2001/XMLSchema-instance"
NS_ITT = "http://www.ricoh.co.jp/xmlns/schema/rdh/commontypes"
NS_UDIR = "http://www.ricoh.co.jp/xmlns/soap/rdh/udirectory"
NS_DM = "http://www.ricoh.co.jp/xmlns/soap/rdh/devicemanagement"
NS_DM_SCHEMA = "http://www.ricoh.co.jp/xmlns/schema/rdh/devicemanagement"
PAGE = 50                     # printers return at most 50 rows per search and refuse larger reads
SESSION_SECONDS = 60

ENTRY_PROPS = ("id", "index", "entryType", "name", "longName", "displayedOrder", "tagId", "auth:", "auth:name",
               "mail:", "mail:address", "isSender", "isDestination", "lastAccessDateTime",
               "remoteFolder:", "remoteFolder:type", "remoteFolder:path")          # never *:password

USER_COUNTERS = "usageCounter.userCounter"
USER_ACCESS = "usageControl.userRestrict"
DEVICE_ACCESS = "usageControl.applRestrict"
# Function -> the access-control fields that switch it (Ricoh.NET DeviceAccessControl). The device stores RESTRICTIONS:
# "on" means the user may NOT use it.
ACCESS_FIELDS = {"copier": ("copyMono", "copyBlack", "copyTwin", "copyFull"), "printer": ("printerBlack", "printerFull"),
                 "scanner": ("scannerBlack", "scannerFull"), "fax": ("faxSend",), "document_server": ("localStorage",)}
TABS = {letter: str(i + 2) for i, group in enumerate(("AB", "CD", "EF", "GH", "IJK", "LMN", "OPQ", "RST", "UVW", "XYZ"))
        for letter in group}


_LOG = logging.getLogger(__name__)

class RicohSoapError(Exception):
    def __init__(self, message: str, code: str | None = None):
        super().__init__(message)
        self.code = code


def _b64(s: str | None) -> str:
    return base64.b64encode((s or "").encode("utf-8")).decode("ascii")


def _q(ns: str, tag: str) -> str:
    return f"{{{ns}}}{tag}"


def _sub(parent: ET.Element, tag: str, text: Any = None) -> ET.Element:
    el = ET.SubElement(parent, tag)
    if text is not None:
        el.text = str(text)
    return el


def _array(parent: ET.Element, tag: str, item_type: str) -> ET.Element:
    el = _sub(parent, tag)
    el.set(_q(NS_XSI, "type"), "soap-enc:Array")
    el.set(_q(NS_ENC, "arrayType"), item_type)
    return el


def _local(el: ET.Element) -> str:
    return el.tag.rsplit("}", 1)[-1]


def _child(el: ET.Element | None, name: str) -> ET.Element | None:
    if el is None:
        return None
    return next((c for c in el if _local(c) == name), None)


def _text(el: ET.Element | None, name: str) -> str:
    c = _child(el, name)
    return (c.text or "").strip() if c is not None else ""


def _props(el: ET.Element | None) -> dict[str, str]:
    return {_text(i, "propName"): _text(i, "propVal") for i in (el if el is not None else [])}


ET.register_namespace("s", NS_ENV)
ET.register_namespace("xsi", NS_XSI)
ET.register_namespace("soap-enc", NS_ENC)
ET.register_namespace("u", NS_UDIR)
ET.register_namespace("dms", NS_DM)


def envelope(ns: str, method: str) -> tuple[ET.Element, ET.Element]:
    """The SOAP 1.1 envelope Ricoh expects: soap-encoding, method element in the service namespace, children unqualified.
    Array types name prefixes in attribute values (xs:string[], ricoh:property[], dm:field[]): those are declared on the
    method element; xsi and soap-enc are declared by ElementTree because attribute names use them."""
    root = ET.Element(_q(NS_ENV, "Envelope"))
    root.set(_q(NS_ENV, "encodingStyle"), NS_ENC)
    body = ET.SubElement(root, _q(NS_ENV, "Body"))
    call = ET.SubElement(body, _q(ns, method))
    for prefix, uri in (("xs", NS_XS), ("ricoh", NS_ITT), ("itt", NS_ITT), ("dm", NS_DM_SCHEMA)):
        call.set(f"xmlns:{prefix}", uri)
    return root, call


def _serialise(root: ET.Element) -> bytes:
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


@dataclass
class DeviceObject:
    """One devicemanagement object: a user counter or a user access-control record."""
    oid: int
    name: str
    cls: str
    fields: dict[str, str] = field(default_factory=dict)
    types: dict[str, str] = field(default_factory=dict)


class RicohSoap:
    """`base` is the printer's web address as Web Image Monitor uses it (http://host or https://host)."""

    def __init__(self, base: str, session: aiohttp.ClientSession, username: str, password: str, *,
                 verify_ssl: bool = False, timeout: float = 30.0) -> None:
        self.base = base.rstrip("/")
        self._session = session
        self._user, self._password = username, password
        self._ssl = True if verify_ssl else False
        self._timeout = aiohttp.ClientTimeout(total=timeout, connect=8)

    # ---------- transport ----------
    async def _call(self, ns: str, path: str, method: str, root: ET.Element) -> ET.Element:
        data = _serialise(root)
        headers = {"Content-Type": "text/xml; charset=utf-8", "SOAPAction": f"{ns}#{method}"}
        t0 = time.monotonic()
        try:
            async with self._session.post(self.base + path, data=data, headers=headers, ssl=self._ssl,
                                          timeout=self._timeout) as r:
                body, status = await r.read(), r.status
        except (aiohttp.ClientError, TimeoutError) as err:
            _LOG.debug("%s %s: %s after %.1f s", self.base, method, type(err).__name__, time.monotonic() - t0)
            raise RicohSoapError(f"{method}: {type(err).__name__}: {err}") from err
        _LOG.debug("%s %s: HTTP %s in %.1f s", self.base, method, status, time.monotonic() - t0)
        if b"<!DOCTYPE" in body[:500] or b"<!ENTITY" in body:
            raise RicohSoapError(f"{method}: refused a response with a DTD")
        try:
            doc = ET.fromstring(body)
        except ET.ParseError as err:
            raise RicohSoapError(f"{method}: HTTP {status}, response is not XML") from err
        fault = next((e for e in doc.iter() if _local(e) == "Fault"), None)
        if fault is not None:
            code = next((e.text for e in fault.iter() if _local(e) == "errorCode"), None)
            desc = next((e.text for e in fault.iter() if _local(e) in ("errorDescription", "faultstring")), None)
            _LOG.debug("%s %s: fault %s", self.base, method, code or desc)
            raise RicohSoapError(f"{method}: {desc or code or 'SOAP fault'}", code)
        if status != 200:
            raise RicohSoapError(f"{method}: HTTP {status}")
        body_el = next((e for e in doc if _local(e) == "Body"), None)
        result = next(iter(body_el), None) if body_el is not None else None
        if result is None:
            raise RicohSoapError(f"{method}: empty SOAP body")
        return result

    async def protocol_version(self) -> str:
        """devicemanagement getProtocolVersion: needs no session or account; shows that the service answers."""
        root, _ = envelope(NS_DM, "getProtocolVersion")
        return _text(await self._call(NS_DM, "/DH/devicemanagement", "getProtocolVersion", root), "returnValue")

    @contextlib.asynccontextmanager
    async def _sess(self, ns: str, path: str, write: bool):
        root, call = envelope(ns, "startSession")
        _sub(call, "stringIn", f"SCHEME={_b64('BASIC')};UID:UserName={_b64(self._user)};"
                               f"PWD:Password={_b64(self._password)};PES:Encoding=")
        _sub(call, "timeLimit", SESSION_SECONDS)
        if ns == NS_UDIR:
            _sub(call, "lockMode", "X" if write else "S")
        res = await self._call(ns, path, "startSession", root)
        if _text(res, "returnValue") != "OK" or not _text(res, "stringOut"):
            raise RicohSoapError(f"startSession refused ({_text(res, 'returnValue') or 'no answer'})")
        sid = _text(res, "stringOut")
        try:
            yield sid
        finally:
            with contextlib.suppress(RicohSoapError):
                root, call = envelope(ns, "terminateSession")
                _sub(call, "sessionId", sid)
                await self._call(ns, path, "terminateSession", root)

    # ---------- address book (udirectory) ----------
    def _ud(self, method: str, sid: str) -> tuple[ET.Element, ET.Element]:
        root, call = envelope(NS_UDIR, method)
        _sub(call, "sessionId", sid)
        return root, call

    async def _ids(self, sid: str) -> list[int]:
        ids: list[int] = []
        for page in range(200):
            root, call = self._ud("searchObjects", sid)
            _sub(_array(call, "selectProps", "xs:string[]"), "item", "id")
            _sub(call, "fromClass", "entry")
            order = _sub(_array(call, "orderBy", "ricoh:queryOrderBy[]"), "item")
            _sub(order, "propName", "index")
            _sub(order, "isDescending", "false")
            _sub(call, "rowOffset", page * PAGE)
            _sub(call, "rowCount", PAGE)
            res = await self._call(NS_UDIR, "/DH/udirectory", "searchObjects", root)
            total = int(_text(res, "numOfResults") or 0)
            for row in list(_child(res, "rowList") or [])[:max(total - page * PAGE, 0)]:
                v = _props(row).get("id", "")
                if v.isdigit() and len(v) < 10:          # very long ids are not ordinary entries
                    ids.append(int(v))
            if _text(res, "returnValue") == "EOD" or (page + 1) * PAGE >= total:
                return ids
        raise RicohSoapError("searchObjects: did not reach the end of the address book")

    async def address_book(self, props: tuple[str, ...] = ENTRY_PROPS) -> list[dict[str, str]]:
        """Every entry with the given properties (passwords are never read)."""
        props = tuple(p for p in props if "password" not in p.lower())
        async with self._sess(NS_UDIR, "/DH/udirectory", write=False) as sid:
            ids, out = await self._ids(sid), []
            for start in range(0, len(ids), PAGE):
                root, call = self._ud("getObjectsProps", sid)
                lst = _array(call, "objectIdList", "xs:string[]")
                for i in ids[start:start + PAGE]:
                    _sub(lst, "item", f"entry:{i}")
                sel = _array(call, "selectProps", "xs:string[]")
                for p in props:
                    _sub(sel, "item", p)
                res = await self._call(NS_UDIR, "/DH/udirectory", "getObjectsProps", root)
                out += [_props(item) for item in (_child(res, "returnValue") or [])]
            return out

    @staticmethod
    def entry_props(name: str, email: str | None = None, *, display: str | None = None, user_code: str | None = None,
                    tab: str | None = None) -> list[tuple[str, str]]:
        """Properties for a new person entry: name (max 20), key display (max 16), e-mail destination, user code, tab."""
        plain = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().upper()
        first = next((c for c in plain if c.isalpha()), "")
        props = [("entryType", "user"), ("name", name[:20]), ("longName", (display or name)[:16]), ("displayedOrder", "5"),
                 ("tagId", tab or TABS.get(first, "1"))]
        if email:
            props += [("mail:", "true"), ("mail:address", email), ("isSender", "false"), ("isDestination", "true")]
        if user_code:
            props += [("auth:", "true"), ("auth:name", user_code)]
        return props

    async def add_entry(self, props: list[tuple[str, str]]) -> dict:
        async with self._sess(NS_UDIR, "/DH/udirectory", write=True) as sid:
            root, call = self._ud("putObjects", sid)
            _sub(call, "objectClass", "entry")
            item = _sub(_array(call, "propListList", "ricoh:propertyList[]"), "item")
            for k, v in props:
                p = _sub(item, "item")
                _sub(p, "propName", k)
                _sub(p, "propVal", v)
            res = await self._call(NS_UDIR, "/DH/udirectory", "putObjects", root)
            return {"answer": _text(res, "returnValue") or "sent"}

    async def update_entry(self, entry_id: int, props: list[tuple[str, str]]) -> dict:
        async with self._sess(NS_UDIR, "/DH/udirectory", write=True) as sid:
            root, call = self._ud("putObjectProps", sid)
            _sub(call, "objectId", f"entry:{int(entry_id)}")
            lst = _array(call, "propList", "ricoh:property[]")
            for k, v in props:
                p = _sub(lst, "item")
                _sub(p, "propName", k)
                _sub(p, "propVal", v)
            res = await self._call(NS_UDIR, "/DH/udirectory", "putObjectProps", root)
            return {"answer": _text(res, "returnValue") or "sent"}

    async def delete_entries(self, ids: list[int]) -> dict:
        async with self._sess(NS_UDIR, "/DH/udirectory", write=True) as sid:
            root, call = self._ud("deleteObjects", sid)
            lst = _array(call, "objectIdList", "xs:string[]")
            for i in ids:
                _sub(lst, "item", f"entry:{int(i)}")
            res = await self._call(NS_UDIR, "/DH/udirectory", "deleteObjects", root)
            return {"answer": _text(res, "returnValue") or "sent"}

    # ---------- device management ----------
    def _dm(self, method: str, sid: str) -> tuple[ET.Element, ET.Element]:
        root, call = envelope(NS_DM, method)
        _sub(call, "sessionId", sid)
        return root, call

    async def _objects(self, sid: str, cls: str) -> list[int]:
        root, call = self._dm("getObjects", sid)
        _sub(call, "deviceId", 0)
        _sub(call, "objectClass", cls)
        res = await self._call(NS_DM, "/DH/devicemanagement", "getObjects", root)
        return [int(i.text) for i in (_child(res, "returnValue") or []) if (i.text or "").strip().isdigit()]

    async def _capability(self, sid: str, oid: int) -> list[dict[str, str]]:
        root, call = self._dm("getObjectCapability", sid)
        _sub(call, "deviceId", 0)
        _sub(call, "objectId", oid)
        _sub(call, "option", "ALL")
        res = await self._call(NS_DM, "/DH/devicemanagement", "getObjectCapability", root)
        fl = _child(_child(res, "returnValue"), "fieldList")
        return [{_local(c): (c.text or "").strip() for c in f} for f in (fl or [])]

    async def _object(self, sid: str, oid: int, names: list[str]) -> DeviceObject:
        root, call = self._dm("getObject", sid)
        _sub(call, "deviceId", 0)
        _sub(call, "objectId", oid)
        lst = _array(call, "fieldList", "xs:string[]")
        for n in names:
            _sub(lst, "item", n)
        res = await self._call(NS_DM, "/DH/devicemanagement", "getObject", root)
        rv = _child(res, "returnValue")
        obj = DeviceObject(int(_text(rv, "oid") or oid), _text(rv, "name"), _text(rv, "class"))
        for f in (_child(rv, "fieldList") or []):
            obj.fields[_text(f, "name")] = _text(f, "value")
            obj.types[_text(f, "name")] = _text(f, "type")
        return obj

    async def _read_class(self, cls: str, only: set[str] | None = None) -> tuple[list[DeviceObject], list[dict[str, str]]]:
        async with self._sess(NS_DM, "/DH/devicemanagement", write=False) as sid:
            oids = await self._objects(sid, cls)
            if not oids:
                return [], []
            cap = await self._capability(sid, oids[0])          # the same for every object of a class (Ricoh.NET)
            names = [c.get("name", "") for c in cap if c.get("name") and (only is None or c.get("name") in only)]
            out: list[DeviceObject] = []
            for o in oids:                                    # learn the refused fields once, then skip them
                obj = await self._object_tolerant(sid, o, names)
                bad = set(filter(None, obj.fields.get("_unreadable", "").split(",")))
                readable = [k for k in obj.fields if k != "_unreadable"]
                if not readable:
                    _LOG.debug("%s %s: object %s has no readable field; skipped", self.base, cls, o)
                    continue                                  # refused as a whole: not a reason to forget its fields
                if bad:
                    names = [n for n in names if n not in bad]
                out.append(obj)
            return out, cap

    async def _object_tolerant(self, sid: str, oid: int, names: list[str]) -> DeviceObject:
        """getObject with every field the capability lists; some firmwares (MP C3003, usageControl.userRestrict) refuse
        the whole request with COMMON_BAD_PARAMETER when one listed field is not readable. Then the fields are read one
        by one and the refused ones are left out (named in obj.fields['_unreadable'])."""
        try:
            return await self._object(sid, oid, names)
        except RicohSoapError as err:
            if "BAD_PARAMETER" not in f"{err} {err.code or ''}":
                raise
        obj, bad = None, []
        for n in names:
            try:
                one = await self._object(sid, oid, [n])
            except RicohSoapError:
                bad.append(n)
                continue
            if obj is None:
                obj = one
            else:
                obj.fields.update(one.fields)
                obj.types.update(one.types)
        if obj is None:                                  # e.g. an empty or built-in entry: skip it, keep the rest
            obj = DeviceObject(oid, "", "")
        if bad:
            obj.fields["_unreadable"] = ",".join(bad)
        return obj

    async def _update(self, sid: str, obj: DeviceObject, cls: str, values: dict[str, str], replace_all: bool) -> str:
        root, call = self._dm("updateObject", sid)
        _sub(call, "deviceId", 0)
        o = _sub(call, "object")
        _sub(o, "name", obj.name)
        _sub(o, "class", cls)
        _sub(o, "oid", obj.oid)
        fl = _array(o, "fieldList", "dm:field[]")
        for k, v in values.items():
            f = _sub(fl, "item")
            _sub(f, "name", k)
            _sub(f, "value", v)
            _sub(f, "type", obj.types.get(k, ""))
        opts = _sub(_array(call, "options", "itt:property[]"), "item")
        _sub(opts, "propName", "replaceAll")
        _sub(opts, "propVal", "true" if replace_all else "false")
        res = await self._call(NS_DM, "/DH/devicemanagement", "updateObject", root)
        return _text(res, "returnValue") or _text(res, "failedCode") or "sent"

    async def user_counters(self) -> list[dict]:
        """Counters per user code: [{oid, name, counters: {field: value}}]."""
        objs, _ = await self._read_class(USER_COUNTERS)
        return [{"oid": o.oid, "name": o.name, "counters": o.fields} for o in objs]

    async def reset_user_counters(self, oids: list[int] | None = None) -> dict:
        """Set the resettable counters of the given users (or all) to 0. *Account and *Total fields are not writable on
        older firmware and are left alone (Ricoh.NET)."""
        async with self._sess(NS_DM, "/DH/devicemanagement", write=True) as sid:
            all_oids = await self._objects(sid, USER_COUNTERS)
            targets = [o for o in all_oids if oids is None or o in oids]
            if not targets:
                return {"reset": 0}
            cap = await self._capability(sid, targets[0])
            numeric = [c["name"] for c in cap if c.get("name") and c.get("type", "").lower() in
                       ("int", "integer", "unsignedint", "long", "number", "xsd:int", "xsd:unsignedint")
                       and not c["name"].lower().endswith(("account", "total"))]
            done = {}
            for oid in targets:
                obj = await self._object(sid, oid, numeric)
                done[oid] = await self._update(sid, obj, USER_COUNTERS, {n: "0" for n in numeric}, replace_all=True)
            return {"reset": len(done), "answers": done, "fields": numeric}

    async def access_capabilities(self) -> list[str]:
        """Which functions the device can restrict per user (copier, printer, scanner, fax, document_server)."""
        async with self._sess(NS_DM, "/DH/devicemanagement", write=False) as sid:   # the field list is enough
            oids = await self._objects(sid, DEVICE_ACCESS)
            cap = await self._capability(sid, oids[0]) if oids else []
        names = {c.get("name", "") for c in cap}
        return [fn for fn, fields in ACCESS_FIELDS.items() if names & set(fields)]

    async def user_access(self) -> list[dict]:
        """Per user: which functions are allowed. The device stores restrictions; we turn them around."""
        need = {f for fs in ACCESS_FIELDS.values() for f in fs} | {"authName", "userName", "name"}
        objs, _ = await self._read_class(USER_ACCESS, only=need)   # only these: the MP C3003 is slow per field
        out = []
        for o in objs:
            allowed = {}
            for fn, fields in ACCESS_FIELDS.items():
                vals = [o.fields[f] for f in fields if f in o.fields]
                if vals:
                    allowed[fn] = all(v.lower() == "off" for v in vals)
            out.append({"oid": o.oid, "name": o.name, "allowed": allowed, "fields": o.fields})
        return out

    async def set_user_access(self, oid: int, allow: dict[str, bool]) -> dict:
        """Allow (True) or restrict (False) functions for one user, e.g. {"copier": False, "scanner": True}."""
        unknown = set(allow) - set(ACCESS_FIELDS)
        if unknown:
            raise RicohSoapError(f"unknown functions {sorted(unknown)}; use {sorted(ACCESS_FIELDS)}")
        async with self._sess(NS_DM, "/DH/devicemanagement", write=True) as sid:
            cap = await self._capability(sid, oid)
            names = [c["name"] for c in cap if c.get("name")]
            obj = await self._object_tolerant(sid, oid, names)
            values = dict(obj.fields)
            for fn, ok in allow.items():
                for f in ACCESS_FIELDS[fn]:
                    if f in values:
                        values[f] = "off" if ok else "on"
            changed = {k: v for k, v in values.items() if v != obj.fields.get(k)}
            if not changed:
                return {"changed": {}, "answer": "nothing to change"}
            bools = {k: v for k, v in values.items() if v.lower() in ("on", "off")}
            ans = await self._update(sid, obj, USER_ACCESS, bools, replace_all=False)
            return {"changed": changed, "answer": ans}
