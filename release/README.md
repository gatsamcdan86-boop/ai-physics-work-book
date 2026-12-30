# Mechanics Masterwork — release files

## Curated Student Edition

**[Mechanics_Masterwork_2027_Student_Edition.pdf](Mechanics_Masterwork_2027_Student_Edition.pdf)**

- 19 A4 pages.
- 40 original or substantially reconstructed problems.
- 40 corresponding worked solutions.
- Eight chapters: one-dimensional kinematics; vectors, two-dimensional motion and relative velocity; Newton's laws, friction and connected systems; circular motion and gravitation; work, energy and power; momentum, impulse and collisions; equilibrium, torque and rolling (extension); oscillations enrichment and integrated challenges.
- Difficulty counts: 5 Basic (★), 5 Standard (★★), 27 Bagrut level (★★★), 3 Extreme Challenge (★★★★★).
- Every problem has a stable Q01–Q40 ID and a matching worked solution.
- A4 page geometry, embedded Lora prose fonts in the CI build, monochrome original diagrams, quick answer index and 2027 scope note.

The Student Edition is a finished curated workbook. It is not a certification that all 142 source-bank candidates have cleared source-solution, rights, diagram and final curriculum review.

## Reproducibility

- Build source archive: `../scripts/student_edition_source.zip`.
- The GitHub Actions workflow extracts the Python build script, installs ReportLab and PyMuPDF, installs Lora and Asana Math dependencies, builds the PDF, checks the page count and question/solution IDs, checks embedded Lora, and commits the outputs.
- Exact output hash and local build metadata are recorded in `BUILD_REPORT.json`.
- Individual deliverables remain under the repository's 24.99 MiB file limit.

## Existing archive edition

The four numbered `Mechanics_Masterwork_2027_PAGES_*.pdf` files and `Mechanics_Masterwork_142_Companion_Set.pdf` remain the legacy 291-page working archive/companion outputs. Their source-bank questions and inherited answer content are still subject to the separate audit documented in `../docs/audits/BUILD_AND_RELEASE_STATUS.md`.
