# Samachar Pathshala

Daily newspaper revision for the UPSC Civil Services exam, built on an analysis of 15 years of Prelims papers.

**Site:** https://vipansh.github.io/samachar-pathshala/ (GitHub Pages, served from `docs/`)

## What is here

| Folder | What it holds |
|---|---|
| `docs/` | The website. `docs/one-pager/` is the daily one-page revision sheet (one JSON file per day plus the printable viewer). `docs/notes/` holds deeper topic notes as PDF and HTML. |
| `skills/upsc-daily-one-pager/` | The Claude skill that turns a newspaper PDF into a day's one-pager and pushes it here. Load it as a skill in Claude, or read it as a plain procedure. |
| `pyq-analysis/` | The 15-year study (Prelims GS Paper I, 2012–2026): every question classified by subject and news link, with the matching The Hindu and PIB articles and their verified publish dates. Includes the spreadsheet, raw data, and the scripts and agent instructions used to build it. |
| `tools/` | Small scripts: print a page to A4 PDF with headless Chrome; build a topic-note PDF. |
| `AGENTS.md` | A handover guide for any AI or person who continues this project. Start there. |

## The daily routine

1. The user reads The Hindu (Delhi edition) and sends the PDF.
2. Every page is read. 10–12 items are chosen using the PYQ pattern (what UPSC actually turns into questions), each written as *news → static concept → memory hook*, plus quick facts and a recall test.
3. The page must print on exactly one A4 sheet. It is added to `docs/one-pager/days/` and pushed.
4. **Day-4 revision:** each day's page carries a recall test on the paper from 3 days earlier (`recall_from`), so the user re-tests old news instead of the same day's.
5. Big stories get a separate 3–4 page topic note in `docs/notes/`.

## Key findings from the PYQ analysis

- 494 of 1,500 questions (33%) had a news hook; 37–40% in 2023–2026.
- A The Hindu article was found for 92% of linked questions, a PIB release for 47%. This is a look-back figure, not a measure of how well the daily pages predict questions.
- Most news-linked questions came from news 6–18 months before the exam (43% from 6–12 months, 31% from 12–18 months), so every item is written to stay useful a year later. The search covered only the 18 months before each exam.
- Share of questions that are news-linked, by subject (2022–26): International Relations 70%, Science & Tech 56%, Environment 44%, Economy 40%, Polity about 30%. History and Art & Culture almost never.
- UPSC asks about the institution, Act, Article, publisher, place or mechanism *behind* the news, not the headline.

See `pyq-analysis/README.md` for the method and how to verify every link.

## Running things locally

```bash
# preview the site
cd docs && python3 -m http.server 8765   # open http://localhost:8765/one-pager/#d20261220

# print a day to A4 PDF (needs Chrome + playwright)
python3 tools/print_pdf.py 'http://localhost:8765/one-pager/index.html#d20261220' one-pager_2026-12-20.pdf

# rebuild the analysis spreadsheet from the raw data
cd pyq-analysis && python3 scripts/build_xlsx.py
```

Newspaper PDFs are not stored in this repository (copyright); only the derived notes are.
