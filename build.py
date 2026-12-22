"""Refresh the offline demo from the supplied fictional step file."""
import csv
import json
from pathlib import Path
from datetime import date, timedelta

folder = Path(__file__).resolve().parent
rows = []
with (folder / 'hedi_daily_steps.csv').open(encoding='utf-8-sig') as source:
    for item in csv.DictReader(source):
        day = date.fromisoformat(item['date'])
        assert day == date(2026, 9, 1) + timedelta(days=len(rows))
        hours = float(item['insole_worn_h'])
        steps = int(item['steps']) if item['steps'] else None
        assert 0 <= hours <= 24 and (steps is None or steps >= 0)
        rows.append([day.isoformat(), hours, steps])

assert len(rows) == 90
page = folder / 'index.html'
html = page.read_text(encoding='utf8')
start = html.index('const daily = ') + len('const daily = ')
end = html.index(';', start)
page.write_text(html[:start] + json.dumps(rows) + html[end:], encoding='utf8')
