# Production status — Mechanics Masterwork

**Status: active reconstruction / NOT a release.** This is the controlled record of verified progress.  
**Updated:** 2026-12-29

## Verified source inventory

| Input | Verified fact | Use |
|---|---|---|
| Human-authored mechanics bank | 142 unique source IDs; 79 figure-dependent records | Primary candidate pool; no automatic acceptance |
| Candidate audit | 142 of 142 individually screened across batches 01–17; 0 remain pending | Preliminary only; source-solution comparison, rights review and final approval remain open |
| Supplementary conceptual set | 10 prompts recovered | Requires individual scientific edits and solution checks |
| Extra challenge list | 20 candidates recovered | Separate advanced screen pending |
| Legacy consolidated archive | 283-page source archive reconstructed in the handoff; inherited archive describes 829 prompts | Legacy source material only; complete duplicate and correctness audit pending |
| Schaum's Outline | 7.9 MB reference PDF on main | Learning progression and problem archetype reference only; do not copy wording or diagrams |
| 471 Math Volume I reference | A4 portrait; Lora prose and Asana Math embedded | Visual design authority, not physics content source |
| Diagram ZIP | 431,758 bytes; 91 task records, 14 marked complete and 77 blocked | Quarantined until mapped, physically checked, print inspected and rights cleared |
| Handoff ZIPs | Both source archives committed on main; downloaded extraction artifact CRC-tested | Immutable source record; one self-referential manifest hash does not verify, other 77 entries do |

## Candidate audit progress

The live register is `audits/QUESTION_CURATION_REGISTER.csv`. It has 142 records and tracks source ID, topic, source-figure dependency, preliminary disposition, difficulty, provisional content score, curriculum status, source-solution comparison, rights and final approval.

Current preliminary dispositions:

| Preliminary disposition | Count |
|---|---:|
| KEEP candidates | 57 |
| IMPROVE | 23 |
| RECONSTRUCT / BLOCKED | 59 |
| REJECT | 3 |
| PENDING | 0 |
| **Total** | **142** |

A KEEP label means only that the problem is a promising content candidate after an initial screen. It is not final approval, rights permission, or evidence that its source solution has been compared. The first seventeen batch reports document all 142 initial checks. Four static-equilibrium candidates are blocked by missing board/roller/rope/beam diagrams; U-1 has a verified symbolic overhang condition. Four momentum/impulse candidates are blocked by missing collision geometry or a force-time graph; T-1 needs a defined spring-contact model. S-3 requires vertical-support clarification, S-5 requires an explicit outflow momentum assumption, and S-2 remains blocked by missing incline geometry. R-5 is rejected as physically inconsistent: a system released from rest on a horizontal surface has no specified source of horizontal energy to produce the stated 30 cm motion. Q-3 is flagged for a quasi-static/dynamic contradiction; Q-5 needs a defined height datum; Q-4/Q-6/Q-7 remain diagram-blocked. All six rotation/rolling/torque candidates are blocked because their pulley, belt, spool or incline geometries are contained in missing source figures. All seven circular-dynamics candidates are blocked because their string, support-point or rim geometry is only shown in missing source diagrams. All nine friction-system candidates are blocked because the missing figures define essential contact and direction geometry. All seven pulley-system candidates are blocked because their essential source topology diagrams are missing. Three Newton's-law candidates are blocked by missing source diagrams (L-1, L-4, L-8). I-6 is held for safety reconstruction; it will not retain practical tether-car operation or wheel-speed calculations. H-8 is held for safety reconstruction; H-1, H-3 and H-11 require missing source geometry. F-2's average-speed request is explicitly flagged as underdetermined unless the route is specified.

## Curriculum verification

The 2027 Physics Supervisor circular, *חוזר מפמ"ר פיזיקה תשפ"ז/1*, dated 16 August 2026, has been checked. Annex 2 explicitly excludes Chapter 6 — Simple Harmonic Motion, all sections, from the 2027 written-exam focus (printed page 14). SHM must therefore remain outside the 2027 Bagrut-core pathway and may be included only as labelled enrichment. The same circular distinguishes research-project mastery, for which the full course including SHM remains relevant.

This verifies one explicit exclusion; it does **not** certify the complete positive 2027 curriculum or every subtopic boundary. See `docs/audits/2027_CURRICULUM_VERIFICATION_STATUS.md`.

## Build and file status

- The repository contains a reproducible GitHub Actions rebuild workflow and a build script.
- The first recorded attempt failed before building because Ubuntu's runner did not provide the `fonts-lora` apt package.
- The workflow was corrected to obtain Lora from the Google Fonts OFL source, instantiate regular and bold styles, install Asana Math, and preserve the Lora OFL licence in `assets/fonts/Lora-OFL.txt`.
- A successful end-to-end build is verified (GitHub Actions run #38): 283 archive pages + 6-page front matter + 2-page corrections = 291 pages, normalized to A4. Four main-volume PDF parts are each below 24.99 MiB; the companion volume is a separate 21-page PDF. The run generated 142 topic-mapped editable problem files, a 142-row index, checksums and build manifest.

## What is not complete

- All 142 human-authored candidate IDs now have a preliminary disposition; no candidate has final approval.
- The 142 preliminary candidates still require comparison to source solutions, permissions/rights decisions, original wording, full independent worked solutions and final editorial approval.
- The 79 figure dependencies are not all mapped or approved; 77 source-figure tasks are blocked.
- The 10 conceptual prompts and 20 extreme challenge candidates are not fully audited.
- Legacy questions/answers have not all been checked for errors, missing data, duplicates or curriculum fit.
- Current positive 2027 curriculum scope, precise 036361 boundaries, official exam provenance and topic weighting are not fully certified.
- The build script currently creates a consolidated 291-page working edition and a 21-page answer-check companion; it is not yet a full uniform re-typeset manuscript and the companion compact key is not a complete set of worked solutions.
- The working PDFs have passed automated A4/file-size checks; no final PDF has passed page-by-page inspection, font-embedding checks, question-solution matching and mathematical sign-off.

## Next production sequence

1. Confirm successful build after the font-workflow repair; inspect manifest, split PDFs, sizes, A4 dimensions and font embedding.
2. Complete batch-by-batch review of all 142 source candidates, preserving every disposition and calculation trail.
3. Retrieve source solutions, compare independently, and prepare full worked solutions for retained/reconstructed candidates.
4. Audit the 20 challenge candidates and 10 conceptual prompts.
5. Finish the positive 2027 curriculum matrix and provenance map for authentic Bagrut materials.
6. Recover missing source graphs, create permission-safe original diagrams and map each diagram to a stable question ID.
7. Create the actual chapter manuscript with introductory exercises in every section and progressive difficulty.
8. Fully typeset all material in the 471 Volume I visual identity; render and inspect each page.
9. Issue a release only after zero critical content, solution, rights, curriculum and layout defects remain.

## Release rule

A successful compile, a high question count, a source archive or a draft PDF is not a quality certificate. Do not merge, tag or label a final release until every retained problem and solution is independently checked, all figures are rights-cleared and physically accurate, the 2027 exam scope is correctly represented, fonts are embedded, and every page has been visually inspected.
