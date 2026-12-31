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
| Daily page viewer | `docs/one-pager/index.html` (renders `prelims`, `mains`, `quick`, `recall`, `fig`, the 'Revise the full concept' panel from `more`, and loads `gloss.js` + `glossary.json` for tap-to-explain; do not change unless asked) |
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

1. **Only what the paper says for news.** Never invent news. The `why` line carries the news; `pts` and `more` carry fixed facts, added only when you are certain they are correct. Do not tag lines '(background)': the user found the tag useless (30 Dec 2026).
2. **One screen page.** Budget 9–11 Prelims items in points, 2–4 Mains pointers with keywords, 7–9 quick facts, 10 recall questions, about 1,200–1,500 words. The user reads online; no daily PDF. Keep print to 2 A4 pages at most (`tools/print_pdf.py`).
3. **Pick topics by the fresh-trigger test** in 'Current method' at the end of this file. The pages for 18, 19, 21 and 25 Dec 2026 were only re-arranged from old content; 20, 22-24 and 26-28 Dec follow older selection rules; 30 Dec is the first page on the current method. When the paper has a chart on a chosen topic, crop it into `docs/one-pager/figs/` and attach it as `fig`.
4. **Never delete old days.** Add, never remove.
5. **Day-4 recall is the core of the method.** The user's principle: what is recalled on day 4 is remembered for months. `recall_from` is the date 3 days before the page's date. The viewer shows a 'Start here' block at the top: step 1 lists every title of that day for free recall (tap to see the points), step 2 shows the 10 questions you write from that file (3 of them true-or-false statements with a trap). Cover nearly every item.
6. **Copyright:** do not store the newspaper PDFs here, and keep quotations short.
7. **Keep topic notes alive.** After each day's page, log today's topics in `docs/notes/topics.json`. Append new facts to an existing note's `## Updates (newest first)` block in `notes-src/` and rebuild. A story that has run 3–4 or more days in about a week gets its own note. Notes follow the template in 'Current method' at the end of this file.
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

## Current method for picking and writing (30 Dec 2026, evening). This replaces every earlier selection rule above.

The user's correction: "asked before" does not make a topic important now. A topic was asked in a given year because it was new in the news of that year; UPSC then asked a fixed fact next to it.

**What the data says** (`pyq-analysis/data/final.json`, 500 questions of 2022-26):
- About 62% are static, 19% 'triggered' (the question is on a fixed concept next to the news) and 18% 'direct' (the question is on the new named thing itself).
- Of the news-linked questions with a dated Hindu article, the lead time was: 0-3 months 8%, 3-6 months 20%, 6-12 months 41%, 12-18 months 31%. **The search only covered 18 months**, so this says nothing about older news.
- What the trigger was: something new or first (launch, new body, new site, new member) 24%; a law, policy or Cabinet approval 16%; a war, crisis or disaster 15%; a summit 11%; a report or index 9%; a court ruling 5%.
- A theme often returns from a different side: hydrogen was blended CNG (2019), uses (2023), fuel-cell emissions (2024), the national mission (2026). **But the same fact can repeat**: who makes the rules on minor minerals was asked in 2019 and again in 2025. (An earlier version of this file said no fact was asked twice. That was wrong.)

**Rules for the daily page**
1. **Fresh-trigger test.** Make a Prelims item only where today's paper has something new: a first, a launch, a law passed or amended, a notification, a new report or ruling, a crisis on the map. Routine statements, yearly reports with nothing new, and politics are a quick fact at most.
2. **Write both halves.** The new thing's own facts (name, Ministry, numbers, dates) and the fixed facts next to it (definition, body, Article, place, mechanism).
3. **Asked before is neither a reason to pick nor a reason to drop.** The fresh trigger decides. If the theme was asked, name the side in `pyq` ("Asked 2024: feedstocks"), write the other sides too, and keep the asked fact on the card when today's news touches that very fact.
4. **Rank `top`** by how new the trigger is and how large the fixed concept under it is, not by how often the theme was asked.
5. **Every line must be worth remembering.** No lines about the page itself, no '(background)' tags, no 'UPSC angle'. `why` starts with "New:" and says what changed.
6. **Three layers.** `pts`: 3-5 lines to memorise. Dotted words: abbreviations and Articles explained from `docs/one-pager/glossary.json` on hover or tap (`gloss.js`); add every new abbreviation, body or Article you use, with `f` (full form), `t` (text; "- " lines are bullets), optional `a` (aliases) and `n` (topic note file). `more`: the full concept for the side panel, as a list of lines ("## heading", "- bullet", paragraph) covering what it is, how it works, traps, and "For Mains" keywords.
7. Write "Article 341", not "Art. 341"; in "Articles 341 and 342" only the first number is linked, so repeat the word.
8. Item fields: `sec` (colour only), `kind` (the tag: Law, Places, Constitution, Global scheme...), `pyq`, `top`, `title`, `why`, `pts`, `more`.

**Topic notes** use these headings: 1. Facts to remember, 2. Past questions, 3. Practice questions, 4. For Mains answers, Updates, Sources. No 'Why UPSC cares' line, no line saying how the note is organised. `tools/build_note.py` adds `gloss.js` to every note.

**Past questions on tap (30 Dec 2026).** The user asked that the grey "Asked 2024" note open the real question with its options and answer. `tools/build_pyq.py` writes `docs/pyq/<year>.json` from `pyq-analysis/data/master.json`. On a Prelims item add `pyqs`: a list of `{"id": "2024-46", "why": "one line on why that answer is right"}`; the note then becomes a button. Read the question and its `ans` key before writing `why`. In topic notes, any text of the form "2024 Q46" becomes tappable by itself.

