# Task: find the PIB (Press Information Bureau) release for news-linked UPSC questions

Input: /home/claude/pib/work<K>.json — list of {year, n, topic, news_event, event_date, hindu_title} (all questions already judged to have a current-affairs hook).
Exam dates: /home/claude/data/exam_dates.json. Window: (exam date − 18 months) to the day before the exam.
Output: append one JSON line per question to /home/claude/pib/out<K>.jsonl AS SOON AS each is done. Before starting, read the output file if it exists and skip (year,n) pairs already there.

For each question:
1. Search DuckDuckGo in the cloud browser (mcp__remote-browser__browser_navigate):
   `https://html.duckduckgo.com/html/?q=site%3Apib.gov.in+<keywords+year>&df=<START>..<END>`
   Use the official name of the scheme/report/event (PIB headlines use government phrasing, e.g. "Cabinet approves ...", "PM launches ..."). If nothing, one retry without &df or with other keywords. Max 2 searches per question. Result URLs are in the `uddg=` parameter.
   Accept pib.gov.in (PressReleasePage.aspx?PRID=..., PressReleaseIframePage.aspx?PRID=..., newsite/PrintRelease.aspx?relid=..., newsite/erelease...). Many international/academic topics (foreign conflicts, a physics discovery) have no PIB release — that's an acceptable "Not found in PIB".
2. Verify the date from the page itself: `python3 -I /home/claude/scripts/pib_date.py URL1 URL2 ...` → title, published (YYYY-MM-DD), ministry. Only counts if published is inside the window and the title is about the topic. If the page is Hindi, try the same PRID URL — the title may be Hindi; that's fine, note it.
3. Space searches ~25 s apart. If DuckDuckGo shows a CAPTCHA or an error page, do NOT solve it: wait 90–300 s and retry. Don't use other search hosts via curl, don't crawl PIB listings or sitemaps, don't log in, don't download files.

Output row:
{"year":Y,"n":N,"pib_status":"Found (date verified)|Not found in PIB|Found but outside window","pib_title":"","pib_url":"","pib_published":"YYYY-MM-DD","pib_ministry":"","pib_days_before_exam":int or null,"pib_notes":"one short sentence"}

When finished, reply with counts by pib_status.
