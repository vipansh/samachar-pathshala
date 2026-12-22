---
name: "upsc-daily-one-pager"
description: "Turn the day's newspaper (e.g. a The Hindu PDF) into a one-page UPSC revision sheet and add it to the user's 'UPSC daily one-pager' site. Use whenever the user sends a newspaper for revision."
---

# UPSC daily one-pager

The user is preparing for UPSC Civil Services. Every day they read a newspaper, usually The Hindu (Delhi edition), and send the PDF. From it, make ONE printable page of what matters for UPSC and add it to their site. They read the page again on day 4, three days after the paper's date.

The site is the artifact "UPSC daily one-pager", slug `fe0e996f-7e5c-4b04-9ff9-892313940f01`. Its files are:
- `index.html`: the viewer. Do not change it unless the user asks.
- `days/index.json`: an array of `{"date":"YYYY-MM-DD","paper":"..."}`, one per day.
- `days/YYYY-MM-DD.json`: one file per day (schema below).

## Steps

1. **Read the whole paper.** Read every page of the PDF, which is usually 20 to 26 pages, including the editorial, the Opinion page, the Text & Context explainers, Business, World and the Sunday or health supplements. The date comes from the masthead. Never invent news; only use what the paper says.

2. **Pick what matters, using the PYQ pattern.** An analysis of 15 years of Prelims GS-I papers (2012–2026) found:
   - About 33% of questions have a news hook, and about 40% from 2023 to 2026.
   - News-heavy subjects, in order: International Relations (about 70% of IR questions are news-linked), Science & Tech (about 56%), Environment (about 44%), Economy (about 40%), Polity (about 30%). History and Art & Culture almost never have one, so only include a culture item if it carries a hard, static fact.
   - UPSC turns news into a STATIC concept. It asks about the institution, law, article, publisher, location or mechanism behind the news, not the headline. For example, the JP Morgan bond index news became a question on how G-Secs work.
   - High-yield item types:
     - New laws and amendments, and SC rulings on constitutional points.
     - Government schemes and missions, and their parameters.
     - Reports and indices: always note WHO publishes them.
     - Treaties, groupings, summits and new members.
     - Species, protected areas, Ramsar and heritage sites in the news.
     - Space, defence and biotech milestones.
     - Places in the news, such as conflict zones and straits.
     - RBI and fiscal tools.
   - Topics that recur every year: President/Governor powers and ordinances, Parliament procedure, RBI tools (repo, CRR, SLR, OMO), Buddhism/Jainism, reports/indices. Topics rising lately: critical minerals, COP and carbon markets, new missions.
   - Timing: 43% of news-linked questions came from news 6 to 12 months before the exam, 31% from 12 to 18 months, and only 27% from the last 6 months. So every item should be written to stay useful a year later.
   - Skip party politics, crime, State-level squabbles, sports (except a world title or a first-ever), film, food and lifestyle, unless there is a hard static fact.
   - Mark `pri: "High"` for items that match a high-yield type and subject, and `"Med"` otherwise.

3. **Write each item.** Fields:
   - `sec`: one of IR, Polity, Economy, Environment, S&T, Society, Culture, Geography.
   - `title`: a short headline.
   - `news`: 1 to 2 sentences with the key numbers and names from the paper.
   - `static`: the UPSC-ready background, i.e. the Article or Section, year, Act, case, publisher, location and mechanism. Check every static fact; if you are not sure, leave it out. Add anything the paper does not state only if you are certain it is correct.
   - `hook`: a 3 to 10 word memory hook or mnemonic.

   Write in plain, clear English, with full sentences and no shorthand symbols.

4. **Fit it on ONE A4 page. This is required.** The budget is:
   - 10 to 12 items in `items`.
   - 7 to 9 one-line `quick` facts for smaller items.
   - 5 to 6 `recall` questions with short answers, in the style of Prelims. **The recall test does NOT test today's paper.** It tests the paper due for day-4 revision: the one dated 3 days before today. Read that day's JSON file, ask about its items and quick facts, avoid repeating its own recall questions, and set `"recall_from": "YYYY-MM-DD"` to its date. If that day has no file, use the oldest day the site has within the last 3 days. If the site has no earlier day at all, test today's static concepts and leave `recall_from` out.
   - A one-sentence `takeaway`.
   - About 1,050 to 1,150 words in total.

   Before publishing, count the words. If Chrome and Playwright are available in the workspace, also serve the folder locally, print `index.html#dYYYYMMDD` to an A4 PDF with print media, and check it is 1 page. If it is not, cut words, never the font size.

