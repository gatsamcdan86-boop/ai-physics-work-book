# Mechanics Masterwork — editorial audit dashboard

**Last updated:** 2026-12-29  
**Status:** Handoff verified; 142/142 source candidates screened; one explicit 2027 exam-focus exclusion verified; no final release approval.

## Source-bank progress

| Source collection | Inventory | Screened | Remaining | Current status |
|---|---:|---:|---:|---|
| Human-authored mechanics bank | 142 | 142 | 0 | Batches 01–17 screened; source-solution and rights checks remain open |
| Figure-dependent candidates in that bank | 79 | — | — | Exact question mapping, source-figure recovery and permission-safe redraws required |
| Extra challenge candidates | 20 | 0 | 20 | Editorial notes received; full individual audit not yet started |
| Conceptual questions | 10 | 0 | 10 | Correction notes received; full review not yet started |
| Proposed 2024 Bagrut-style items | 6 | 6 numerical checks | 0 initial calculation checks | Topic-level mapping verified; all six are original practice, not official reproductions |
| Legacy consolidated archive | 283 pages | Partial intake | — | Not a final book; duplicates, answer correctness and diagram placements still require audit |

## Human-authored bank — current preliminary dispositions

| Disposition | Count |
|---|---:|
| KEEP candidates | 57 |
| IMPROVE | 23 |
| RECONSTRUCT / BLOCKED | 59 |
| REJECT | 3 |
| PENDING | 0 |
| **Total** | **142** |

KEEP is not final acceptance. Every retained candidate still needs rights review, original wording/adaptation, source-solution comparison, independent solution sign-off and curriculum classification.

## Audit batches

- Batch 01: FF-01–FF-09 and A-1–A-9 (18 candidates).
- Batch 02: B-1–B-9 (9 candidates).
- Batch 03: C-1–C-2, D-1–D-5 and E-1–E-3 (10 candidates).
- Batch 04: F-1–F-3 and G-1–G-3 (6 candidates).
- Batch 05: J-1–J-3 and K-1–K-5 (8 candidates).
- Batch 06: H-1–H-11 projectile-motion bank (11 candidates).
- Batch 07: I-1–I-6 uniform circular-motion bank (6 candidates).
- Batch 08: L-1–L-9 Newton's-laws bank (9 candidates).
- Batch 09: M-1–M-7 pulley systems (7 candidates; all blocked by missing topology diagrams).
- Batch 10: N-1–N-9 friction systems (9 candidates; all blocked by missing contact geometry/direction figures).
- Batch 11: O-1–O-7 circular dynamics (7 candidates; all blocked by missing string/rim geometry).
- Batch 12: P-1–P-6 rotation, rolling and torque (6 candidates; all blocked by missing pulley/belt/spool/incline geometry).
- Batch 13: Q-1–Q-7 work, energy and power (2 KEEP, 2 IMPROVE, 3 blocked).
- Batch 14: R-1–R-5 conservation of mechanical energy (1 KEEP, 3 blocked, 1 REJECT).
- Batch 15: S-1–S-8 systems of particles (5 KEEP, 2 IMPROVE, 1 blocked).
- Batch 16: T-1–T-11 momentum and impulse (6 KEEP, 1 IMPROVE, 4 blocked).
- Batch 17: U-1–U-5 static equilibrium (1 KEEP, 4 blocked).
- Total: 43 individually screened candidates.

Calculus-dependent exercises are held outside the confirmed Bagrut core until the current official curriculum and permitted mathematical methods are checked. In F-2, average speed is underdetermined unless the three-stage path is explicitly defined. Missing source graphs are marked blocked; no data are fabricated.

## 2027 curriculum evidence

- The official Physics Supervisor circular *חוזר מפמ״ר פיזיקה תשפ״ז/1* (16 August 2026), Annex 2, printed page 14, explicitly excludes the full Simple Harmonic Motion chapter from the 2027 written-exam focus.
- SHM is therefore enrichment, not 2027 Bagrut-core progression. The circular distinguishes broader research-project mastery from written-exam focus.
- This does not complete the positive 2027 scope matrix; detailed positive topic/subtopic limits still need certification. See `2027_CURRICULUM_VERIFICATION_STATUS.md`.

## Diagram progress

- Diagram package completion log: 91 tasks.
- Marked finished: 14 files (8 PNG, 6 SVG).
- Marked blocked: 77 tasks awaiting source figures.
- SVG assets have been rendered with Inkscape for visual inspection.
- None is automatically approved for a final problem: question-ID mapping, geometry/force/label checks, rights and A4 print-size legibility remain mandatory.

## Production blockers

1. Complete the positive 2027 topic/subtopic matrix and official-paper mapping; the SHM exclusion itself is now verified.
2. For projectile motion, recover/reconstruct blocked source figures, replace H-8 with a safe non-human abstract model or reject it, and verify the H-10 slope geometry.
3. Keep I-6 out of the practical question set; only a safe abstract circular-motion simulation may be reconstructed.
4. Recover the three missing Newton's-law diagrams for L-1, L-4 and L-8 or replace those prompts with fully specified vector data.
5. Recover or reconstruct all seven pulley-system diagrams (M-1–M-7); no generic machine diagram has been mapped to these questions.
6. Recover or reconstruct the nine friction-system diagrams (N-1–N-9), specifying all contact geometries and force directions.
7. Recover or reconstruct the seven circular-dynamics diagrams (O-1–O-7), specifying string supports, rim geometry and angular references.
8. Recover or reconstruct the six rotation/rolling figures (P-1–P-6), specifying effective radii, belt paths, incline angles and contact constraints.
9. Resolve the Q-3 quasi-static/dynamic wording and Q-5 height datum; recover the missing Q-4/Q-6/Q-7 figures.
10. Recover/reconstruct the R-1/R-3/R-4 geometry and reject R-5 unless a missing driving-energy mechanism is confirmed.
11. Clarify S-3's vertical support model and S-5's leak momentum flux; reconstruct S-2's missing incline geometry.
12. Recover T-6/T-9/T-10 collision geometry and T-11 force-time graph; define T-1's spring-contact model.
13. Recover or reconstruct the four static-equilibrium diagrams U-2–U-5; fully specify U-1's marginal-overhang convention.
2. Independently compare source solutions for every promising candidate and write complete worked solutions.
3. Resolve third-party wording and diagram permissions; the human-source material remains a candidate reference, not permission to republish.
4. Recover missing graphs and diagrams for blocked candidates.
5. Inspect every inherited page, question, equation and answer for duplicates, errors and missing assumptions.
6. Complete a unified typeset rebuild matching 471 Volume I. The automated build is a reproducible consolidated working edition, not the final redesign.
7. The reproducible 291-page working edition now builds successfully, all pages are normalized to A4, and each upload PDF is below 24.99 MiB. Final typesetting, font embedding verification and page-by-page visual QA remain open.

## Build and repository

Working branch: `workbook/2027-masterwork-rebuild`  
Draft PR: https://github.com/gatsamcdan86-boop/ai-physics-work-book/pull/1

Build workflow: `.github/workflows/rebuild-masterwork.yml`. It reads the immutable source files from `main`, verifies both handoff ZIPs, reassembles the source pages, generates the working edition, splits PDFs below 24.99 MiB, writes file checksums and commits generated files back to this branch.

Do not force-reset either main or the working branch. Keep the PR draft until all release gates pass.
