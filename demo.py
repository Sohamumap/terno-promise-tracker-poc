import json
from datetime import date
from promises import status
today = date(2026, 12, 16)
rows = status(json.load(open("data/sent.json")), today)
print(f"Promises found in sent mail (today is {today}):\n")
for r in sorted(rows, key=lambda r: r["due"]):
    print(f"  {r['status']:9}  due {r['due']}  to {r['to']:22} \"{r['what']}\"")
print(f"\nNeeds attention: {sum(r['status'] in ('overdue', 'due today') for r in rows)}")
