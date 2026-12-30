"""Checks reports.json before publishing. Run: python3 tools/check_reports.py"""
import json, re, sys
from datetime import date, timedelta
R = {'ne','sc','ce','ok','se','ke','sw','tb','nc','ph'}
M = {'beach','pier','inshore','offshore','lake'}
d = json.load(open('reports.json', encoding='utf-8')); bad = []
known = set(re.findall(r"'([A-Z][\w -]+)\|[bpiol]+\|\d{12}'", open('index.html', encoding='utf-8').read()))
today = date.today()
date.fromisoformat(d['updated'])
for i, x in enumerate(d['items']):
    def err(t): bad.append(f"item {i} ({x.get('region')}, {x.get('date')}): {t}")
    if set(x) - {'region','modes','fish','from','date','text','source','url'}: err('unknown field')
    if x.get('region') not in R: err('unknown region')
    if not x.get('modes') or set(x['modes']) - M: err('bad modes')
    if not x.get('fish') or len(x['fish']) > 5: err('needs 1 to 5 fish')
    for f in x.get('fish', []):
        if f not in known: print(f'note: item {i} fish "{f}" is not in the app list')
    try:
        dt = date.fromisoformat(x['date']); fr = date.fromisoformat(x.get('from', x['date']))
        if dt > today: err('date is in the future')
        if fr > dt: err('from is after date')
        if today - dt > timedelta(days=14): err('older than 14 days, remove it')
    except Exception: err('bad date')
    if not (20 <= len(x.get('text', '')) <= 320): err('text must be 20 to 320 characters')
    if re.search(r'[<>]|https?:|\(?\d{3}\)?[-. ]\d{3}[-. ]\d{4}', x.get('text', '')): err('no markup, links or phone numbers in text')
    if not str(x.get('url', '')).startswith('https://') or not x.get('source'): err('needs an https source')
print('\n'.join(bad) or f"OK: {len(d['items'])} items"); sys.exit(bool(bad))
