# Mechanics Masterwork — 2027 project repository

This repository contains the source archives, review registers, visual references, and isolated Agent 1 / Agent 2 workstreams for the Israeli five-unit Physics Mechanics Masterwork.

## Current verified branch states — 30 December 2026

| Branch | Current state |
|---|---|
| `main` | Immutable source snapshot and source-corpus extraction; unchanged by the latest Agent 1 commit. |
| `agent-1/471-full-redesign` | Editorial audit and expanded 31-page rendered WIP review synced. **Not release-ready; the matching PDF/TeX source must be restored before a reproducible rebuild.** |
| `agent2/lora-471-volume1-2-design` | Separate Agent 2 18-page, 60-question working edition; kept isolated and read-only by Agent 1. |
| `workbook/2027-masterwork-rebuild` | Legacy 291-page working edition pipeline; not a final student workbook. |

Latest Agent 1 sync commit: `6e42c4f2e12d33f637af7c1f04118801c3251117`.

## Start here for Agent 1

1. `agent1/PROGRESS_2026-12-30.md` — exact work synced in the latest update.
2. `agent1/QA_REPORT.md` — current release gate and visual observations. This supersedes old 28-page QA claims.
3. `docs/audits/CORPUS_INVENTORY_AND_SELECTION_POLICY.md` — how to count and curate the source corpus.
4. `audits/SOURCE_POOL_REGISTER_2026-12-30.csv` — pool-by-pool provenance and relationships.
5. `docs/audits/LATEST_WIP_RENDER_REVIEW_2026-12-30.md` — inspection of the 31-page WIP render.
6. `triage/rejected_or_blocked/README.md` — rejected/blocked candidates are retained and traceable.
7. `audits/QUESTION_CURATION_REGISTER.csv` and `docs/audits/BATCH_01_*_REVIEW.md` through `BATCH_17_*_REVIEW.md` — 142-item human-authored candidate screen.

## Corpus counting policy

The 283-page legacy PDF reports 829 prompts, but that is a mixed prompt count, not a certified count of unique complete problems. It includes full stems, linked subparts, overlapping companion sets, and optional/advanced collections. Do not sum bank sizes or call every linked task a separate full question. The earlier unsupported claim of 899 distinct candidate records is withdrawn.

The 142-item human-authored bank has preliminary screening outcomes: 57 KEEP candidates, 23 IMPROVE, 59 RECONSTRUCT/BLOCKED, and 3 REJECT. These are not final acceptance, rights clearance, or source-solution sign-off.

## Editorial and production rules

- Prefer substantial, well-posed, multi-part human-origin problem ideas over short numerical substitution drills.
- Independently author/reconstruct student-facing statements and solutions; do not republish protected wording or figures without permission.
- Preserve every rejected or blocked source in the source archive with an explicit disposition and reason.
- Require complete assumptions, source mapping, duplicate review, independently derived solutions, units/sign/dimensional checks, curriculum classification, rights review, and diagram verification before inclusion.
- 471 Math Volume I controls the main-volume design; 471 Volume II controls the separate five-star section. Use A4 portrait, Lora, Asana Math, restrained typography, thin separators, consistent numbering, and small physically accurate diagrams.
- Difficulty symbols: ★, ★★, ★★★, ★★★★★ only.
- The full Simple Harmonic Motion chapter is outside the 2027 written-exam focus and must remain clearly labelled optional enrichment.

## Build status

The previous Agent 1 Actions run failed before TeX compilation because a partial base64 bootstrap bundle was invalid (`base64: invalid input`). Those incomplete fragments have been removed. The Agent 1 workflow is now a manual source-preflight gate; it will compile only when the actual editable manuscript and build script are committed directly under `agent1/`.

**No current Agent 1 student PDF is being claimed as finished.** Contact sheets are QA evidence, not a substitute for the actual PDF and matching editable source.

## Branch isolation

Agent 1 changes are restricted to `agent-1/471-full-redesign`. Do not reset, merge, cherry-pick, or update `main` or Agent 2's branch as part of Agent 1 production. Keep draft status until the full content, diagrams, solutions, curriculum mapping, rights, fonts, and rendered pages pass the release gates.
