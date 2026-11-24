# Grantline open data — EU grant deadlines and changelog

Open data extracted from the European Commission's **Funding & Tenders
Portal**, maintained with automated tools.

This repository contains two datasets, in `data/`:

- **`deadlines.csv` / `deadlines.json`** — scheduling facts for a set of
  Horizon Europe (EIC, Cluster 4/5/6) calls: official code, title,
  programme, deadline date, status (`Open` / `Forthcoming` / `Closed`) and
  the date each row was last checked against the official source. No
  eligibility, consortium or budget information — see `SCHEMA.md`.
- **`changes.csv` / `changes.json`** — a public changelog: every official
  correction or status change recorded for those same calls, with the
  change date (or detection date, see `SCHEMA.md`), the field that changed,
  and, for Work Programme corrections, the official text quoted verbatim.
  Same data behind **https://grantline.org/changes/**.

## Source

European Commission, [Funding & Tenders
Portal](https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/home)
— topic data read from its public `topicDetails` JSON endpoint
(`https://ec.europa.eu/info/funding-tenders/opportunities/data/topicDetails/`)
and from the portal's search API. Dates, statuses and quoted changelog text
are the Commission's own; nothing here is Grantline's interpretation.

## Update frequency

Checked weekly, after Grantline's own weekly scan of the portal. This
repository is not yet wired to that scan (manual export for now) — each
dataset's `generated_at` field states when it was last regenerated.

## Scope and limits

- Covers only the ~40 calls currently tracked by Grantline (EIC Accelerator,
  EIC STEP Scale Up, EIC Pathfinder, Horizon Europe Cluster 4/5/6, 2026-2027
  cycle). It is not a full export of the Funding & Tenders Portal.
- `deadlines.csv` carries scheduling facts only. It does not say who is
  eligible to apply, whether a consortium is required, or how calls compare
  to one another — that analysis is Grantline's paid digest, see below.
- `changes.csv` dates before `fetched_at` (see `changes.json`) are the
  Commission's own change date; dates after it are the Monday Grantline's
  weekly check detected the change, which can lag the real change by up to
  six days. See `SCHEMA.md`, column `date_precision`.
- This repository is maintained with automated tools, not reviewed line by
  line by a person before each update.

## Related

Grantline also publishes a paid digest — eligibility, consortium
requirements and a cross-call comparison for the same programmes — at
https://grantline.gumroad.com/l/fshsn. This repository does not require it
and is not an excerpt of it.

## Reuse and licence

Commission-owned content published on the Commission's websites is licensed
under
**Creative Commons Attribution 4.0 International (CC BY 4.0)**, per
Commission Decision 2011/833/EU and the EU's general legal notice
(https://european-union.europa.eu/legal-notice_en, verified 2026-11-20).
This repository's **data files** (`data/*.csv`, `data/*.json`) are
distributed under the same licence — see `LICENSE`. The **scripts**
(`scripts/*.py`) are original code, licensed under MIT — see
`LICENSE-CODE`.

When reusing the data, attribute the European Commission as the original
source and this repository as the compiler, and indicate any changes you
make (CC BY 4.0 requirement).
