import xml.etree.ElementTree as ET

from aioricoh.soap import (NS_DM, NS_UDIR, RicohSoap, _array, _props, _serialise, _sub, envelope)


def test_envelope_is_valid_xml_with_prefixes():
    root, call = envelope(NS_UDIR, "searchObjects")
    _sub(call, "sessionId", "abc")
    _sub(_array(call, "selectProps", "xs:string[]"), "item", "id")
    raw = _serialise(root)
    doc = ET.fromstring(raw)                      # well formed, no duplicate attributes
    text = raw.decode()
    for prefix in ("xmlns:xs=", "xmlns:ricoh=", "xmlns:xsi=", "xmlns:soap-enc=", "xmlns:s="):
        assert prefix in text
    assert 'soap-enc:arrayType="xs:string[]"' in text and 'xsi:type="soap-enc:Array"' in text
    assert doc.find(".//{%s}searchObjects/sessionId" % NS_UDIR).text == "abc"


def test_entry_props_new_person():
    p = dict(RicohSoap.entry_props("Émile Zola de Tuinman", "e@example.com", user_code="1234"))
    assert p["name"] == "Émile Zola de Tuinma" and len(p["name"]) == 20
    assert p["tagId"] == "4"                      # E -> EF tab
    assert p["mail:address"] == "e@example.com" and p["isDestination"] == "true" and p["auth:name"] == "1234"


def test_property_list_parse():
    xml = "<r><item><propName>id</propName><propVal>7</propVal></item><item><propName>name</propName><propVal>A</propVal></item></r>"
    assert _props(ET.fromstring(xml)) == {"id": "7", "name": "A"}


def test_dm_update_envelope():
    root, call = envelope(NS_DM, "updateObject")
    o = _sub(call, "object")
    fl = _array(o, "fieldList", "dm:field[]")
    f = _sub(fl, "item")
    _sub(f, "name", "copyFull")
    _sub(f, "value", "on")
    raw = _serialise(root).decode()
    ET.fromstring(raw)
    assert "xmlns:dm=" in raw and 'arrayType="dm:field[]"' in raw
