from datetime import date
from promises import resolve_due, extract, status
WED = date(2026, 12, 16)  # a Wednesday

def test_relative_dates():
    assert resolve_due("by tomorrow", WED)[0] == date(2026, 12, 17)
    assert resolve_due("by friday", WED)[0] == date(2026, 12, 18)
    assert resolve_due("by end of week", WED)[0] == date(2026, 12, 18)
    assert resolve_due("in 5 days", WED)[0] == date(2026, 12, 21)
    assert resolve_due("on wednesday", WED)[0] == date(2026, 12, 23)

def test_default_when_no_date():
    d, explicit = resolve_due("I'll send it", WED)
    assert d == date(2026, 12, 19) and not explicit

def test_extract():
    p = extract([{"to": "a", "thread": "t", "date": "2026-12-16", "body": "I'll send the deck by Friday."}])
    assert p[0]["verb"] == "send" and p[0]["due"] == "2026-12-18"

def test_kept_and_overdue():
    mail = [{"to": "a", "thread": "t", "date": "2026-12-01", "body": "I'll send it tomorrow"},
            {"to": "b", "thread": "u", "date": "2026-12-01", "body": "I'll call you tomorrow"},
            {"to": "a", "thread": "t", "date": "2026-12-02", "body": "attached", "attachments": ["x"]}]
    st = {r["thread"]: r["status"] for r in status(mail, WED)}
    assert st == {"t": "kept", "u": "overdue"}
