# Corridors: index

Bastrop's growth, organized by corridor. **Facts as of 2026-12-08 (CT). Compiled 2026-12-18. Re-check by 2027-01-08.**

Built only from facts already in this repo. No new research went into these files. Each fact names the repo file it came from and that file's original source link.

| File | For | What it is |
|---|---|---|
| [`corridor-guide.md`](corridor-guide.md) | Buyers and sales pros | Plain-language comparison of the four corridors, with sources |
| [`corridors.json`](corridors.json) | AI assistants and tools | The same facts as structured data: status, as-of date, perishable flag, repo source file, source URL, source tier |
| [`../scripts/check_corridors.py`](../scripts/check_corridors.py) | Maintainers | Checks that every number and URL in both files appears in the cited repo source |

## Corridors covered
| id | Corridor | Main repo sources |
|---|---|---|
| `sh-71` | SH 71: TxDOT SH 71 East road program and the west-Bastrop retail stretch (kept separate) | `area-growth/roads-and-infrastructure.md`, `area-growth/retail-and-openings.md`, `area-growth/data-centers-and-power.md` |
| `fm-969-fm-1209` | FM 969 / FM 1209, SpaceX Starlink factory area | `area-growth/employers.md`, `area-growth/roads-and-infrastructure.md`, `area-growth/data-centers-and-power.md` |
| `downtown-old-iron-bridge` | Downtown Bastrop / Old Iron Bridge | `area-growth/retail-and-openings.md` |
| `bisd-tax-context` | Bastrop ISD and tax-rate context (applies to all corridors) | `area-growth/schools.md`, `communities/the-colony.md`, `communities/adelton-kb-home.md` |

## JSON fields
- `status`: one of the tags in `area-growth/README.md` (`OPEN`, `UNDER CONSTRUCTION`, `PLANNED / FILED`, `PROPOSED`), or `null` when the repo gives no tag or the item isn't a project. `status_note` explains any limit.
- `as_of`: the date of the fact or its source, as the repo gives it.
- `perishable`: `true` when the fact can change week to week (schedules, filings, statuses). Re-check it before you quote it.
- `source_file`: the repo file the fact was copied from. `source_url`: the original source that file cites.
- `source_tier`: `primary`, `approved_local`, `secondary` or `watchdog`, following `area-growth/README.md`.
- `figures`: the numbers in the claim, with unit and qualifier ("about", "more than") kept as the source wrote them.
- `held_back`: repo items tagged UNVERIFIED, listed without figures.
- `not_assigned_to_a_corridor`: sourced items whose corridor the repo doesn't state.

## Gaps found while building this
- **No file in this repo places The Boring Company on FM 969.** The corridor is named for SpaceX only until a source is added.
- **The two SH 71 "corridors" aren't reconciled.** TxDOT's "SH 71 East" program and Bastrop EDC's "west-Bastrop SH 71" retail stretch are different framings. The repo doesn't say how they overlap.
- **Downtown is thin:** one opening (the bridge) and one proposal. No downtown business openings are listed.
- **Several 2026-12-08 watch items have passed** (council minutes, wastewater vote, FM 969 signal). Their outcomes aren't in the repo yet.

## Check before you commit a change
```bash
python3 scripts/check_corridors.py
```
The check proves each figure appears in the cited file. It does not prove the figure is still true. Open the source link for that.
