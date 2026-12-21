import json, os, glob, csv, re
from collections import Counter, defaultdict
B = '/home/claude'
master = json.load(open(f'{B}/data/master.json'))
dates = json.load(open(f'{B}/data/exam_dates.json'))
res = {}
for f in sorted(glob.glob(f'{B}/results/*.jsonl')):
    for ln in open(f):
        ln = ln.strip()
        if not ln: continue
        try: r = json.loads(ln)
        except Exception: continue
        res[(int(r['year']), int(r['n']))] = r  # last row wins

def first_line(t):
    t = re.sub(r'\s+', ' ', t).strip()
    return t[:220] + ('…' if len(t) > 220 else '')

rows = []
for q in master:
    r = res.get((q['year'], q['n']), {})
    st = r.get('hindu_status', '')
    if r.get('ca_link') == 'Static': st = 'N/A (static)'
    rows.append({
        'Year': q['year'], 'Q No.': q['n'], 'Exam date': dates[str(q['year'])],
        'Question (start)': first_line(q['text']),
        'Subject': r.get('subject', ''), 'Topic': r.get('topic', ''),
        'Current-affairs link': r.get('ca_link', ''),
        'News event': r.get('news_event', ''), 'Event date': r.get('event_date', ''),
        'The Hindu status': st, 'Hindu headline': r.get('hindu_title', ''),
        'Hindu URL': r.get('hindu_url', ''), 'Hindu published (metadata)': r.get('hindu_published', ''),
        'Days before exam': r.get('days_before_exam') if r.get('days_before_exam') not in (None, '') else '',
        'Notes': r.get('notes', ''), 'Question text source': q['source'],
        'done': bool(r),
    })
done = sum(r['done'] for r in rows)
print('rows', len(rows), 'analysed', done)
with open(f'{B}/data/final.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=[k for k in rows[0] if k != 'done'])
    w.writeheader()
    for r in rows:
        w.writerow({k: v for k, v in r.items() if k != 'done'})
json.dump(rows, open(f'{B}/data/final.json', 'w'), ensure_ascii=False)
# stats
by = defaultdict(Counter)
for r in rows:
    if not r['done']: continue
    by[r['Year']][r['Current-affairs link']] += 1
    by[r['Year']]['hindu:' + r['The Hindu status']] += 1
for y in sorted(by): print(y, dict(by[y]))
print(Counter(r['Subject'] for r in rows if r['done']))
