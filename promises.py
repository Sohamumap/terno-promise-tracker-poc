"""Promise tracker: finds commitments you made in sent mail ("I'll send the deck by Friday"),
works out the due date, and checks whether a later message of yours kept the promise.
Runs entirely locally; nothing leaves the machine."""
import re
from datetime import date, timedelta

WEEKDAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
PROMISE = re.compile(r"\b(?:I'll|I will|I'm going to|will get you|let me)\s+(send|share|get back to you|follow up|review|call|book|draft|fix|look into)\b([^.!?\n]*)", re.I)
DUE = re.compile(r"\b(today|tomorrow|tonight|eod|end of day|next week|by (?:the )?end of (?:the )?week|(?:by |on )?(?:next )?(monday|tuesday|wednesday|thursday|friday|saturday|sunday)|in (\d+) days?)\b", re.I)


def resolve_due(text, sent):
    m = DUE.search(text)
    if not m:
        return sent + timedelta(days=3), False  # default when no date is said
    s = m.group(0).lower()
    if s in ("today", "tonight", "eod", "end of day"):
        return sent, True
    if s == "tomorrow":
        return sent + timedelta(days=1), True
    if "end of" in s and "week" in s:
        return sent + timedelta(days=(4 - sent.weekday()) % 7), True
    if s == "next week":
        return sent + timedelta(days=7 - sent.weekday()), True
    if m.group(3):
        return sent + timedelta(days=int(m.group(3))), True
    wd = WEEKDAYS.index(m.group(2).lower())
    delta = (wd - sent.weekday()) % 7 or 7
    if s.startswith("next") or "next " in s:
        delta += 7 if delta < 7 else 0
    return sent + timedelta(days=delta), True


def extract(sent_mail):
    out = []
    for m in sent_mail:
        for p in PROMISE.finditer(m["body"]):
            due, explicit = resolve_due(p.group(0), date.fromisoformat(m["date"]))
            out.append({"to": m["to"], "thread": m["thread"], "verb": p.group(1).lower(), "what": p.group(0).strip(),
                        "made": m["date"], "due": due.isoformat(), "explicit_date": explicit})
    return out


def kept(promise, sent_mail):
    for m in sent_mail:
        if m["thread"] == promise["thread"] and m["date"] > promise["made"]:
            if promise["verb"] in ("send", "share", "draft") and m.get("attachments"):
                return True
            if re.search(r"\b(here(?:'s| is)|attached|as promised|following up|done|fixed)\b", m["body"], re.I):
                return True
    return False


def status(sent_mail, today):
    rows = []
    for p in extract(sent_mail):
        if kept(p, sent_mail):
            st = "kept"
        elif p["due"] < today.isoformat():
            st = "overdue"
        elif p["due"] == today.isoformat():
            st = "due today"
        else:
            st = "open"
        rows.append(dict(p, status=st))
    return rows
