# Mechanics Masterwork — production repository

The repository contains two related deliverables: the finished curated Student Edition PDF and the continuing source-bank audit/reconstruction project.

## Student Edition

**[Open the 2027 Mechanics Masterwork Student Edition PDF](release/Mechanics_Masterwork_2027_Student_Edition.pdf)**

This is a self-contained 19-page A4 workbook with **40 original or substantially reconstructed problems and 40 matching worked solutions** across eight chapters. It includes introductory exercises, Bagrut-level mechanics modelling, selected advanced challenges, a coverage map, difficulty ratings, original monochrome diagrams and a quick answer index.

The questions are original student-facing formulations; this edition does not reproduce third-party source-bank wording or diagrams. It is a finished curated edition, not a claim that every item in the wider 142-candidate source bank has been approved.

## Production status and source audit

The project’s 142-candidate register has a preliminary screen for every ID. The latest preliminary disposition counts are:

- 57 KEEP candidates
- 23 IMPROVE candidates
- 59 RECONSTRUCT / BLOCKED candidates
- 3 REJECT candidates

These are preliminary editorial dispositions, not final approvals. The 79 figure-dependent records, source-solution comparisons, rights checks, and full positive 2027 subtopic certification remain separate gates. Do not treat the preliminary register as a full certification of all source questions.

## Start here

1. `docs/production/LOCKED_MASTERWORK_BRIEF.md` — controlling user requirements.
2. `docs/production/CHAPTER_ARCHITECTURE.md` — learning progression and chapter design.
3. `docs/audits/PRODUCTION_STATUS_2026-12-29.md` — source-bank inventory and wider project blockers.
4. `docs/audits/2027_CURRICULUM_VERIFICATION_STATUS.md` — official 2027 scope evidence.
5. `docs/audits/STUDENT_EDITION_QA_2026-12-30.md` — completed Student Edition build and visual QA.
6. `audits/QUESTION_CURATION_REGISTER.csv` — all 142 source IDs and preliminary dispositions.

## Repository map

- `book/`: editable companion problem manuscripts and solution templates.
- `audits/`: machine-readable candidate and diagram registers.
- `docs/production/`: design brief, chapter architecture, diagram requirements and references.
- `docs/audits/`: curriculum evidence, source audits, build and QA records.
- `assets/diagrams/source_quarantine/`: supplied figures held until exact mapping, physical checking and rights clearance.
- `source_materials/handoff/`: immutable handoff source records and extracted materials.
- `release/`: PDF deliverables and build manifests.
- `scripts/student_edition_source.zip`: compressed reproducible source for the curated Student Edition build. The workflow extracts it as `scripts/build_student_edition.py`.

## Build and visual standard

A push to `workbook/2027-masterwork-rebuild` runs `.github/workflows/rebuild-masterwork.yml`. It preserves the legacy archive build, then produces the curated Student Edition using the installed Lora prose fonts, embeds the font in the PDF, validates the page count/problem IDs and commits the resulting release files back to the production branch. The visual authority remains the 471 Math Masterwork Volume I: A4 portrait, restrained monochrome academic typography, thin separators, modest headers/footers and consistent diagrams.

## Curriculum boundary

The 2027 Physics Supervisor Circular 2027/1 explicitly excludes the Simple Harmonic Motion chapter from the 2027 written-exam focus (Annex 2, printed page 14). Q39 is therefore labelled enrichment. The circular does not certify every positive subtopic boundary; torque and rolling in Volume II are labelled extension.

## Release caution

The Student Edition PDF is complete as a curated workbook. The wider source-bank audit and complete positive-syllabus certification are still open; those outstanding tasks must not be described as completed.
