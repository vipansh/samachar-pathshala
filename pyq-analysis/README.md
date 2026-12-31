# UPSC Prelims GS Paper I, 2012–2026: current-affairs analysis

Which Prelims questions came from the news, and where that news appeared in The Hindu and PIB, with publish dates verified from page metadata.

## Files

- `UPSC_Prelims_2012-2026_CurrentAffairs_Analysis.xlsx` — the deliverable. Tabs: *Method & how to verify*, *All questions* (with full question text and answer), *Verify links* (704 links, each with a Yes/No "inside the 18-month window" formula), *Summary by year*, *Subjects by year*.
- `questions_answers.csv` — year, question number, full question text, answer key, answer with option text.
- `data/master.json` — the 1,500 questions (year, n, text, answer, source).
- `data/final.json`, `data/final.csv` — one merged row per question with classification and Hindu fields.
- `data/exam_dates.json` — exam date per year. `data/strength.json` — link strength (Strong 273, Partial 151, Weak 27).
- `results/*.jsonl` — raw per-chunk classification rows from the agents (two chunks per year).
- `pib/*.jsonl` — PIB search rows.
- `scripts/` — parsers, date checkers, re-verification, and the spreadsheet builder. `AGENT_INSTRUCTIONS.md` and `PIB_INSTRUCTIONS.md` are the exact instructions the search agents followed.

## Method

1. **Classify** each question: subject (12 categories) and `ca_link` = Direct (about a news item), Triggered (static topic clearly in the news in the prior 18 months) or Static.
2. **Search** The Hindu (`www.thehindu.com` only) and PIB for the news behind Direct/Triggered questions, in the window exam date − 18 months to exam date − 1 day.
3. **Verify the date** from `article:published_time` / `datePublished` (Hindu) or "Posted On" (PIB) page metadata. Only a verified date inside the window counts as "Found".
4. **Re-verify** every found link with an independent script.

## Headline numbers

| | |
|---|---|
| Questions | 1,500 (100 per year × 15) |
| News-linked (Direct + Triggered) | 494 (33%); 220 Direct, 274 Triggered |
| The Hindu found, date verified | 453 (92% of linked) |
| PIB found | 231 (47% of linked; PIB 2012–13 archive not searchable) |
| Lead time (Hindu date to exam) | 0–3 months: 40 · 3–6: 80 · 6–12: 194 · 12–18: 139 |

By year the linked share ranges from 15% (2013) to 60% (2016); 2023–2026 sit at 37–40%.

Topics that appeared every year: RBI tools, President/Governor powers, Parliament procedure. Reports and indices: 14 of 15 years. Buddhism/Jainism: 15 of 15.

## Caveats

- The 92% is a look-back figure: how often an article was found for a question already known. It is not prediction accuracy.
- The search covered only the 18 months before each exam, so the data cannot show whether older news matters.
- 2025 answers follow UPSC's official key (corrected 31 Dec 2026). Other years were not checked against an official key.
- `data/final.json` was brought in line with the spreadsheet on 31 Dec 2026 (494 news-linked; it had said 426).

- 2012–2015 question text comes from ForumIAS, as those papers are not on upsc.gov.in; 2012 Q28 duplicates Q23 in the source.
- "Not found" means not found within the search budget, not proof of absence.
- PIB rows for 2012–13 are labelled "Not checked (old PIB archive not searchable)".

Note: the scripts were written for the original workspace and use absolute paths under `/home/claude/` (`data/`, `results/`, `pib/`, `out/`). Adjust those paths, or recreate that layout, before running them.
