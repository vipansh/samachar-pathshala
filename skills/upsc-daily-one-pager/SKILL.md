---
name: upsc-daily-one-pager
description: Turn the day's newspaper (a The Hindu PDF) into a one-page UPSC revision sheet of Prelims facts in points and Mains pointers with keywords, push it to the Samachar Pathshala GitHub site, and keep the PYQ-based topic notes updated. Use whenever the user sends a newspaper for revision.
---

# UPSC daily one-pager (Samachar Pathshala)

The user is preparing for UPSC Civil Services. Every day they read a newspaper, usually The Hindu, and send the PDF. From it, make ONE page of short notes in points and push it to the site. They read it online from the GitHub Pages link, and again on day 4 (three days after the paper's date). They do not want PDFs or Markdown copies, and they do not want "UPSC angle" lines or memory hooks on the page.

Site: https://vipansh.github.io/samachar-pathshala/one-pager/ · Repo: `vipansh/samachar-pathshala` (personal account, branch `main`; GitHub Pages serves `docs/`). Read the repo's `AGENTS.md` first. Files:
- `docs/one-pager/index.html`: the viewer (renders `prelims`, `mains`, `quick`, `recall`). Do not change it unless the user asks.
- `docs/one-pager/days/index.json`: `{"date","paper"}` per day, newest first.
- `docs/one-pager/days/YYYY-MM-DD.json`: one file per day (schema below).
- `docs/one-pager/figs/`: charts cropped from the paper (commit the image with the day).
- `notes-src/*.md`: topic-note sources; `docs/notes/*.html`: the served notes; `docs/notes/index.json` and `docs/notes/topics.json`.
- `tools/pyq_find.py <keywords>`: finds past Prelims questions (2012–2026). `tools/build_note.py`: Markdown to HTML. `tools/print_pdf.py`: print-length check.

## Setup (once per session)

Clone or pull the repo (`add_repo` with push access first if GitHub is not linked). Commit with `-c user.name=Claude -c user.email=claude@anthropic.com`; push with `git -c push.negotiate=true push origin main`. Pages redeploys within a minute; confirm with `curl https://vipansh.github.io/samachar-pathshala/one-pager/days/index.json | head`. The newspaper PDF is never committed (copyright).

## How to pick topics (the part that went wrong before)

The first nine pages picked articles by headline size and linked them to a subject. That gave 30% Polity items, while only 13% of the news-linked Prelims questions of 2022–26 were Polity. Pick by these rules instead.

1. **The named-thing test.** A Prelims item must be a *named thing* that a question can be written about, with facts that will still be true a year later: a scheme or mission, a body or regulator, an Act, Article or Bill, a report or index (with its publisher), a treaty, grouping or summit, an Interpol-type notice or standard, a place, pass, strait, river or port, a species or protected area, a technology, material, disease or scientific term, an economic term or instrument, an award or a first. The news event is only the reason it is in the paper. Title the item with the thing, not the headline ("Interpol Silver Notice", not "NCB secures notice against trafficker").
2. **Match the exam's subject mix.** News-linked questions, 2022–26: S&T 22%, Economy 17%, IR and places 17%, Environment 15%, Polity 13%, Geography 7%, others 9%. On a page of 10 Prelims items aim for about 2 S&T, 2 Economy, 2 IR or places, 1–2 Environment, 1–2 Polity, 1 Geography. If the page has more than 2 Polity items, cut.
3. **Read the small print.** UPSC's 2026 questions came from briefs: a BIS standard, a microprocessor (DHRUV64), Eri silk certification, a new tiger reserve, the Bharat Forecast System, the Interpol Silver Notice, Sagarmala 2.0, Vizhinjam. Scan every page: In Brief columns, Business briefs, World briefs, the Science page, News in Numbers, Parliament replies, PIB-type launches. A two-line brief that names a scheme, body or species outranks a front-page political story.
4. **Polity only on a constitutional peg.** Keep it when a specific Article, Schedule, constitutional body, Parliament procedure, new central Act or Supreme Court constitutional ruling is involved (Money Bill, Governor's assent, Speaker, delimitation, Art. 142). The item is that provision.
5. **Not Prelims items:** crime and police action, State politics, party statements, election campaigns, accidents, bilateral rows, op-ed arguments. If one of these is a live Mains issue (federalism, rule of law, neighbourhood, cyber security), put it under **Mains pointers**, at most 3–4 a day. Otherwise leave it out or give it one quick-fact line.
6. **Run `python3 tools/pyq_find.py <keywords>` for each candidate.** A hit in 2023–26 on the same thing (Sagarmala, Vizhinjam, Silver Notice, LLMs, coal gasification, rare earths) moves it to the top and marks it `top: true`. Use the hit to choose which facts to write. Do not print the PYQ years on the page.

## Steps

1. **Read the whole paper** with `Read` in page ranges of 10. The date and edition come from the masthead. Never invent news.

2. **List candidates page by page**, apply the rules above, and choose 9–11 Prelims items and 2–4 Mains pointers.

3. **Write each Prelims item in points:**
   - `sec`: IR, Polity, Economy, Environment, S&T, Society, Culture or Geography.
   - `top`: true for the 3–5 items most likely to be asked (they are shaded).
   - `title`: the named thing.
   - `why`: one short line on why it is in the news.
   - `pts`: 3–6 bullets, one fact each, at most about 25 words. What it is; who runs or publishes it; the parent law or ministry; where it is; key numbers and years; what it is often confused with. Wrap the key term of each bullet in `**double asterisks**`; the viewer highlights it. A fact that is not in the paper ends with "(background)" and is included only when you are certain of it.
   - `fig` (optional): `{"src":"figs/YYYY-MM-DD-name.png","caption":"… (The Hindu, DD Mon YYYY; data source)"}` for a chart or data graphic from the paper. Crop with `pdftoppm -f N -l N -r 110 -png` and PIL; never photos.

4. **Write each Mains pointer:** `gs` (GS-I to GS-IV), `title` (the issue), `why` (one line), `kw` (4–6 keywords and terms worth using in an answer), `pts` (3–5 bullets: data, a case or committee, the argument, the way forward).

5. **Quick facts and recall.** 7–9 one-line `quick` facts for smaller named things (persons, days, places, terms, numbers), with the key term in `**…**`. Exactly 10 `recall` questions. **The recall test does NOT test today's paper**: it tests the paper dated 3 days before (`recall_from`), because recalling a page on day 4 is what fixes it in memory. The viewer builds step 1 by itself: it lists every Prelims and Mains title of that day, and the user says what they remember before tapping to see the points. You write step 2, the 10 questions: read that day's JSON, ask one question on each `top` item and spread the rest over the other items and quick facts, so that nearly every item is touched. Ask for the fact a Prelims question would turn on (status, publisher, parent law, place, number, the thing it is confused with). Make 3 of the 10 'True or false:' statements with a UPSC-style trap, and start the answer with 'True.' or 'False.' and the correction. Answers are one line. Avoid that day's own recall questions and those used on the days between. If that day has no file, use the oldest day within the last 3 days; if none, test today's facts and leave `recall_from` out. One-sentence `takeaway` naming the day's top things. About 1,200–1,500 words in all; print must stay within 2 A4 pages (`python3 -m http.server 8765` in `docs/one-pager/`, then `python3 tools/print_pdf.py 'http://localhost:8765/index.html#dYYYYMMDD' /tmp/x.pdf; pdfinfo /tmp/x.pdf`).

6. **Publish the day.** Write `docs/one-pager/days/YYYY-MM-DD.json`, prepend the date to `days/index.json` (never remove old days), commit `Day: DD Mon YYYY` with any figure images, push, confirm the live index lists the day.

7. **Keep the topic notes alive.** After the one-pager:
   - In `docs/notes/topics.json` add today's date to every topic that appeared; add new recurring stories.
   - A topic **with a note** and new facts: append a dated paragraph at the top of `## Updates (newest first)` in `notes-src/<Name>.md`, then `python3 tools/build_note.py notes-src/<Name>.md`.
   - A topic **without a note** that has run 3–4 or more days in about a week: create `notes-src/<Name>.md` in the template below, build it, add `{date, title, html, tags}` to `docs/notes/index.json`, set `note` in `topics.json`.
   - Commit `Notes: <what changed>`, push.

8. **Deep-dive notes on request** (a trade deal, a summit): search the web for official texts, PIB and MEA releases and good explainers, then write the note in the same template.

9. **Reply briefly:** the top named things in one short paragraph, which day the recall covers, which notes were created or updated. Do not paste the page.

## Topic note template (Markdown in `notes-src/`, served as HTML; the `.sub .box .cols .kw .upd .pyq .mcq` divs are styled)

```
# <Title>
<div class="sub">In the news <dates> (<hooks>) · <one line on how it is organised></div>
<div class="box">**The news in one line:** … **Why UPSC cares:** <which PYQ years and in what form this concept was asked></div>
## 1. What UPSC would actually test        (the static mechanism as bullet facts)
## 2. How UPSC has asked this (2012–2026)  (<div class="pyq"> real questions from pyq_find.py, each with the answer and the trap; end with **Pattern:**)
## 3. Likely 2027 questions (practice)     (<div class="mcq"> 3–4 MCQs in UPSC statement format; answers in <details><summary>Answer</summary>…</details>)
## 4. Mains in a minute                    (<div class="box kw"> keywords; a 2–3 row table of quotable lines under 15 words; one answer frame)
## Updates (newest first)                  (<div class="upd"> **DD Mon YYYY.** …)
## Sources
```

## Day file schema

```json
{"date":"2026-12-26","paper":"The Hindu, Delhi edition","takeaway":"…","recall_from":"2026-12-23",
 "prelims":[{"sec":"IR","top":true,"title":"Interpol Silver Notice","why":"…","pts":["A **Silver Notice** traces assets …","…"],
             "fig":{"src":"figs/2026-12-26-x.png","caption":"…"}}],
 "mains":[{"gs":"GS-II","title":"…","why":"…","kw":["rule of law","due process"],"pts":["…"]}],
 "quick":["**Term**: one line."],"recall":[{"q":"…","a":"…"}]}
```

## Quality bar

- Every Prelims title is a named thing; every bullet is one fact a question could turn on.
- No "UPSC angle" lines, no hooks, no paragraphs. Points only, plain English.
- The subject mix is near the exam's mix; Polity is not more than 2 Prelims items.
- Briefs and inside pages were scanned, not only the front page and editorials.
- Do not repeat an item from the last 7 days unless there is a new development; a new development on a tracked topic goes into the item AND the note's updates.
- `paper` must match the edition on the masthead.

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

## Future questions (31 Dec 2026, the user's request: "FYQ, future year question")

- For each Prelims card you believe UPSC could ask from (usually the `top` ones, 4-7 a day, not every card), write one predicted question in the item's `fyq`: `{"s": [stem lines], "o": [4 options], "a": "B", "why": [one line per statement]}`. The card then shows a 'Future question' button; the answer appears only after an attempt.
- **Ask the fixed concept beside the news, not the news.** No question on a figure, date or name that only this week's paper would give. Test: could it be asked in 2027 or 2028 by someone who never saw this paper?
- **UPSC's form (measured on the 2024-26 papers).** 2026: 65 of 100 were 'choose the correct combination of statements', 20 direct, 11 pairs or matching, 3 Statement I/II, and stems averaged 67 words. So most should be 3-4 statements with 'only' combinations; mix in applied cases ('X says..., Y says...', 'other things remaining the same, which would lower...'), pairs and 'how many of the above'.
- **Traps UPSC uses:** one word swapped (Concurrent for State List), a true body with a wrong parent, 'automatically', 'necessarily', a practice stated as law, a cause and effect reversed. Every wrong statement must be plainly wrong and every right one plainly right; check anything doubtful on the web.
- It must not copy a past question, and must not be answerable just by reading the card's bold words. Spread the right answers evenly over (a) to (d).
- It is labelled 'Predicted, not a past question'. Never present it as real.
- 18-31 Dec have 55 of them. After Prelims 2027, score them with the pages.

## How questions are laid out (2 January 2027)

The user found a "Match List I with List II" question unreadable because everything ran in one paragraph. Every question is now drawn in blocks by `stem()` in `docs/one-pager/gloss.js`: intro, one line per statement, a table for pairs and rows, two lists side by side for matching, then the closing question in bold.

- In `fyq.s` write one array line per part: the intro, each statement starting `1. `, and the closing question last. Never put two statements in one line.
- For pairs write `1. X : Y` (or `X — Y — Z` for rows) and name the columns in the intro: `Consider the following pairs (Tribe : State):`.
- Match questions: `List I (heading)`, `A. ..`, `List II (heading)`, `1. ..`, each on its own line.
- In the notes' practice questions write `(1) ..` for statements and `(a) ..; (b) ..` for options; `tools/build_note.py` turns them into lists.
- Past questions come from `tools/build_pyq.py`. If one looks wrong, correct it in `pyq-analysis/data/stem_fixes.json` (stem), `option_fixes.json` (options) or `pair_heads.json` (column names), then rebuild. Do not edit `docs/pyq/*.json` by hand.
- After any change to the layout, draw all 1,500 questions with `python3 tools/check_questions.py` while `docs/` is served on port 8765.
