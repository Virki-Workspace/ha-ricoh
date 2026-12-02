from aioricoh.messages import printer_messages, raw_messages

WEB = {"system": "Call Service", "functions": {
    "Printer": {"messages": ["Low: Black Toner", "Energy Saver Mode", "Paper Misfeed: Tray 2"]},
    "Messages1": {"state": "Independent-supplier toner cartridge is set."}}}
SNMP = {"alerts": [{"text": "Independent-supplier Toner {30136}"}, {"text": "No Paper: Tray 1 {13200}"}],
        "toner": {"Black Toner": {"state": "near end"}, "Cyan Toner": {"state": "ok"}}}


def test_routine_dropped_and_codes_removed():
    m = raw_messages(WEB, SNMP)
    assert "Energy Saver Mode" not in m and "No Paper: Tray 1" in m


def test_dutch_explanations_merged():
    r = printer_messages(WEB, SNMP, "nl")
    assert r[0].startswith("de printer vraagt om een monteur")
    assert any(x.startswith("papier op: lade 1") for x in r)
    assert any(x.startswith("papierstoring lade 2") for x in r)
    assert sum("andere leverancier" in x for x in r) == 1      # reported twice by the device, shown once
    assert sum("zwarte toner" in x for x in r) == 1             # SNMP near end and the message: one line


def test_unknown_message_passes_through():
    assert printer_messages({"functions": {"Copier": {"messages": ["Something new"]}}}, {}, "es") == ["Something new"]


def test_tray_not_detected():
    assert printer_messages({"functions": {"Printer": {"messages": ["Not Detected: Tray 1"]}}}, {}, "nl") == [
        "lade 1 niet gevonden – duw hem helemaal dicht (Not Detected: Tray 1)"]
