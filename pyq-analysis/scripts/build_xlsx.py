import json, glob, re, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

B = '/home/claude'
master = json.load(open(f'{B}/data/master.json'))
dates = json.load(open(f'{B}/data/exam_dates.json'))
try: strength = json.load(open(f'{B}/data/strength.json'))
except Exception: strength = {}

def load(pattern):
    d = {}
    for f in sorted(glob.glob(pattern)):
        for ln in open(f):
            ln = ln.strip()
            if not ln: continue
            try: r = json.loads(ln)
            except Exception: continue
            d[(int(r['year']), int(r['n']))] = r
    return d
res = load(f'{B}/results/*.jsonl')
pib = load(f'{B}/pib/out*.jsonl')

def window_start(exam):
    e = dt.date.fromisoformat(exam)
    m = e.month - 18
    y = e.year + (m - 1) // 12
    m = (m - 1) % 12 + 1
    return dt.date(y, m, min(e.day, 28)).isoformat()

def qstart(t):
    t = re.sub(r'\s+', ' ', t).strip()
    return t[:200] + ('…' if len(t) > 200 else '')

def D(x):
    try: return dt.date.fromisoformat(str(x)[:10])
    except Exception: return x or None

rows = []
for q in master:
    k = (q['year'], q['n']); r = res.get(k, {}); p = pib.get(k, {})
    link = r.get('ca_link', '')
    hs = 'N/A (static)' if link == 'Static' else r.get('hindu_status', '')
    ps = 'N/A (static)' if link == 'Static' else (p.get('pib_status') or ('Not checked' if link else ''))
    pn = (p.get('pib_notes') or '')
    if ps == 'Not found in PIB' and ('UNSEARCHABLE' in pn or pn.lower().startswith('not searched')):
        ps = 'Not checked (old PIB archive not searchable)' if 'UNSEARCHABLE' in pn else 'Not checked'
    if hs == 'Not found in The Hindu' and 'search not completed' in (r.get('notes') or '').lower():
        hs = 'Not checked'
    st = strength.get(f"{q['year']}-{q['n']}", {}).get('strength', '') if hs.startswith('Found') else ''
    rows.append(dict(
        year=q['year'], n=q['n'], exam=dates[str(q['year'])], wstart=window_start(dates[str(q['year'])]),
        q=qstart(q['text']), subject=r.get('subject', ''), topic=r.get('topic', ''), link=link,
        event=r.get('news_event', ''), edate=r.get('event_date', ''),
        hs=hs, ht=r.get('hindu_title', '') or '', hu=r.get('hindu_url', '') or '', hp=r.get('hindu_published', '') or '',
        hd=r.get('days_before_exam', ''), strength=st,
        ps=ps, pt=p.get('pib_title', '') or '', pu=p.get('pib_url', '') or '', pp=p.get('pib_published', '') or '',
        pd=p.get('pib_days_before_exam', ''), pm=p.get('pib_ministry', '') or '',
        notes=' '.join(x for x in [r.get('notes', ''), p.get('pib_notes', '')] if x), src=q['source']))

wb = Workbook()
HDR = Font(bold=True, color='FFFFFF'); FILL = PatternFill('solid', fgColor='1F3A5F')
def header(ws, cols, widths):
    ws.append(cols)
    for i, c in enumerate(ws[1], 1):
        c.font = HDR; c.fill = FILL; c.alignment = Alignment(wrap_text=True, vertical='top')
        ws.column_dimensions[get_column_letter(i)].width = widths[i - 1]
    ws.freeze_panes = 'C2'
def link_cell(ws, row, col, url):
    if url:
        c = ws.cell(row=row, column=col, value=url); c.hyperlink = url; c.font = Font(color='0563C1', underline='single')

# 1. All questions
ws = wb.active; ws.title = 'All questions'
cols = ['Year', 'Q No.', 'Subject', 'Topic', 'Current-affairs link', 'News event', 'Event date',
        'The Hindu status', 'Hindu headline', 'Hindu link', 'Hindu published (page metadata)', 'Hindu days before exam', 'Hindu link strength',
        'PIB status', 'PIB release title', 'PIB link', 'PIB published (page)', 'PIB days before exam', 'PIB ministry',
        'Exam date', 'Window start (18 months before)', 'Question (start)', 'Notes', 'Question text source']
