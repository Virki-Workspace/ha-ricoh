from pathlib import Path

from aioricoh.client import RicohWim
from aioricoh.models import identify
from aioricoh.parse import parse_login_form, parse_page, parse_status

F = Path(__file__).parent / "fixtures"


def load(n):
    return (F / n).read_text()


def test_status_im_generation():
    st = parse_status(load("imc3000_status.html"))
    assert st["system"] == "Status OK"
    assert st["toner"]["Black"]["level"] == 20
    assert st["toner"]["Magenta"]["state"] == "Cartridge Almost Empty"
    assert "Tray 1" in st["input_trays"]
    assert "Printer" in st["functions"] and "Black" not in st["functions"]


def test_status_mp_generation_attribute_order():
    st = parse_status(load("mpc3003_status.html"))
    assert st["toner"]["Black"]["level"] == 50 and st["toner"]["Yellow"]["level"] == 100


def test_status_call_service():
    st = parse_status(load("mpc3003_status_callservice.html"))
    assert st["system"] == "Call Service"
    assert st["toner"]["Black"]["state"] == "Cartridge Almost Empty"


def test_device_info_both_generations():
    for n, model, wim in (("imc3000_configuration.html", "IM C3000", "10.02"), ("mpc3003_configuration.html", "MP C3003", "1.22")):
        d = parse_page(load(n)).as_dict()
        assert d["System"]["Model Name"] == model
        assert d["Version"]["Web Image Monitor"] == wim


def test_settings_pages():
    tcp = parse_page(load("mpc3003_tcp.html"))
    assert tcp.get("Host Name") == "printer" and tcp.get("DHCP") == "Active"
    bon = parse_page(load("imc3000_bonjour.html"))
    assert bon.get("Local Hostname") == "printer.local"
    mail = parse_page(load("mpc3003_mail.html"))
    assert mail.get("SMTP Port No.") == "587"


def test_home_summary():
    rows = {r.label: r.value for r in parse_page(load("imc3000_top.html")).rows if r.section == "Summary"}
    assert rows["Device Name"] == "RICOH IM C3000" and rows["Host Name"] == "printer"


def test_login_form():
    f = parse_login_form(load("imc3000_authform.html"))
    assert f["action"] == "login.cgi"
    assert {"wimToken", "userid", "password", "userid_work", "password_work"} <= set(f["fields"])


def test_identify_and_icon():
    m = identify("RICOH IM C3000 9.03.1 / RICOH Network Printer C model / RICOH Network Scanner C model")
    assert (m.brand, m.model, m.colour, m.mfp, m.kind) == ("Ricoh", "IM C3000", True, True, "office_mfp")
    assert identify("SAVIN MP 2554").brand == "Savin"
    assert identify("RICOH SP C360SNw").kind == "printer"
    assert identify("Lanier SP 3610SF").kind == "small_mfp"


def test_resolve_label_and_option():
    html = """<form name="form1" action="setTcp.cgi"><table>
      <tr><td>Host Name</td><td>:</td><td><input type="text" name="hostName" value="printer"></td></tr>
      <tr><td>DHCP</td><td>:</td><td><input type="radio" name="dhcp" value="true" checked>Active
          <input type="radio" name="dhcp" value="false">Inactive</td></tr>
      <tr><td>Bonjour</td><td>:</td><td><select name="bonjour"><option value="1" selected>Active</option><option value="0">Inactive</option></select></td></tr>
    </table><input type="hidden" name="wimToken" value="1"></form>"""
    p = parse_page(html)
    f = p.forms["form1"]
    w = RicohWim("192.0.2.1")
    assert w._resolve(p, f.controls, "Host Name", "printer2") == ("hostName", "printer2")
    assert w._resolve(p, f.controls, "Bonjour", "Inactive") == ("bonjour", "0")
    assert w._resolve(p, f.controls, "dhcp", "false") == ("dhcp", "false")
    assert w._resolve(p, f.controls, "DHCP", "Inactive") == ("dhcp", "false")
    assert dict(f.payload())["wimToken"] == "1" and dict(f.payload())["dhcp"] == "true"


def test_repeated_field_names_are_kept():
    from aioricoh.parse import parse_page
    html = """<form name="form1"><table>
<tr><td>DNS Server1</td><td><input type="text" name="dnsServers" value="192.0.2.1"></td></tr>
<tr><td>DNS Server2</td><td><input type="text" name="dnsServers" value="8.8.8.8"></td></tr>
<tr><td>DNS Server3</td><td><input type="text" name="dnsServers" value="192.0.2.3"></td></tr>
</table></form>"""
    p = parse_page(html)
    f = p.forms["form1"]
    assert [c.value for c in f.controls.values()] == ["192.0.2.1", "8.8.8.8", "192.0.2.3"]
    assert p.get("DNS Server2") == "8.8.8.8"
    assert p.field_for("DNS Server2") == ["dnsServers#2"]
    assert f.post_pairs(f.payload()) == [("dnsServers", "192.0.2.1"), ("dnsServers", "8.8.8.8"), ("dnsServers", "192.0.2.3")]


def test_checkbox_group_same_name():
    from aioricoh.parse import parse_page
    html = """<form name="form1"><table><tr><td>Functions</td><td>
<input type="checkbox" name="func" value="copy" checked> Copier
<input type="checkbox" name="func" value="scan"> Scanner
<input type="checkbox" name="func" value="fax" checked> Fax</td></tr></table></form>"""
    f = parse_page(html).forms["form1"]
    assert f.post_pairs(f.payload()) == [("func", "copy"), ("func", "fax")]
