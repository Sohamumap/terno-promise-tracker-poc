# Promise tracker for your sent mail

**An independent proof of concept for Terno, built by Soham Umap ([Narrator Systems](https://narrator.systems)).**

> I am not affiliated with Terno. I read your public site and launch post, worked out a problem I think you are likely to face as you grow, and built a small working answer to it. Everything here runs on made-up sample data. Nothing comes from your systems.

## What I understand you do

Terno builds a private, on-device AI assistant that works across your email and messages, keeping your data local while helping you stay on top of what matters.

## The problem I think you face

The things that slip are rarely in a to-do app. They're the small promises made in passing: "I'll send the proposal by Wednesday", "let me look into the invoice today". Nobody writes them down, and the person waiting remembers far better than the person who promised. A private assistant is the right place to catch them, but it has to resolve vague dates correctly and know when a promise has already been kept, or it just adds noise.

## What this proof of concept does

- Finds commitments in sent messages with patterns for the common phrasings (I'll send, I will review, let me look into, I'll get back to you).
- Resolves relative dates against the day the message was sent: today, tomorrow, Friday, next Friday, end of week, in N days, with a sensible default when no date is given.
- Checks later messages in the same thread for an attachment or words like 'here's' or 'as promised', and marks those promises kept.
- Labels the rest overdue, due today or open, entirely on the device.

## How it works

```mermaid
flowchart TD
    A[Sent messages, on device] --> B[Find promise phrases: I'll send, let me look into ...]
    B --> C[Resolve due date from sent date: tomorrow, Friday, end of week]
    C --> D{Later message in same thread keeps it? attachment or 'here is'}
    D -->|yes| K[Kept: hide]
    D -->|no| E{Due date vs today}
    E -->|past| O[Overdue: nudge now]
    E -->|today| T[Due today]
    E -->|future| P[Open: remind on the day]
```

## Architecture

```mermaid
flowchart LR
    MAIL[(Local mail store)] --> EX[promises.extract]
    EX --> RD[resolve_due]
    EX --> KP[promises.kept]
    MAIL --> KP
    KP --> ST[promises.status]
    ST --> UI[Assistant nudges]
```

## Run it

Needs Python 3.10 or newer. No other packages are needed except `pytest` for the tests.

```bash
python3 demo.py          # runs the end-to-end demo on the sample data
python3 -m pytest -q     # runs the tests (4 passed)
```

## Demo output

```text
Promises found in sent mail (today is 2026-12-16):

  kept       due 2026-12-09  to ana@client.example     "I'll send the revised proposal by Wednesday"
  overdue    due 2026-12-11  to raj@partner.example    "I'll get back to you tomorrow on pricing"
  due today  due 2026-12-16  to lee@vendor.example     "Let me look into the invoice today"
  open       due 2026-12-18  to team@ourco.example     "I will review the onboarding doc by end of week"
  open       due 2026-12-25  to mo@friend.example      "I'll book the table for next friday"

Needs attention: 2
```

## What's in the repo

| File | What it does |
|---|---|
| `promises.py` | Promise extraction, date resolution, kept-check and status |
| `data/sent.json` | Six made-up sent messages |
| `demo.py` | Lists promises with status as of 16 Dec 2026 |
| `tests/` | Tests for dates, extraction, kept and overdue |

## What I inferred, and the limits

I inferred this from Terno's focus on a private, on-device assistant for email and messages. I don't know which features you already ship. The regex patterns stand in for a small local model; the date resolution and kept-check logic would stay the same either way.

This is a starting point, sized to show the approach in an afternoon's read, not a finished product. In a real engagement I would build it against your actual stack, data and edge cases.

## Work with me

I'm Soham Umap, founder of [Narrator Systems](https://narrator.systems). I build practical AI agents and automation, and I'd be glad to take this further with your team, whether that means hardening this idea, building something adjacent, or a written review of where your product could improve.

- Website: [narrator.systems](https://narrator.systems)
- GitHub: [@Sohamumap](https://github.com/Sohamumap)
