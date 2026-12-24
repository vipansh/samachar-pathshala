---
name: "upsc-daily-one-pager"
description: "Turn the day's newspaper (a The Hindu PDF) into a one-page UPSC revision sheet written to the Prelims/Mains question pattern, push it to the Samachar Pathshala GitHub site, and keep the PYQ-based topic notes updated. Use whenever the user sends a newspaper for revision."
---

# UPSC daily one-pager (Samachar Pathshala)

The user is preparing for UPSC Civil Services. Every day they send a newspaper PDF, usually The Hindu. Make ONE screen page of what matters for UPSC, written the way UPSC will ask it, and push it to the site. They read it online from the GitHub Pages link, and again on day 4 (three days after the paper's date). They do not want PDFs or Markdown copies.

Site: https://vipansh.github.io/samachar-pathshala/one-pager/ · Repo: https://github.com/vipansh/samachar-pathshala (personal account, branch `main`). Read the repo's `AGENTS.md` first; it is the handover guide.

## Setup (once per session)

```
git clone https://github.com/vipansh/samachar-pathshala ~/remote-sp   # or add_repo first if GitHub is not linked
cd ~/remote-sp && pip list | grep -i playwright || pip install playwright --break-system-packages
```
The paper's PDF is never committed (copyright). Commit with `-c user.name=Claude -c user.email=claude@anthropic.com`, push with `git -c push.negotiate=true push origin main`. The Pages deploy takes about a minute; verify with `curl https://vipansh.github.io/samachar-pathshala/one-pager/days/index.json | head`.

## Steps

1. **Read the whole paper** with `Read` in page ranges of 10 (`pages: "1-10"`, `"11-20"`, …). The date and edition come from the masthead. Never invent news; use only what the paper says.

2. **Pick 10–12 items by the PYQ pattern** (15 years of Prelims GS-I, 2012–2026, in `pyq-analysis/`):
   - About 33% of questions have a news hook (40% in 2023–26). News-heavy subjects: IR (70% news-linked), S&T (56%), Environment (44%), Economy (40%), Polity (30%). History and Culture almost never.
   - UPSC turns news into a STATIC concept: the institution, Act, Article, publisher, location, species or mechanism behind the headline. The news only decides *which* mechanism is asked.
   - High-yield types: new laws, amendments and SC rulings on constitutional points; schemes and their parameters; reports and indices (always the publisher); treaties, groupings, summits, new members; species, protected areas, Ramsar and heritage sites; space, defence, biotech milestones; places in the news; RBI and fiscal tools; Parliament procedure.
   - Timing: 43% of news-linked questions came from news 6–12 months before the exam, 31% from 12–18 months, 27% from the last 6 months. Write every item to stay useful a year later.
   - Skip party politics, crime, sport, film and lifestyle unless there is a hard testable fact. Mark `pri: "High"` for high-yield types, else `"Med"`.
   - **Before writing, run `python3 tools/pyq_find.py <keywords>`** for each item's concept to see how UPSC has asked it; use the result in the `ask` line and in the `static` facts.

3. **Write each item** with these fields:
   - `sec`: IR, Polity, Economy, Environment, S&T, Society, Culture or Geography.
   - `title`: short headline.
   - `news`: 1–2 sentences with the paper's numbers and names.
   - `static`: the testable background: Article, Section, year, Act, case, publisher, location, mechanism. Only facts you are certain of.
   - `ask`: one line, two parts: "Prelims: <the statement-style angle UPSC would use, naming the years similar questions were asked>. Mains GS-x: <the question line>." Drop the Mains part if there is none.
   - `hook`: a 3–10 word memory line.
   - `fig` (optional): `{"src":"figs/YYYY-MM-DD-name.png","caption":"... (The Hindu, DD Mon YYYY; data source)"}`, only for a chart or data graphic from the paper. Crop it with `pdftoppm -f N -l N -r 110 -png` and PIL (PDF page numbers differ from printed ones) and save it in `docs/one-pager/figs/`. Never photos.
   Plain English, full sentences, no shorthand symbols.

4. **Fit the page.** 10–12 items, 7–9 one-line `quick` facts, exactly 5 `recall` questions, one-sentence `takeaway`; about 1,400–1,650 words in all. **The recall questions test the paper of 3 days before** (`recall_from`): read that day's JSON and write questions on its static facts; do not reuse questions from the days between. Check the print length stays within 2 A4 pages (`python3 tools/print_pdf.py 'http://localhost:8765/index.html#dYYYYMMDD' /tmp/x.pdf; pdfinfo /tmp/x.pdf`, with `python3 -m http.server 8765` running in `docs/one-pager/`).

5. **Publish the day.** Write `docs/one-pager/days/YYYY-MM-DD.json`, prepend the date to `docs/one-pager/days/index.json` (newest first, never remove old days), commit `Day: DD Mon YYYY`, push, confirm the index is live.

6. **Keep the topic notes alive.**
   - Log today's topics in `docs/notes/topics.json` (`{topic, days[], note}`).
   - A topic with a note and new facts: append a dated paragraph at the top of `## Updates (newest first)` in `notes-src/<Name>.md`, then `python3 tools/build_note.py notes-src/<Name>.md`.
   - A story on 3–4 or more days in about a week with no note: create `notes-src/<Name>.md` in the template below, build it, add `{date, title, html, tags}` to `docs/notes/index.json`.
   - Commit `Notes: <what changed>`, push.

7. **Reply briefly:** 3–4 takeaways in one paragraph, which day the recall covers, which notes were created or updated. Do not paste the page.

## Topic note template (Markdown in `notes-src/`, served as HTML)

```
# <Title>
<div class="sub">In the news <dates> (<hooks>) · <one line on how it is organised></div>
<div class="box">**The news in one line:** … **Why UPSC cares:** <which PYQ years and in what form this concept was asked></div>
## 1. What UPSC would actually test        (the static mechanism as bullet facts; cite PYQ years inline)
## 2. How UPSC has asked this (2012–2026)  (<div class="pyq"> real questions from pyq_find.py, each with the answer and the trap; end with **Pattern:**)
## 3. Likely 2027 questions (practice)     (<div class="mcq"> 3–4 MCQs in UPSC statement format; answers inside <details><summary>Answer</summary>…</details>)
## 4. Mains in a minute                    (<div class="box kw"> keywords; a 2–3 row table of quotable lines; one answer frame)
## Updates (newest first)                  (<div class="upd"> **DD Mon YYYY.** …)
## Sources
```

## Day file schema

```json
{"date":"2026-12-24","paper":"The Hindu, Kolkata edition","takeaway":"…","recall_from":"2026-12-21",
 "items":[{"sec":"Polity","pri":"High","title":"…","news":"…","static":"…","ask":"Prelims: … Mains GS-II: …","hook":"…",
           "fig":{"src":"figs/2026-12-24-x.png","caption":"…"}}],
 "quick":["…"],"recall":[{"q":"…","a":"…"}]}
```

## Quality bar

- Every item answers "what would UPSC ask from this?", and the `ask` line says it.
- Prefer concrete, testable facts: numbers, years, Articles, publishers, locations, firsts.
- Do not repeat an item from the last 7 days unless there is a new development; put the new development in the topic note instead.
- `paper` must match the edition on the masthead.
