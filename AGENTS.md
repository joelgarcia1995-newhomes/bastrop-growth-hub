# AGENTS.md: read this first

## What this repo is
A shared, public-source research hub on **how Bastrop, Texas and the surrounding Central Texas corridor are growing**, plus public facts on Bastrop master-planned communities. It is built for new-home sales professionals and the AI assistants that help them.

- **Maintainer:** Joel Garcia, Drees Homes onsite sales at The Colony (Bastrop, TX).
- **Purpose:** shared for collaboration between local new-home sales pros. Everything here comes from public sources.
- **Not here:** employer-internal data (sales numbers, pricing strategy, commission terms, contracts), buyer or lead information, or personal information. If you find any, tell the maintainer so it can be removed.
- **Snapshot date:** 2026-12-08 (America/Chicago). **Last audit:** 2026-12-18. Facts age. Check the "as of" date on every item. The builder snapshot is stale after its recheck-by date.

## Start here (reading order)
1. `README.md` for the human overview.
2. `templates/sourcing-rules.md` for the rules behind every claim in this repo.
3. `area-growth/README.md` for the growth index and status legend.
4. `area-growth/timeline-2026.md` for what was announced, built and opened, month by month.
5. `area-growth/employers.md`, `retail-and-openings.md`, `roads-and-infrastructure.md`, `schools.md`, `population-and-housing.md`, `data-centers-and-power.md`, `watch-list.md`.
6. `corridors/README.md`, then `corridor-guide.md` (buyer-facing) or `corridors.json` (structured) for a by-corridor view.
7. `reference/README.md` for quick-look tables (Bastrop ISD, corridors, milestones) and the TBD register. The tables are derived; the `area-growth/` and `communities/` files win on any conflict.
8. `communities/README.md`, then `the-colony.md`, `adelton-kb-home.md`, and the builder snapshot.
9. `templates/` when you need to build a CMA survey or a research brief.

## Folder map
| Folder | Contents |
|---|---|
| `area-growth/` | Employers, retail openings, roads, schools, population, data centers, timeline, watch list |
| `corridors/` | Buyer-facing corridor guide and JSON index, built only from facts in this repo |
| `communities/` | Public facts on The Colony, Adelton and the builders listed at The Colony |
| `reference/` | Derived reference tables: Bastrop ISD, SH 71 / Old Iron Bridge / SH 95 corridors, dated growth milestones, TBD register |
| `templates/` | Blank, generic workflows: builder CMA survey, research brief, sourcing rules |
| `scripts/` | `check_corridors.py`: checks that corridor numbers and links match repo sources |
| `CHANGELOG.md` | Dated entries. Newest first |

## How to use this repo
- **Cite sources.** Every fact in this repo has a link. Pass the link along when you repeat the fact.
- **Give dates.** Say "as of <date>" for anything that can change: inventory, incentives, prices, schedules.
- **Never invent numbers.** If it isn't in a file here or at its source link, say you don't know.
- **Mark unknowns.** Use "Not published" or "Unverified". Do not fill the gap with an estimate.
- **Planned is not open.** Keep "announced", "under construction" and "open" separate. Use the status tags in `area-growth/README.md`.
- **No promises.** Don't predict appreciation, drive times or job counts. Don't say SpaceX pays relocation or give a transfer count. No source here supports either.
- **Re-check before quoting to a buyer.** Builder pages, incentives and spec homes change weekly. Open the source link first.
- **TBD means no primary source yet.** A cell marked "TBD — needs primary source" has no primary backing in this repo. Repeat it as unknown, not as a fact.
- **Secondary sources are labeled.** Bastropia, Community Impact summaries and third-party listing sites are marked as secondary. Prefer the primary source when one is linked.

## Contributing
Open a pull request or issue. Include the source link and retrieval date for each fact. Do not add confidential, personal or lead data.
