# Handover guide for AI agents and people continuing this project

You are continuing a UPSC preparation project for one user. Read this file first, then `skills/upsc-daily-one-pager/SKILL.md`.

## What the user wants, in their words

- Every day they send a newspaper PDF (usually The Hindu, Delhi). They want **one memorable page**, dated, that they can revise in a few minutes. They revise each page again on **day 4**.
- The recall test on each day's page must quiz the **4-day-old paper**, not that day's news.
- For big stories (trade deals, summits) they want **separate PDFs** with the facts, keywords and quotable lines usable in Mains "model answers" and for Prelims.
- Everything is pushed to this GitHub repo so the site at `docs/` stays current and any future AI can pick the project up.

## Where things live

| Thing | Path |
|---|---|
| Daily page viewer | `docs/one-pager/index.html` (do not change unless asked) |
| One file per day | `docs/one-pager/days/YYYY-MM-DD.json` (schema in the skill) |
| Day list, newest first | `docs/one-pager/days/index.json` |
| Day PDFs | `docs/one-pager/UPSC_one-pager_YYYY-MM-DD.pdf` |
| Topic notes | `docs/notes/*.md` (source of truth), with generated `*.html` and `*.pdf`; listed in `docs/notes/index.json`; rebuild with `tools/build_note.py` |
| Topic tracker | `docs/notes/topics.json`: which stories appeared on which days, and which have a note |
| The procedure | `skills/upsc-daily-one-pager/SKILL.md` |
| PYQ evidence | `pyq-analysis/` (spreadsheet, JSON, scripts) |
| A Claude artifact copy of the site | https://claude.ai/artifact/YNaZSthBRsEe8uaULR7Xn8 (same files as `docs/one-pager/`; keep both in sync if you have access) |

## Rules that matter

1. **Only what the paper says.** Never invent news. Static background may be added only when you are certain it is correct; the user asked that outside facts be distinguishable from the paper's own lines.
2. **One A4 page, always.** Budget 10–12 items, 7–9 quick facts, 5–6 recall questions, about 1,050–1,150 words. Check with `tools/print_pdf.py` that the PDF is 1 page. Cut words, never shrink the font.
3. **Pick items by the PYQ pattern**, summarised in the skill: IR, S&T, Environment, Economy and Polity items with a hard static fact; skip party politics, crime, sport and lifestyle unless there is a testable fact.
4. **Never delete old days.** Add, never remove.
5. **Day-4 recall:** `recall_from` is the date 3 days before the page's date. Read that file and write questions from it.
6. **Copyright:** do not store the newspaper PDFs here, and keep quotations short.
7. **Keep topic notes alive.** After each day's page, log today's topics in `docs/notes/topics.json`. Append new facts to an existing note's `## Updates (newest first)` block and rebuild it. A story that has run 4 or more days in about a week gets its own note (Markdown is fine).
8. **Push after every change:** commit as `Day: DD Mon YYYY` or `Note: <title>`.

## How the PYQ analysis was made (so you can trust or redo it)

- Questions: UPSC archive PDFs (OCR by column) for 2016–2026, cross-checked against Dalvoy's structured data; ForumIAS text for 2012–2015 (not on the UPSC site). 1,500 questions in `pyq-analysis/data/master.json`.
- Classification and article search were done by sub-agents following `pyq-analysis/scripts/AGENT_INSTRUCTIONS.md` and `PIB_INSTRUCTIONS.md`, searching DuckDuckGo for `www.thehindu.com` and `pib.gov.in` within the 18 months before each exam.
- Publish dates were read from page metadata (`hindu_date.py`, `pib_date.py`), never from the article text, and re-checked independently (`reverify.py`, `reverify_pib.py`: 0 problems).
- `build_xlsx.py` produces the spreadsheet with a "Verify links" tab so every claim can be checked by clicking.

## Open items

- A duplicate "Question text" tab remains in the Claude Sheets copy of the analysis; the user has not said whether to delete it.
