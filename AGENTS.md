# Handover guide for AI agents and people continuing this project

You are continuing a UPSC preparation project for one user. Read this file first, then `skills/upsc-daily-one-pager/SKILL.md`.

## What the user wants, in their words

- Every day they send a newspaper PDF (usually The Hindu, Delhi). They want **one memorable page**, dated, that they can revise in a few minutes. They revise each page again on **day 4**.
- The recall test on each day's page must quiz the **4-day-old paper**, not that day's news.
- For stories that repeat over 3–4 or more days they want a **topic note** (HTML only, no PDF or Markdown copies) that merges 7–15 days of news into one revision page, written to the Prelims/Mains question pattern from the 15-year PYQ analysis.
- The daily page is **short notes in points**: Prelims facts about named things, and Mains pointers with keywords. They said (27 Dec 2026) that the earlier pages picked the wrong topics (articles linked to a subject, not things UPSC can ask) and that the 'UPSC angle' and 'hook' lines were not useful, so those are gone. Charts from the paper may be added when they help; photos never.
- Everything is pushed to this GitHub repo so the site at `docs/` stays current and any future AI can pick the project up.

## Where things live

| Thing | Path |
|---|---|
| Daily page viewer | `docs/one-pager/index.html` (renders `prelims`, `mains`, `quick`, `recall` and `fig` images; do not change unless asked) |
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
2. **One screen page.** Budget 9–11 Prelims items in points, 2–4 Mains pointers with keywords, 7–9 quick facts, 10 recall questions, about 1,200–1,500 words. The user reads online; no daily PDF. Keep print to 2 A4 pages at most (`tools/print_pdf.py`).
3. **Pick topics by the named-thing test, not by headline.** The full rules are in the skill under "How to pick topics". In short: a Prelims item is a named scheme, body, law, report, treaty, place, species, technology or term whose facts stay true a year later; match the exam's subject mix (news-linked questions 2022–26: S&T 22%, Economy 17%, IR 17%, Environment 15%, Polity 13%, Geography 7%); scan briefs and inside pages; crime, State politics, party statements and op-ed arguments are not Prelims items and go under Mains pointers only when they are a live Mains issue. Use `tools/pyq_find.py` to rank and to choose facts, but do not print PYQ years or 'UPSC angle' lines on the page. The pages for 18, 19, 21 and 25 Dec 2026 were only re-arranged into the new layout from their old content (the papers were not at hand), so they may still miss small items; 20, 22, 23, 24 and 26 Dec were re-picked from the papers. Re-pick the others when the user sends those papers again. When the paper has a chart on a chosen topic, crop it into `docs/one-pager/figs/`, commit the image, and attach it as `fig`.
4. **Never delete old days.** Add, never remove.
5. **Day-4 recall is the core of the method.** The user's principle: what is recalled on day 4 is remembered for months. `recall_from` is the date 3 days before the page's date. The viewer shows a 'Start here' block at the top: step 1 lists every title of that day for free recall (tap to see the points), step 2 shows the 10 questions you write from that file (3 of them true-or-false statements with a trap). Cover nearly every item.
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

## When to write a topic note (decided 28 Dec 2026)

The user does not want to be asked. When a story has run 3 or more days without a note, decide yourself:
- Run `tools/pyq_find.py` on the concept behind it. Write a note if the concept is a high-yield type (a law or scheme with parameters, a body, a constitutional safeguard, a treaty) or has past questions.
- If an existing note already covers the concept, add a section there and point the topic to it in `topics.json` (rat-hole mining went into the Chinakuri mine note).
- If there is no statutory or constitutional hook and no past question (coaching regulation, 28 Dec), write no note; keep it in the daily pages.
Then say in the reply what was decided and why.

## Pick by question form, not by subject (30 Dec 2026, after the user's second complaint)

The user said the pages still mapped articles to subjects. From 30 Dec the method is:

1. For each story ask: **which past question has this same form?** The 184 news-linked questions of 2022–26 (`pyq-analysis/data/final.json`, fields `News event` and `Topic`) show how UPSC converts news:
   - a **law or Bill** → the constitutional or Centre-State point under it (Model Prisons Act → prisons are a State subject, 2023; Meitei order → who declares an ST, 2024; mining ruling → minor minerals, 2019 and 2025)
   - a **report, index or guideline** → its publisher, method and numbers (WHO air quality limits, 2022; poverty index, 2026)
   - a **global body or scheme** → what it is and its parameters (SAF feedstocks, 2024; Montreal Convention, 2026)
   - a **government scheme** → Ministry, outlay, targets
   - a **place in the news** → what it borders or links (asked every year)
   - a **term in the news** → its definition (CBDC, NFT, LLM)
   - an **economic event** → the mechanism (G-Secs, RBI income, credit-deposit ratio)
   - a **defence or space system** → its type
   - **species, site, sport** (chess was asked in 2023 and 2025)
2. Run `tools/pyq_find.py` for each candidate. Keep an item only if the same concept or the same form was asked. Otherwise drop it or make it a quick fact.
3. Write the points that such a question tests, including the **trap** UPSC used (the false statement), not a summary of the article.
4. New optional fields on a Prelims item: `kind` (the question form, shown as the tag in place of the subject; `sec` now only sets the colour) and `pyq` (a short grey note such as "Asked: 2019, 2025" or "Same form: 2024").
5. Rank `top` by strength of the past-question match, not by how big the story is.
