import asyncio
import datetime as dt

from aioricoh.controls import CONTROLS, make_test_page_job, read_controls, set_control

from test_explore import _Fake

RENDEZVOUS = """<form name="form1"><input type="hidden" name="wimToken" value="1"><table>
<tr><td>IPv4</td><td><input type="radio" name="enableProtocolIPv4" value="true" checked>Active
<input type="radio" name="enableProtocolIPv4" value="false">Inactive</td></tr>
<tr><td>Computer Name</td><td><input type="text" name="computerName" value="Printer"></td></tr>
</table></form><script>function a(){ document.form1.action = "setRendezvousConfig.cgi"; }</script>"""
TIMER = """<form name="form1"><table><tr><td>Sleep Mode Timer</td><td>
<input type="text" name="autoOffTimeout_min" value="10">minute(s)<input type="hidden" name="autoOffTimeout_sec" value="0">
<input type="hidden" name="autoOffTimeout" value="10:00"></td></tr></table></form>
<script>function a(){ document.form1.action = "setTimerConfig.cgi"; }</script>"""
DATETIME = """<form name="form1"><table>
<tr><td>Set Date</td><td><input name="rtcDate_day" value="01"><input name="rtcDate_month" value="12"><input name="rtcDate_year" value="2026"></td></tr>
<tr><td>Set Time</td><td><input name="rtcTime_hour" value="11"><input name="rtcTime_min" value="48"></td></tr>
<tr><td>SNTP Server Name</td><td><input type="text" name="sntpServerAddress" value=""></td></tr></table></form>
<script>function a(){ document.form1.action = "setDateTimeConfig.cgi"; }</script>"""


def _w():
    return _Fake({"websys/config/getRendezvousConfig.cgi": RENDEZVOUS, "websys/config/getTimerConfig.cgi": TIMER,
                  "websys/config/getDateTimeConfig.cgi": DATETIME})


def test_read_controls_and_clock():
    v = asyncio.run(read_controls(_w(), dt.datetime(2026, 12, 1, 19, 36)))
    assert v["bonjour"] is True and v["sleep_timer"] == 10.0 and v["time_server"] == ""
    assert v["clock_offset"] == -468
    assert "ssdp" not in v                     # page missing on this fake device: control not offered


def test_set_switch_and_number():
    spec = {c.key: c for c in CONTROLS}
    w = _w()
    asyncio.run(set_control(w, spec["bonjour"], False))
    path, data = w.posted
    assert path.endswith("setRendezvousConfig.cgi") and ("enableProtocolIPv4", "false") in data
    assert ("computerName", "Printer") in data
    w = _w()
    asyncio.run(set_control(w, spec["sleep_timer"], 1))
    path, data = w.posted
    assert ("autoOffTimeout_min", "1") in data and ("autoOffTimeout", "1:0") in data


def test_number_range():
    import pytest
    from aioricoh import RicohError
    spec = {c.key: c for c in CONTROLS}
    with pytest.raises(RicohError):
        asyncio.run(set_control(_w(), spec["sleep_timer"], 999))


def test_page_job_shape():
    job = make_test_page_job("hello\nworld")
    assert job.startswith(b"\x1b%-12345X@PJL") and b"hello\r\nworld" in job and job.endswith(b"\x1b%-12345X")


def test_options_and_report():
    from aioricoh.options import installed_options
    from aioricoh.report import status_report
    info = {"memory": "1536MB", "model": "MP C3003", "all": {"System": {"Document Server": "Capacity : 73.3GB Free Space : 100 %"},
                                                            "Printer Language": {"Adobe PostScript 3": "1.09", "PS 3 Emulation": "---"}}}
    snmp = {"trays": {"Paper Tray 1": {}, "Paper Tray 2": {}, "Paper Tray 3": {}, "Bypass Tray": {}},
            "outputs": ["Internal Tray 1", "Finisher Shift Tray"], "supplies": {"Black Toner": {"level": 20}}}
    web = {"document_feeder": "document feeder", "functions": {"Fax": "Ready"}}
    o = installed_options(info, snmp, web)
    assert o["Hard disk (document server)"] == "73.3GB" and o["Adobe PostScript 3"] == "1.09"
    assert "PS 3 Emulation" not in o and o["Paper trays"] == 3 and o["Paper feed unit"] == "1 extra tray(s)"
    assert o["Finisher"] == "Finisher Shift Tray" and o["Fax"] == "installed"
    r = status_report("Test", "192.0.2.10", {"snmp": snmp, "web": web, "info": info}, o)
    assert "INSTALLED OPTIONS" in r and "Black Toner" in r and "20 %" in r


def test_restart_posts_confirmation_form():
    from aioricoh.controls import restart_device
    page = """<form name="form1"><input type="hidden" name="wimToken" value="77">
<input type="hidden" name="accessConf" value="abc"></form><form name="checkForm"></form>"""
    w = _Fake({"websys/webArch/getMachineReset.cgi": page})
    asyncio.run(restart_device(w))
    path, data = w.posted
    assert path == "websys/webArch/setMachineReset.cgi" and ("wimToken", "77") in data and ("accessConf", "abc") in data


def test_job_list_and_cancel():
    from aioricoh.controls import cancel_print_job
    from aioricoh.jobs import parse_jobs
    hist = ('<div class="listTitle">Function</div><div class="listTitle">No.</div><div class="listTitle">User Name</div>'
            '<div class="listTitle">File Name</div><div class="listTitle">Results</div>'
            '<tr><td class="listData"><img alt="Printer" title="Printer"></td><td class="listData">7</td>'
            '<td class="listData">anna</td><td class="listData">brief.pdf</td><td class="listData">Completed</td></tr>')
    r = parse_jobs(hist)
    assert r["jobs"] == [{"Function": "Printer", "No.": "7", "User Name": "anna", "File Name": "brief.pdf", "Results": "Completed"}]
    page = ('<form name="hideform" method="post" action="./jobReset.cgi"><input type="hidden" name="wimToken" value="5">'
            '<input type="hidden" name="operate" value="0"><input type="hidden" name="mode" value="1">'
            '<input type="hidden" name="kind" value="-1"></form>')
    w = _Fake({"webprinter/jobReset.cgi": page})
    asyncio.run(cancel_print_job(w))
    path, data = w.posted
    assert path == "webprinter/jobReset.cgi" and data["operate"] == "1" and data["kind"] == "0" and data["wimToken"] == "5"
