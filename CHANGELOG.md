# Changelog

Newest first. Dates are America/Chicago.

## 2026-12-18 (latest): TBD register catches up with the audit
- Looked for official links for the draft Dec 8 council minutes (City's Dec 16, 2026 special-meeting packet), the Nov 17 packet, the Bastrop ISD Nov 4 message and the county canvass of the Nov 3 VATRE. None could be found or opened on 2026-12-18, so no links were added.
- `reference/README.md` TBD register now lists each missing link as TBD, and no longer lists the Dec 8 outcome and the wastewater vote as unrecorded (both are recorded per the draft Dec 8 minutes).

## 2026-12-18 (later): align corridors and reference tables with the audit
- `corridors/` and `reference/` were drafted in parallel with the 2026-12-18 audit and still had pre-audit wording. Aligned them with the audited source files.
- Old Iron Bridge: cost removed (UNVERIFIED per `retail-and-openings.md`). "About 11 years" removed; it is no longer in the source file.
- Dec 8 council consent agenda: now shows 4-0 per draft Dec 8 minutes (wastewater R-2026-182; approval of the Nov 17 minutes). Nov 17 votes are still unconfirmed.
- Bastrop ISD VATRE: added the district's Nov 4 message (Prop A failed, 33.67% support). The county canvass is still not checked.
- Kung Fu Tea and the Bastropia data-center summary notes match the audit.

## 2026-12-18
- `corridors/`: added `corridor-guide.md` (buyer-facing), `corridors.json` (structured index) and `README.md`. Built only from facts already in this repo as of the 2026-12-08 snapshot. No new research and no re-checks. Re-check by 2027-01-08.
- `scripts/check_corridors.py`: checks that each corridor fact's numbers and URLs appear in its cited repo file.
- Gaps logged in `corridors/README.md`: no repo source places The Boring Company on FM 969; SH 71 East (TxDOT) and west-Bastrop SH 71 (EDC) are not reconciled; downtown coverage is thin.
- Added `reference/` with three derived tables, built only from facts already in this repo (no new research; facts stay as of the 2026-12-08 snapshot):
  - `bastrop-isd.md`: district basics, campuses tied to The Colony and Adelton, the 2026 VATRE, budget and tax bills.
  - `corridors.md`: SH 71 East segments, west-Bastrop SH 71 land use, Old Iron Bridge, SH 95 (TX-95), FM 969 / FM 1209.
  - `growth-milestones.md`: baseline figures, dated 2026 milestones, undated milestones, pointer to the watch list.
- Cells without a primary source are marked "TBD — needs primary source." `reference/README.md` lists every open TBD in one register.
- Navigation: quick-navigation table in `README.md`; `reference/` added to the `AGENTS.md` reading order and folder map and to `area-growth/README.md`.
- All 52 links in `reference/` already appear in `area-growth/` or `communities/`. No new citations were added.
- Audit of freshness, citations, links and structure. Facts were not re-verified unless noted.
- Old Iron Bridge: marked OPEN, with a ribbon cutting on Thu Dec 3, 2026 (`retail-and-openings.md`, `roads-and-infrastructure.md`, `timeline-2026.md`). The Statesman link is kept. The ribbon-cutting detail is maintainer-confirmed, and no city notice was found.
- `watch-list.md`: marked the Dec 8, 10 and 14 rows PASSED, outcome not verified. Added follow-ups for the Unlock MLS November report and for Kung Fu Tea.
- Builder snapshot: added a stale banner with a recheck-by date and listed the promo and ready dates that have passed. Fixed a stray slash and reworded a first-person line.
- `the-colony.md`: Winter Fest (Dec 11) marked as passed, and the inventory count now carries its date.
- CMA CSV: quoted the "Base price range, to-be-built" field so it matches the Markdown template.
- README and AGENTS: added the last-audit date.
- Primary-source follow-up (facts checked by the maintainer on 2026-12-18; exact URLs for the Dec 16 and Nov 17 packets, the BISD message and the news articles still need to be added):
  - Dec 8 consent agenda passed 4-0, per the draft Dec 8 minutes. It included the Nov 17 minutes and R-2026-182.
  - Ordinance 2026-50 draft: CUP in Industrial, not allowed in General Commercial, 55 dBA residential / 65 dBA other, cooling and water standards. The final Nov 17 vote is still unconfirmed.
  - Bastrop ISD Prop A failed with 33.67% support (district message, Nov 4). The county canvass was not checked.
  - Old Iron Bridge cost changed from $11.2M to "about $11M, per local news", marked UNVERIFIED.
  - TCEQ 185366 and the Dec 14 Commissioners Court outcome stay PENDING.
- Correction to the 2026-12-08 link-check note: 81 + 18 + 1 = 100, not 101. A recount on 2026-12-18 found 100 unique URLs.

## 2026-12-08
- Initial private draft of the hub, for the maintainer's review.
- `area-growth/`: added timeline-2026, employers, retail-and-openings, roads-and-infrastructure, schools, population-and-housing, data-centers-and-power and watch-list. Sources were retrieved between 2026-09 and 2026-12-08. Each item shows its own date.
- `communities/`: added The Colony, Adelton (KB Home) and a builder snapshot of public builder pages, checked 2026-12-08. Net-sales data intentionally excluded.
- `templates/`: added builder CMA survey template, research-brief template and sourcing rules.
- Link check: 81 of 101 links returned 200. 18 returned 403 to an automated fetch (BISD, Census, ABJ, Lost Pines Watch, CTRMA, Sitterle, Samsung). Those sites block bots; open them in a browser. One third-party listing (Jome, tag P7) returned 404.
