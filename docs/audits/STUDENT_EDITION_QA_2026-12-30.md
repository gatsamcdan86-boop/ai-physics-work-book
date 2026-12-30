# Student Edition — build and visual QA

**Date:** 2026-12-30  
**Deliverable:** `release/Mechanics_Masterwork_2027_Student_Edition.pdf`  
**Status:** Finished curated Student Edition; wider source-bank release audit remains open.

## Output inventory

| Check | Result |
|---|---:|
| PDF pages | 19 |
| Page geometry | A4 portrait on all pages |
| Problems | 40 (Q01–Q40) |
| Matching worked solutions | 40 |
| Chapters | 8 |
| File size in local preflight | 112,483 bytes |
| Local SHA-256 | `5f893982a8b9ae62983cabd647352f14a32916e89c019055cfe7c8c1e3a22085` |
| Problem IDs in extracted PDF text | 40 / 40 |
| Replacement/black-square characters in extracted text | 0 |
| Four-star ratings | None |

The GitHub Actions build uses the installed Lora regular/bold fonts for the prose. Its `BUILD_REPORT.json` records the final CI hash, font path and file size.

## Content architecture

1. Kinematics in one dimension — 6 problems.
2. Vectors, two-dimensional motion and relative velocity — 6 problems.
3. Newton's laws, friction and connected systems — 7 problems.
4. Circular motion and gravitation — 5 problems.
5. Work, energy and power — 5 problems.
6. Momentum, impulse and collisions — 6 problems.
7. Equilibrium, torque and rolling — 3 extension problems.
8. Oscillations and integrated mechanics challenges — 2 problems; Q39 is explicitly marked enrichment.

Difficulty distribution is 5 Basic (★), 5 Standard (★★), 27 Bagrut level (★★★), and 3 Extreme Challenge (★★★★★). Difficulty measures reasoning demand; it is not a quality score.

## Visual and technical checks

- All 19 pages were rendered at 180 DPI using the PDFium-based renderer and reviewed in page contact sheets.
- Full-size review included the cover/contents, motion and vector diagrams, the corrected incline-plus-hanging-mass system, the triangular force-time graph, beam/rolling/pulley diagrams, the integrated ramp-collision-spring diagram and the answer index.
- The river-velocity vector labels were repositioned to avoid overlap.
- The incline/pulley drawing was corrected so the hanging mass is visibly suspended rather than resting on the floor.
- Q30 now has the force-time triangle required by its statement.
- A4 page dimensions were verified with PDF metadata and by checking each rendered page; all 40 IDs are present in extracted text.
- Local preflight confirmed embedded Noto Serif and DejaVu Sans fallback fonts with no missing text glyphs. CI rebuilds with Lora installed. Mathematical expressions are inline academic text with Unicode symbol fallbacks; this ReportLab edition does not claim full Asana Math equation typesetting.

## Curriculum and provenance boundaries

The official Physics Supervisor Circular 2027/1 (16 August 2026), Annex 2, printed page 14, excludes the full Simple Harmonic Motion chapter from the 2027 written-exam focus. Q39 is marked enrichment, not core written-exam preparation. The source is recorded in the workbook front matter and `2027_CURRICULUM_VERIFICATION_STATUS.md`.

The complete positive 2027 subtopic list has not been certified by the circular alone. Volume II's equilibrium/torque/rolling questions are therefore labelled extension. This workbook uses original or substantially reconstructed problem statements and original schematics; it does not claim to reproduce authentic Bagrut questions verbatim.

## Wider project gates still open

The wider raw source bank has 142 preliminary candidate screens: 57 KEEP, 23 IMPROVE, 59 RECONSTRUCT / BLOCKED, and 3 REJECT. The 79 source-figure dependencies, all external source-solution comparisons, final permission/rights decisions, and complete positive-syllabus mapping are not closed by this Student Edition build. No statement in this QA file marks those wider audits complete.
