# Mechanics Masterwork — editorial audit dashboard

**Last updated:** 2026-12-29  
**Status:** Intake verified; candidate audit active; no release approval.

## Source-bank progress

| Source collection | Inventory | Screened | Remaining | Current status |
|---|---:|---:|---:|---|
| Human-authored mechanics bank | 142 | 27 | 115 | Batch 01 and Batch 02 screened; source-solution/rights checks still open |
| Figure-dependent candidates in that bank | 79 | — | — | Must be mapped to original figures or reconstructed with permission-safe original diagrams |
| Extra challenge candidates | 20 | 0 | 20 | Editorial notes received; full individual audit not yet started |
| Conceptual questions | 10 | 0 | 10 | Correction notes received; full review not yet started |
| Proposed 2024 Bagrut-style items | 6 | 6 numerical checks | 0 initial calculation checks | Topic-level mapping verified; all six are original practice, not official reproductions |
| Legacy consolidated archive | 283 pages | Partial intake | — | Not a final book; counts and duplicate clusters still require audit |

## Human-authored bank — first 27 preliminary dispositions

| Disposition | Count |
|---|---:|
| KEEP as a content candidate | 11 |
| IMPROVE | 10 |
| RECONSTRUCT / BLOCKED | 4 |
| REJECT | 2 |
| **Total screened** | **27** |

**Important:** KEEP is not final acceptance. Every retained candidate still needs rights review, original wording/adaptation, source-solution comparison, independent solution sign-off and curriculum classification.

## Diagram progress

- Diagram package completion log: 91 tasks.
- Marked finished: 14 files (8 PNG, 6 SVG).
- Marked blocked: 77 tasks awaiting source figures.
- Inkscape renders the SVG files correctly; use it for the reference inspection pipeline.
- None of the 14 finished files is yet approved for a final question: question mapping, geometry/force/label checks, rights and A4 print-size legibility remain mandatory.

## Production blockers

1. 2027 Ministry scope matrix still needs final official-cycle verification.
2. Lora font binary is not present in the build environment; the reference PDF embeds Lora and Asana Math.
3. Source website requires prior written consent for reproducing/retransmitting its content. Do not publish exact wording or figures without clearance; create genuinely original problems/diagrams instead.
4. Recover missing graphs/figures for blocked candidates before reconstruction.
5. Compare source-solution PDFs against independent solutions; the current batch numerical checks use (g=10\,m/s^2), while the first source solution inspected (FF-01) uses (g=9.8\,m/s^2).

## Current branch

Working branch: `workbook/2027-masterwork-rebuild`  
Draft PR: https://github.com/gatsamcdan86-boop/ai-physics-work-book/pull/1

The PR remains a draft and is not merged into `main`. Keep all ongoing production work on the dedicated branch until the content and QA gates are met.
