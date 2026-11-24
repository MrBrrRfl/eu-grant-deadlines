# Schema

Both files in `data/` are generated together and share the same
`generated_at` value for a given export. Neither is hand-edited; see
`scripts/` and the main project's `scansione/export_dati_aperti.py`.

## `deadlines.csv` / `deadlines.json`

One row per call/topic tracked by Grantline (a single official code can
appear more than once when the Commission groups several sub-topics, e.g.
EIC Accelerator challenges, under one submission deadline).

| Column | Meaning |
|---|---|
| `code` | Official Commission identifier (e.g. `HORIZON-EIC-2026-ACCELERATOR-01`). |
| `title` | Short label for the call/topic. |
| `programme` | Programme or cluster name (e.g. `EIC Accelerator`, `Horizon Europe Cluster 5`). |
| `programme_slug` | Machine-readable version of `programme`. |
| `deadline_date` | ISO date (`YYYY-MM-DD`) of the relevant submission deadline. |
| `deadline_label` | Human-readable deadline text (may describe a multi-cut-off schedule). |
| `status` | `Open`, `Forthcoming` or `Closed`, as read from the portal. |
| `verified_on` | ISO date this row was last checked against the official source. |
| `source_url` | Official Funding & Tenders Portal (or EIC site) page for this call. |

Deliberately **not** included: budget, grant amount, who can apply, whether
a consortium is required, and any comparison between calls. That analysis
is the paid Grantline digest, not this dataset — see `README.md`.

## `changes.csv` / `changes.json`

One row per recorded change for a tracked call: either a status change
(`Open` → `Closed`, etc.) or an official Work Programme correction.

| Column | Meaning |
|---|---|
| `date` | ISO date of the change. See `date_precision`. |
| `date_precision` | `exact` — the Commission's own change date (`lastChangeDate`), from the one-time historical backfill. `detected_weekly` — the Monday Grantline's weekly check found the change; the real change may have happened any day in the preceding week. |
| `programme_code` | Official Commission identifier the change applies to. |
| `field` | Internal field that changed: `stato` (status) or `changelog_n` (a new Work Programme correction was published). |
| `field_label` | Human-readable version of `field` (`Status`, `Official Work Programme correction`). |
| `before` / `after` | Old/new value, only populated for status changes. |
| `changelog` | For `changelog_n` rows, the Commission's own correction text, quoted verbatim (may include words like "eligible" or "consortium" when that is what the official notice says — this file mirrors the source text, see `README.md`). Empty for status changes. |
| `source_url` | Official Funding & Tenders Portal page for this call. |

`row_count` and `generated_at` in the `.json` file describe the export
itself, not a field of the European Commission's data.