header(ws, cols, [7, 6, 18, 24, 12, 40, 11, 20, 40, 30, 14, 10, 10, 18, 40, 30, 14, 10, 22, 11, 12, 60, 50, 30])
for i, r in enumerate(rows, 2):
    ws.append([r['year'], r['n'], r['subject'], r['topic'], r['link'], r['event'], r['edate'], r['hs'], r['ht'], None, D(r['hp']),
               r['hd'] if r['hd'] not in (None, '') else None, r['strength'], r['ps'], r['pt'], None, D(r['pp']),
               r['pd'] if r['pd'] not in (None, '') else None, r['pm'], D(r['exam']), D(r['wstart']), r['q'], r['notes'], r['src']])
    link_cell(ws, i, 10, r['hu']); link_cell(ws, i, 16, r['pu'])
ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{len(rows)+1}"

# 2. Verify links
wv = wb.create_sheet('Verify links')
vcols = ['Year', 'Q No.', 'Topic', 'Source', 'Link (click to open)', 'Headline / title', 'Date we recorded', 'Window start', 'Exam date', 'Date inside window?', 'Your check (tick / note)']
header(wv, vcols, [7, 6, 26, 9, 40, 50, 14, 13, 11, 12, 22])
i = 2
for r in rows:
    for src, url, title, pdate in (('The Hindu', r['hu'], r['ht'], r['hp']), ('PIB', r['pu'], r['pt'], r['pp'])):
        if not url: continue
        wv.append([r['year'], r['n'], r['topic'], src, None, title, D(pdate), D(r['wstart']), D(r['exam']),
                   f'=IF(AND(G{i}>=H{i},G{i}<I{i}),"Yes","No")', ''])
        link_cell(wv, i, 5, url); i += 1
wv.auto_filter.ref = f"A1:K{i-1}"

# 3. Summary by year (formulas)
sm = wb.create_sheet('Summary by year')
scols = ['Year', 'Questions', 'Direct', 'Triggered', 'Static', 'News-linked %', 'Hindu found', 'Hindu found % of linked', 'PIB found', 'PIB found % of linked', 'Avg days Hindu before exam']
header(sm, scols, [8, 10, 9, 10, 9, 13, 12, 14, 10, 14, 14])
A = "'All questions'!"
for j, y in enumerate(range(2012, 2027), 2):
    sm.append([y, f'=COUNTIF({A}A:A,A{j})', f'=COUNTIFS({A}A:A,A{j},{A}E:E,"Direct")', f'=COUNTIFS({A}A:A,A{j},{A}E:E,"Triggered")',
               f'=COUNTIFS({A}A:A,A{j},{A}E:E,"Static")', f'=IFERROR((C{j}+D{j})/B{j},0)',
               f'=COUNTIFS({A}A:A,A{j},{A}H:H,"Found (date verified)")', f'=IFERROR(G{j}/(C{j}+D{j}),0)',
               f'=COUNTIFS({A}A:A,A{j},{A}N:N,"Found (date verified)")', f'=IFERROR(I{j}/(C{j}+D{j}),0)',
               f'=IFERROR(AVERAGEIFS({A}L:L,{A}A:A,A{j},{A}H:H,"Found (date verified)"),"")'])
    for col in ('F', 'H', 'J'): sm[f'{col}{j}'].number_format = '0%'
    sm[f'K{j}'].number_format = '0'
t = 17
sm.append(['Total', f'=SUM(B2:B16)', f'=SUM(C2:C16)', f'=SUM(D2:D16)', f'=SUM(E2:E16)', f'=(C{t}+D{t})/B{t}', f'=SUM(G2:G16)', f'=G{t}/(C{t}+D{t})', f'=SUM(I2:I16)', f'=I{t}/(C{t}+D{t})',
           f'=IFERROR(AVERAGEIFS({A}L:L,{A}H:H,"Found (date verified)"),"")'])
for col in ('F', 'H', 'J'): sm[f'{col}{t}'].number_format = '0%'
sm[f'K{t}'].number_format = '0'
for c in sm[t]: c.font = Font(bold=True)

