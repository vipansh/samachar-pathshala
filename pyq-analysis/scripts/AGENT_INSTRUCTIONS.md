# Task: classify UPSC Prelims GS-I questions and link them to The Hindu articles

You are handling ONE chunk of ~50 questions from one year's UPSC Civil Services Prelims GS Paper I.
Input: /home/claude/chunks/<CHUNK>.json (list of {year, n, text, answer, source, xcheck}).
Exam dates: /home/claude/data/exam_dates.json (YYYY-MM-DD per year).
Output: append one JSON object per line to /home/claude/results/<CHUNK>.jsonl — write each question's row AS SOON AS you finish it (so work survives if you run out of context). Before starting, read the output file if it exists and skip questions already done.

## Step 1 — for every question
- `subject`: exactly one of: Polity & Governance | Economy | Environment & Ecology | Geography | Ancient History | Medieval History | Modern History | Art & Culture | Science & Technology | International Relations | Agriculture | Miscellaneous
- `topic`: 2–6 word topic (e.g. "Payments banks", "Ramsar wetlands").
- `ca_link`: one of
  - `Direct` — the question is about a specific news item (new scheme/law/report/index, event, treaty, mission, place/species/person "in news", or says "in news"/"recently").
  - `Triggered` — a static-syllabus question whose topic was clearly in the news in the 18 months before the exam (you must be able to name the news event).
  - `Static` — no identifiable news hook. Do not force links; Static is a fine answer.
  - Calibration: across 2022–2026 papers, roughly 30–45% of questions had a real hook (Direct or Triggered). For each static-looking question, briefly ask yourself whether its specific subject (a species, place, law, institution, index, technology, organisation, treaty) was in the news in the 18 months before the exam; if you can name the event, it's Triggered. Searching with the year in the query (e.g. '... 2018') helps surface older Hindu articles.
- For Direct/Triggered: `news_event` (one line, what happened) and `event_date` (YYYY-MM or YYYY-MM-DD, best known).

## Step 2 — find The Hindu article (Direct/Triggered only)
Window: from (exam date − 18 months) to the day BEFORE the exam date.
1. Search with the cloud browser (mcp__remote-browser__browser_navigate) on DuckDuckGo HTML:
   `https://html.duckduckgo.com/html/?q=site%3Athehindu.com+<keywords>&df=<START>..<END>` (dates YYYY-MM-DD). If nothing relevant, retry once without `&df=...` and/or with different keywords. Result links contain the real URL in the `uddg=` parameter (URL-encoded) — decode it. Do NOT use Google (it shows a CAPTCHA). Never solve CAPTCHAs.
   Tips: use `site:www.thehindu.com` (not site:thehindu.com). For pre-2023 exams, KEEP the `&df=START..END` filter (without it DDG returns mostly recent articles) and put the year/month of the event in the query. lite.duckduckgo.com is shorter but may be blocked by permissions — if so use html.duckduckgo.com.
   Wait ~20 seconds between DuckDuckGo searches. If DuckDuckGo shows a CAPTCHA, do not solve it: wait 60–90 s and retry. Do NOT download The Hindu's /sitemap/archive/ files or crawl the site (its robots.txt disallows that), and don't switch to other search hosts via curl.
   You may also use WebSearch to understand the news event, but it rarely returns thehindu.com links.
2. Only www.thehindu.com articles count as "The Hindu" (sub-sections like /news/, /sci-tech/, /opinion/, /business/ are fine). frontline.thehindu.com, thehindubusinessline.com, epaper/learningcorner are NOT The Hindu newspaper — you may note them in `notes` but don't count them.
3. Verify the real publish date of each candidate from page metadata, NOT from the text:
   `python3 -I /home/claude/scripts/hindu_date.py URL1 URL2 ...` → prints title, published_meta, published_ld, modified.
   Use published_meta (or published_ld). An article qualifies only if: published date is inside the window AND the title/snippet is actually about the question's topic. Note: some old Hindu URLs show a 2016+ "modified" date — that's fine; judge by published date. If published date is missing ("Page Not Found"), it doesn't qualify.
4. Pick the best qualifying article (closest relevance; prefer the earliest clear coverage within the window). Budget: at most 3 searches per question; if still nothing, record status "Not found in The Hindu".

## Output row (one JSON object per line)
{"year":Y,"n":N,"subject":"...","topic":"...","ca_link":"Direct|Triggered|Static","news_event":"" ,"event_date":"",
 "hindu_status":"Found (date verified)|Not found in The Hindu|Found but outside window|N/A (static)",
 "hindu_title":"","hindu_url":"","hindu_published":"YYYY-MM-DD","days_before_exam":int or null,"notes":""}

- `days_before_exam` = exam date − hindu_published in days.
- If the only Hindu article you found is outside the window, status "Found but outside window" and still give url/date.
- Keep `notes` short (one sentence). Do not copy article text.

Work through all questions in the chunk. When done, reply with a 3-line summary: counts by ca_link and by hindu_status.
