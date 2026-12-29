# Mechanics Masterwork — production repository

This repository is the working production workspace for the user's Mechanics Masterwork: a rigorous Israeli five-unit Physics mechanics workbook designed to build deep mechanics mastery, including clearly labelled advanced extensions.

## Current status

**Editorial intake and audit phase — NOT a final workbook.**

- Both two-part AI handoff ZIPs have been ingested and verified.
- The 283-page legacy archive has been reassembled for review.
- The 142-problem human-authored source bank is preserved in the handoff; 79 candidates have source-figure dependencies.
- The GitHub diagram package has been retrieved: 14 files are marked finished, while 77 of 91 diagram tasks remain blocked.
- Initial intake findings, the first 27 candidate reviews, curriculum status, and a live editorial dashboard are in `docs/audits/`.
- First 27 human-authored candidates: 11 KEEP candidates, 10 IMPROVE, 4 RECONSTRUCT/BLOCKED, 2 REJECT. None is final-approved.
- No candidate is automatically accepted, and no old answer key is considered audited.

## Locked editorial standard

- Quality and learning value over page count.
- Individual KEEP / IMPROVE / RECONSTRUCT / REJECT decisions for every candidate.
- Independently checked solutions for every retained question.
- Progressive learning: introductory foundations → standard practice → authentic Bagrut → selected extreme challenges.
- Only ★, ★★, ★★★ and ★★★★★ difficulty labels.
- Primary visual reference: `471_Masterwork_2027_Print_Edition.pdf`, A4 portrait, Lora prose and Asana Math, compact academic layout, small uniform diagrams and chapter-local solutions.
- Every major chapter is followed immediately by its own answers and worked solutions.
- Third-party text and diagrams require appropriate permission or genuinely original adaptation.

## Key documents

- `docs/production/LOCKED_MASTERWORK_BRIEF.md`
- `docs/audits/HANDOFF_INGESTION_AND_INITIAL_QA_2026-12-29.md`
- `audits/QUESTION_CURATION_REGISTER_TEMPLATE.csv`
- `scripts/validate_source_inventory.py`

## Release rule

Do not call any PDF final or print-ready until the content, solutions, diagrams, provenance, curriculum mapping, fonts, and every rendered page have passed the documented release gates.