# 4. Subjects by year
sb = wb.create_sheet('Subjects by year')
subjects = ['Polity & Governance', 'Economy', 'Environment & Ecology', 'Geography', 'Ancient History', 'Medieval History', 'Modern History',
            'Art & Culture', 'Science & Technology', 'International Relations', 'Agriculture', 'Miscellaneous']
header(sb, ['Subject'] + [str(y) for y in range(2012, 2027)] + ['Total', 'News-linked', 'News-linked %'], [24] + [7] * 15 + [8, 11, 12])
for j, s in enumerate(subjects, 2):
    row = [s]
    for k, y in enumerate(range(2012, 2027)):
        row.append(f'=COUNTIFS({A}C:C,$A{j},{A}A:A,{y})')
    row += [f'=SUM(B{j}:P{j})', f'=COUNTIFS({A}C:C,$A{j},{A}E:E,"Direct")+COUNTIFS({A}C:C,$A{j},{A}E:E,"Triggered")', f'=IFERROR(R{j}/Q{j},0)']
    sb.append(row); sb[f'S{j}'].number_format = '0%'

# 5. How to verify / method
mt = wb.create_sheet('Method & how to verify', 0)
lines = [
 ('UPSC Prelims GS Paper I, 2012–2026: subject mix and links to current events in The Hindu and PIB', True),
 ('', False),
 ('What is in this workbook', True),
 ('All questions — 1,500 rows (100 per year). Each has its subject, whether it is linked to current events, and the Hindu/PIB source with its verified publish date.', False),
 ('Verify links — one row per Hindu or PIB link. Click the link, check the date shown on the page, and use the last column to record your check. The "Date inside window?" column checks our recorded date against the window.', False),
 ('Summary by year and Subjects by year — live counts calculated from the All questions sheet.', False),
 ('', False),
 ('Definitions', True),
 ('Direct — the question is about a specific news item: a new scheme, law, report or index, an event, or a place, species or person in the news.', False),
 ('Triggered — a standard-syllabus question whose topic was clearly in the news in the 18 months before the exam.', False),
 ('Static — no identifiable news hook. Not searched in The Hindu or PIB.', False),
 ('Window — a source counts only if it was published between 18 months before the exam and the day before the exam.', False),
 ('', False),
 ('How the dates were verified', True),
 ('The Hindu: the publish date comes from the article page’s own metadata (article:published_time / datePublished), not from text in the story. Only www.thehindu.com counts. Frontline, BusinessLine and the e-paper are excluded.', False),
 ('PIB: the date comes from the release page’s own "Posted On" / release-date field on pib.gov.in.', False),
 ('Every Hindu date was re-checked independently at the end against the live page.', False),
 ('"Hindu link strength": Strong = the headline is about the question’s subject. Partial = a related event, or only part of the question. Weak = a passing mention.', False),
 ('', False),
 ('Sources and caveats', True),
 ('Question papers: 2016–2026 checked against the official UPSC PDFs (upsc.gov.in, OCR). UPSC does not host 2012–2015, so that text comes from ForumIAS (cross-checked with a second site). 2012 Q39 is approximate, and 2012 Q28 duplicates Q23 in the source.', False),
 ('The links were found through search engines (DuckDuckGo). "Not found" means not found in two or three targeted searches, not proven absent from the paper. Judging whether a question counts as current affairs involves some judgment, so read the Notes column.', False),
 ('PIB: search engines index very few PIB releases from before about 2019. The 2012–13 windows could not be searched at all ("Not checked"), and 2014–2019 coverage is patchy, so "Not found in PIB" for those years is weak evidence. Foreign events and court rulings usually have no PIB release.', False),
 ('Built on 18 Dec 2026.', False),
]
mt.column_dimensions['A'].width = 140
for txt, bold in lines:
    mt.append([txt]); c = mt.cell(row=mt.max_row, column=1); c.alignment = Alignment(wrap_text=True)
    if bold: c.font = Font(bold=True, size=12)
for wsx,cols_ in ((ws,('K','Q','T','U')),(wv,('G','H','I'))):
    for col in cols_:
        for c in wsx[col][1:]: c.number_format='yyyy-mm-dd'
wb.save(f'{B}/out/UPSC_Prelims_2012-2026_CurrentAffairs_Analysis.xlsx')
print('saved', len(rows), 'rows; verify rows', i - 2)