**State of the older pages (30 Dec 2026, night).** Every Prelims item on 18-28 Dec now has a `kind` tag, and 74 of the 101 items have `pyq` + `pyqs` (real past questions on the same or the neighbouring concept; no `why` lines yet). 27, 28 and 30 Dec also have `more` (full-concept panels); 18-26 Dec do not. None of 18-28 Dec was re-picked by the fresh-trigger test; their topics are as chosen earlier.

**29 Dec 2026 page** was added on 30 Dec from the user's `~/Desktop/news-paper` folder, on the current method (panels, `pyqs` with `why`, glossary). Glossary terms are not underlined inside item titles (h3), because the title row is a flex box and broke. Note decisions that day: 'Shipping and ports' reached 3 logged days but gets no note yet, since only 26 Dec had real news and Sagarmala and Vizhinjam were both asked in 2026; 'Coaching regulation' still gets none.

## Past-question links and checks (31 Dec 2026, after an outside audit)

- **Link test.** Add a `pyqs` link only when the question is on the same named thing or the same mechanism as the card. Read the whole question first. A keyword that appears only in a wrong option, or a question from the same broad field, is not a link. On 31 Dec, 39 loose links were removed (example: an exoplanet card linked to a question on cyberattacks).
- **Answerable test.** After reading the card and the `why` line, the reader must be able to answer the linked question. If the card lacks the fact, add it (the Interpol card listed two notices when the question needed four).
- **Five checks for every card:** what changed; the concept under it; the authority, mechanism or place; the false statement UPSC could write; the fact that defeats it.
- **Sources beyond The Hindu.** Of the 184 news-linked questions of 2022-26, 6 were found only in PIB, 4 of them in 2026. When a card is about a scheme, Bill or launch, check the PIB release or the Ministry's page for exact numbers.
- **Answer keys.** 2025 answers were corrected to UPSC's official key on 31 Dec (Q2, 3, 32, 64, 83, 97, Series A). Other years have not been checked against an official key; the 2026 provisional key is no longer on upsc.gov.in. Say so if an answer looks doubtful.
- **Not a prediction score.** "92%" in `pyq-analysis/` is how often a Hindu article was found after the exam for a question already known. It does not measure how well these pages predict questions.
- **Real test.** Each day page is fixed in git on its date. After Prelims 2027, score every question against pages published before the exam: answerable, helps eliminate, topic only, missed. Never edit old picks to improve the score; corrections of fact are fine.

## Attempt first (31 Dec 2026, the user's request)

- **Never show an answer before the reader has tried the question.** `gloss.js` shows the question with four options; the right option, the answer and the reason appear only after a choice or a tap on "I don't know. Show the answer". No scores are kept.
- **Every linked question needs a reason.** Put it in the item's `pyqs[].why`, and for any question named in a topic note add it to `docs/pyq/why.json` (`"2024-46": "..."`). Say why the right option is right and why each wrong statement is wrong. `tools/build_note.py` prints a warning when one is missing.
- **Do not leak the answer** in the `pyq` label or a topic label ("Asked 2019: foreign investors", not "participatory notes"). Topic labels that leak are replaced in `pyq-analysis/data/safe_topics.json`; old papers with lost statement numbers are fixed in `stem_fixes.json`. Run `tools/build_pyq.py` after changing either.
- **Topic notes:** in `<div class="pyq">` start each bullet with `**2024 Q81.**`. The page shows only the year, number and topic as a button; the text after it stays in the Markdown.
- **Practice questions and recall:** the answer stays closed until opened, and must include the reason, not only the letter.

## Log of decisions

- **31 Dec 2026 page.** New notes: 'Reservation in public jobs' (3 days, constitutional hook, asked in 2023) and 'US strikes on Cuba' (3 days, UN Charter). Mahanadi went into the Mekedatu note and the India-US trade deal into the Canada CEPA note (a table of all trade deals), because the US deal is not signed. The GI Amendment Bill has passed only the Rajya Sabha; the 30 Dec card was corrected. The Constitution (132nd Amendment) Bill became the 107th Amendment Act.
- Facts taken from outside the paper that day: bad-loan and capital ratios in the RBI report, CAFE-3 notification details, composition of the National Sports Tribunal and committees, and the Forest Rights Act ruling. Each was checked on the web.

## Future questions (31 Dec 2026, the user's request: "FYQ, future year question")

- For each Prelims card you believe UPSC could ask from (usually the `top` ones, 4-7 a day, not every card), write one predicted question in the item's `fyq`: `{"s": [stem lines], "o": [4 options], "a": "B", "why": [one line per statement]}`. The card then shows a 'Future question' button; the answer appears only after an attempt.
- **Ask the fixed concept beside the news, not the news.** No question on a figure, date or name that only this week's paper would give. Test: could it be asked in 2027 or 2028 by someone who never saw this paper?
- **UPSC's form (measured on the 2024-26 papers).** 2026: 65 of 100 were 'choose the correct combination of statements', 20 direct, 11 pairs or matching, 3 Statement I/II, and stems averaged 67 words. So most should be 3-4 statements with 'only' combinations; mix in applied cases ('X says..., Y says...', 'other things remaining the same, which would lower...'), pairs and 'how many of the above'.
- **Traps UPSC uses:** one word swapped (Concurrent for State List), a true body with a wrong parent, 'automatically', 'necessarily', a practice stated as law, a cause and effect reversed. Every wrong statement must be plainly wrong and every right one plainly right; check anything doubtful on the web.
- It must not copy a past question, and must not be answerable just by reading the card's bold words. Spread the right answers evenly over (a) to (d).
- It is labelled 'Predicted, not a past question'. Never present it as real.
- 18-31 Dec have 55 of them. After Prelims 2027, score them with the pages.