5. **Publish.**
   - Call `get_artifact` on the slug for `base_version`, and `list_files` for the current paths.
   - Write `days/YYYY-MM-DD.json` in the workspace.
   - Download nothing. Rebuild `days/index.json` as the existing entries plus the new one, sorted newest first. Re-create it from the dates you know, or read it with `read_file`.
   - Call `publish_files` with slug, base_version, mode "patch", and both files.
   - Never remove old days.
   - Export the day's PDF: serve the folder locally and print `index.html#dYYYYMMDD` to A4 with Chrome (`tools/print_pdf.py`). Send it to the user.

5b. **Push to GitHub.** The same content lives in the repo `vipansh/samachar-pathshala` (GitHub Pages serves `docs/`). After every day or note:
   - Clone or pull the repo (`add_repo` with push access first if it is not in the session).
   - Copy the day JSON and the updated `days/index.json` into `docs/one-pager/days/`, and the day PDF into `docs/one-pager/`.
   - Commit (`Day: DD Mon YYYY`) and push to `main`.

5c. **Topic notes: keep them alive.** Notes live in `docs/notes/` as Markdown (`<Name>.md`, the source of truth) and are listed in `docs/notes/index.json`; `python3 tools/build_note.py <file.md>` (or `--all`) regenerates the HTML and PDF. Every day, after the one-pager:
   - Open `docs/notes/topics.json`. Add today's date to every topic that appeared in today's paper (item or quick fact); add new recurring stories as topics.
   - For each topic that **has a note** and had new facts today, append a dated paragraph (newest first) inside the note's `## Updates (newest first)` block, then rebuild it. Keep it to the new facts: numbers, names, quotes under 15 words, and any correction to earlier figures.
   - For each topic **without a note** that has appeared on 4 or more days in about a week, create one (Markdown is fine; a PDF is generated anyway), add it to `index.json` with `md`, `html`, `pdf` and `tags`, and set `note` in `topics.json`.
   - Commit as `Note: <title>` or `Notes: updates DD Mon`.

5d. **Deep-dive notes on request.** If the user asks for a separate PDF on a big story, such as a trade deal or a summit, search the web for official texts, PIB and MEA releases, and good explainers. Write it as Markdown in `docs/notes/<Name>.md` using the existing notes as the template (the `.sub`, `.box`, `.cols`, `.kw`, `.upd`, `.src` divs are styled), then run `python3 tools/build_note.py docs/notes/<Name>.md` for the HTML and PDF. Include: basic facts and a timeline; key numbers in a table; what each side gains; a table of short quotable lines (under 15 words) with who said each; keywords for answers; significance, concerns and the way forward for Mains; static background; 5 Prelims-type questions; one Mains question with an answer outline; sources. Send the PDFs as attachments, add an entry to `docs/notes/index.json` (with `md`, `html`, `pdf`, `tags`), add the topic to `topics.json`, and push.

6. **Reply briefly.**
   - Give the 3 to 4 biggest takeaways in one short paragraph.
   - Say which past day is due for day-4 revision today (the paper dated 3 days ago).
   - Mention that the page prints on one A4 page from the browser.
   - Do not paste the whole page into chat.

## Day file schema

```json
{
  "date": "2026-12-18",
  "paper": "The Hindu, Delhi edition",
  "takeaway": "One sentence on the day's biggest UPSC stories.",
  "items": [
    {"sec": "IR", "pri": "High", "title": "...", "news": "...", "static": "...", "hook": "..."}
  ],
  "quick": ["One-line fact."],
  "recall_from": "2026-12-15",
  "recall": [{"q": "Question about the 15 Dec paper?", "a": "Short answer."}]
}
```

## Quality bar

- Every item answers the question "what would UPSC ask from this?"
- Prefer concrete, testable facts: numbers, years, Articles and Sections, publishers, locations, firsts.
- Do not repeat an item already covered in the last 7 days unless there is a genuinely new development. If you can, read the last few day files with `read_file` to check.
- If the paper is not The Hindu, or is a different edition, set `paper` to match.