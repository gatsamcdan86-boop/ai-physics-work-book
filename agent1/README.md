# Agent 1 — Mechanics Masterwork (controlled working branch)

**Branch:** `agent-1/471-full-redesign`  
**Status:** active editorial reconstruction; **not release-ready**.

## Current working proof

The most recent available visual proof is a 31-page rendered WIP: Volume I (pages 1–24) and a separately opened Volume II (pages 25–31). Its cover reports 62 extended problem counterparts, 62 worked-solution entries, 14 introductory warm-ups, seven conceptual checkpoints, and 12 five-star challenges. This is a render snapshot, not a verified student PDF.

The editable TeX manuscript and the exact 31-page PDF were not present in the working session used for the 30 December update. The proof images are retained separately for QA. Do not relabel an older 28-page or 39-page build as this new WIP.

## Production standard

- Follow the 471 Mathematics Volume I exercise system for Part I and Volume II for the separate five-star section.
- A4 portrait; Lora text; Asana Math mathematics; fine, thin separators; consistent exercise IDs; clear chapter-local solutions; small, useful, physically correct diagrams.
- Use complete, multi-part, human-origin problem ideas as the preferred content backbone. Original generated items are gap-fill only.
- Difficulty symbols: ★, ★★, ★★★ and ★★★★★ only.
- Keep the complete SHM chapter outside the 2027 written-exam pathway and label it as optional enrichment.
- Keep a traceable source register. Preserve rejected and blocked source statements; do not delete the only copy.

## Source inventory and triage

See `docs/audits/CORPUS_INVENTORY_AND_SELECTION_POLICY.md`, `audits/SOURCE_POOL_REGISTER_2026-12-30.csv`, and `audits/QUESTION_CURATION_REGISTER.csv`. The legacy archive reports 829 prompts, but this is not a verified count of unique complete questions: it mixes problem stems, linked subparts, and overlapping banks. The earlier 899-distinct count is withdrawn.

The 142 human-authored source candidates have preliminary screening counts of 57 KEEP, 23 IMPROVE, 59 RECONSTRUCT/BLOCKED, and 3 REJECT. These are not final acceptance or rights clearance.

## Build status

The earlier GitHub Actions attempt failed during bootstrap reconstruction with `base64: invalid input`, before TeX installation or compilation. The corrupt partial bootstrap fragments have been removed. The build workflow is now a manual source-preflight gate and will compile only when the real editable manuscript and build script are committed directly.

No final PDF is currently published by this branch. The next release step is to restore the matching TeX source, compile the exact expanded edition, render all pages, and pass physics/solution/diagram/rights/curriculum checks.

Agent 2's branch and `main` remain untouched.
