import asyncio

from aioricoh import RicohWim
from aioricoh.explore import UNSAFE, _companions, _norm, save_candidates
from aioricoh.parse import parse_page

MAIL = """<html><head><script src="/web/entry/en/websys/deliMail/dm.xjs"></script></head><body>
<form name="form1" method="post"><input type="hidden" name="wimToken" value="123">
<table><tr><td>SMTP Server Name</td><td><input type="text" name="smtpServer" value="smtp.example.com"></td></tr>
<tr><td>SMTP Port No.</td><td><input type="text" name="smtpPortUi" value="25"><input type="hidden" name="smtpPort" value="25"></td></tr>
</table></form></body></html>"""
XJS = "function applyButton(){ postForm('mailConfSet.cgi'); } function pw(){ go('mailConfGetPasswd.cgi'); }"
TIMER = """<form name="form1"><input type="hidden" name="sicTimeout" value="1:30">
<table><tr><td>System Auto Reset Timer</td><td><input name="sicTimeout_min" value="1"> min
<input name="sicTimeout_sec" value="30"> sec</td></tr></table></form>
<script>function applyButton(){ document.form1.action = "setTimerConfig.cgi"; }</script>"""


def test_norm():
    assert _norm("websys/config/getX.cgi", "../../websys/netw/getTcp.cgi") == "websys/netw/getTcp.cgi"
    assert _norm("websys/config/getX.cgi", "/web/entry/en/websys/deliMail/dm.xjs") == "websys/deliMail/dm.xjs"
    assert _norm("a/b.cgi", "http://example.com/x.cgi") is None


def test_save_candidates_external_script():
    page = parse_page(MAIL)
    assert save_candidates("websys/deliMail/mailConfGet.cgi", page, {"x": XJS})[0] == "mailConfSet.cgi"
    # without the script only the unconfirmed mirror is left
    assert save_candidates("websys/deliMail/mailConfGet.cgi", page, {}) == ["mailConfSet.cgi"]
    assert save_candidates("websys/netw/getTcp.cgi", parse_page("<form></form>"), {}) == ["setTcp.cgi"]


def test_companions():
    c = {n: x for f in parse_page(MAIL).forms.values() for n, x in f.controls.items()}
    assert _companions(c) == {"smtpPort": ["smtpPortUi"]}


def test_unsafe():
    for bad in ("setTimerConfig.cgi", "mailConfSet.cgi", "logout.cgi", "resetMachine.cgi", "delEntry.cgi"):
        assert UNSAFE.search(bad), bad
    for ok in ("getTcp.cgi", "deliConfGet.cgi", "atRemoteSetupGet.cgi", "configList.cgi", "registAdminGet.cgi"):
        assert not UNSAFE.search(ok), ok


class _Fake(RicohWim):
    def __init__(self, pages):
        super().__init__("192.0.2.1", username="admin", password="")
        self.pages, self.posted, self.logged_in, self.base = pages, None, True, "http://192.0.2.1"

    async def raw(self, path, admin=None, method="GET", data=None):
        if method == "POST":
            self.posted = (path, data)
            return "<html></html>"
        if path not in self.pages:
            from aioricoh import RicohError
            raise RicohError(f"{path} answered HTTP 404")
        return self.pages[path]


def test_apply_mail_uses_script_target_and_companion():
    w = _Fake({"websys/deliMail/mailConfGet.cgi": MAIL, "websys/deliMail/dm.xjs": XJS})
    page, action = asyncio.run(w.edit_form("websys/deliMail/mailConfGet.cgi"))
    assert action == "websys/deliMail/mailConfSet.cgi"
    r = asyncio.run(w.apply("websys/deliMail/mailConfGet.cgi", {"smtpPortUi": "587"}, dry_run=True))
    assert r.sent == {"smtpPortUi": "587", "smtpPort": "587"}


def test_apply_timer_min_sec():
    w = _Fake({"websys/config/getTimerConfig.cgi": TIMER})
    r = asyncio.run(w.apply("websys/config/getTimerConfig.cgi", {"sicTimeout_min": "2"}, dry_run=True))
    assert r.sent == {"sicTimeout_min": "2", "sicTimeout": "2:30"}  # min + ":" + sec as the page script does


def test_review():
    import datetime as dt
    from aioricoh.review import review
    pages = {"websys/netw/getTcp.cgi": {"rows": {"Ethernet / Default Gateway Address": "192.0.2.1",
                                                 "DNS Server / DNS Server1": "192.0.2.1",
                                                 "DNS Server / DNS Server2": "8.8.8.8", "Ethernet / WINS": "Active"}},
             "websys/config/getDateTimeConfig.cgi": {"rows": {"SNTP Server Name": "", "Set Date": "01 day 12 month 2026 year",
                                                              "Set Time": "11 :48"}}}
    f = review(pages, dt.datetime(2026, 12, 1, 19, 36))
    topics = {(x["topic"], x["what"].split(" ")[0]) for x in f}
    assert ("dns", "DNS") in topics and ("discovery", "WINS") in topics
    assert any(x["suggest"] == {"page": "date_time", "changes": {"SNTP Server Name": "nl.pool.ntp.org"}} for x in f)
    assert any("minutes off" in x["what"] for x in f)
    assert next(x for x in f if x["topic"] == "dns")["suggest"]["changes"] == {"DNS Server2": "9.9.9.9"}


def test_apply_keeps_repeated_dns_fields():
    html = """<form name="form1"><input type="hidden" name="wimToken" value="1"><table>
<tr><td>DNS Server1</td><td><input type="text" name="dnsServers" value="192.0.2.1"></td></tr>
<tr><td>DNS Server2</td><td><input type="text" name="dnsServers" value="8.8.8.8"></td></tr>
<tr><td>DNS Server3</td><td><input type="text" name="dnsServers" value="192.0.2.3"></td></tr>
</table></form><script>function a(){ document.form1.action = "setTcp.cgi"; }</script>"""
    w = _Fake({"websys/netw/getTcp.cgi": html})
    asyncio.run(w.apply("websys/netw/getTcp.cgi", {"DNS Server2": "9.9.9.9"}))
    path, data = w.posted
    assert path == "websys/netw/setTcp.cgi"
    assert [v for k, v in data if k == "dnsServers"] == ["192.0.2.1", "9.9.9.9", "192.0.2.3"]


def test_review_admin_dns_layout():
    from aioricoh.review import review
    rows = {"Ethernet / DNS Server": "Specify", "Auto-Obtain (DHCP) / DNS Server1(DHCP)": "192.0.2.1",
            "Auto-Obtain (DHCP) / DNS Server3": "192.0.2.1", "Specify / DNS Server1": "192.0.2.1",
            "Specify / DNS Server2": "8.8.8.8", "Specify / DNS Server3": "192.0.2.9"}
    f = review({"websys/netw/getTcp.cgi": {"rows": rows}})
    assert not any("come from DHCP" in x["what"] for x in f)
    assert next(x for x in f if x["topic"] == "dns")["suggest"]["changes"] == {"DNS Server2": "9.9.9.9"}
