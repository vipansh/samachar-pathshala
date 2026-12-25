# Handover guide for AI agents and people continuing this project

You are continuing a UPSC preparation project for one user. Read this file first, then `skills/upsc-daily-one-pager/SKILL.md`.

## What the user wants, in their words

- Every day they send a newspaper PDF (usually The Hindu, Delhi). They want **one memorable page**, dated, that they can revise in a few minutes. They revise each page again on **day 4**.
- The recall test on each day's page must quiz the **4-day-old paper**, not that day's news.
- For stories that repeat over 3–4 or more days they want a **topic note** (HTML only, no PDF or Markdown copies) that merges 7–15 days of news into one revision page, written to the Prelims/Mains question pattern from the 15-year PYQ analysis.
- Everything should be written **as UPSC asks it**: the static mechanism behind the news, with the years similar questions were asked, not a plain summary. Charts from the paper may be added when they help; photos never.
- Everything is pushed to this GitHub repo so the site at `docs/` stays current and any future AI can pick the project up.

## Where things live

| Thing | Path |
|---|---|
| Daily page viewer | `docs/one-pager/index.html` (renders `ask` lines and `fig` images; do not change unless asked) |
| One file per day | `docs/one-pager/days/YYYY-MM-DD.json` (schema in the skill) |
| Day list, newest first | `docs/one-pager/days/index.json` |
| Figures cropped from the paper (charts only) | `docs/one-pager/figs/YYYY-MM-DD-<name>.png`, referenced by an item's `fig` |
| Old day PDFs (no longer produced) | `docs/one-pager/UPSC_one-pager_YYYY-MM-DD.pdf` |
| Topic notes | Markdown sources in `notes-src/*.md` (author's working copy); the site serves only `docs/notes/*.html`, built by `tools/build_note.py --all`; listed in `docs/notes/index.json`. No PDFs. |
| PYQ lookup | `tools/pyq_find.py <keywords>`: always check an answer you quote against the `ans` key it prints; finds past Prelims questions (2012–2026) on a topic, with subject and news link. Use it for every note and for the `ask` line of items |
| Topic tracker | `docs/notes/topics.json`: which stories appeared on which days, and which have a note |
| The procedure | `skills/upsc-daily-one-pager/SKILL.md` |
| PYQ evidence | `pyq-analysis/` (spreadsheet, JSON, scripts) |
| A Claude artifact copy of the site | https://claude.ai/artifact/YNaZSthBRsEe8uaULR7Xn8 (same files as `docs/one-pager/`; keep both in sync if you have access) |

## Rules that matter

1. **Only what the paper says.** Never invent news. Static background may be added only when you are certain it is correct; the user asked that outside facts be distinguishable from the paper's own lines.
2. **One screen page.** Budget 10–12 items, 7–9 quick facts, 5 recall questions, about 1,400–1,650 words including the `ask` lines. The user reads online; no daily PDF is needed any more. Keep print to 2 A4 pages at most (`tools/print_pdf.py`).
3. **Pick and write items by the PYQ pattern.** Every item carries `ask`: one line saying how Prelims would frame it (the static mechanism, with the years similar questions were asked, found with `tools/pyq_find.py`) and which Mains GS paper and question line it feeds. Skip party politics, crime, sport and lifestyle unless there is a testable fact. When the paper carries a chart or data graphic on the topic, crop it (`pdftoppm` + PIL) into `docs/one-pager/figs/` and attach it as `fig: {src, caption}` with the paper and date in the caption; photos are never used.
4. **Never delete old days.** Add, never remove.
5. **Day-4 recall:** `recall_from` is the date 3 days before the page's date. Read that file and write questions from it.
6. **Copyright:** do not store the newspaper PDFs here, and keep quotations short.
7. **Keep topic notes alive.** After each day's page, log today's topics in `docs/notes/topics.json`. Append new facts to an existing note's `## Updates (newest first)` block in `notes-src/` and rebuild. A story that has run 3–4 or more days in about a week gets its own note. Notes follow one template: the news in one line and why UPSC cares → **What UPSC would actually test** (the static mechanism: Articles, Acts, institutions, numbers) → **How UPSC has asked this (2012–2026)** (real PYQs from `pyq_find.py`, with answers and the pattern) → **Likely 2027 questions** (3–4 MCQs in UPSC's statement format, answers in `<details>`) → **Mains in a minute** (keywords, quotable lines, one answer frame) → Updates → Sources.
8. **Push after every change:** commit as `Day: DD Mon YYYY` or `Notes: <what changed>`. The GitHub Pages deploy takes about a minute.

## How the PYQ analysis was made (so you can trust or redo it)

- Questions: UPSC archive PDFs (OCR by column) for 2016–2026, cross-checked against Dalvoy's structured data; ForumIAS text for 2012–2015 (not on the UPSC site). 1,500 questions in `pyq-analysis/data/master.json`.
- Classification and article search were done by sub-agents following `pyq-analysis/scripts/AGENT_INSTRUCTIONS.md` and `PIB_INSTRUCTIONS.md`, searching DuckDuckGo for `www.thehindu.com` and `pib.gov.in` within the 18 months before each exam.
- Publish dates were read from page metadata (`hindu_date.py`, `pib_date.py`), never from the article text, and re-checked independently (`reverify.py`, `reverify_pib.py`: 0 problems).
- `build_xlsx.py` produces the spreadsheet with a "Verify links" tab so every claim can be checked by clicking.

## Open items

- A duplicate "Question text" tab remains in the Claude Sheets copy of the analysis; the user has not said whether to delete it.
