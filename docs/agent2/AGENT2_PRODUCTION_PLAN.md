# Agent 2 — independent full-typesetting rebuild

**Branch:** `agent2/lora-471-volume1-2-design`  
**Isolation:** all writes, builds and release assets stay on this branch. Agent 1's branch `agent-1/471-full-redesign` is read-only reference only. No merge, cherry-pick, push or update is made to Agent 1's branch.

## Non-negotiable design and build rules

- Do not stitch, append, crop or reuse pages from any old workbook PDF.
- Re-typeset every question, solution, contents page, section opening and diagram from manuscript source.
- Use Lora for all English prose and Asana Math for mathematics. Embed both in the PDF.
- A4 portrait. One consistent question style, one consistent solution style, fine horizontal separators, restrained margins and headers/footers.
- Keep diagrams short, small, thin, uniform and physically exact. Use original TikZ/vector drawings only; no missing source diagram is guessed.
- Each chapter starts with actual introductory questions and builds through Basic, Standard, Bagrut-style and selected Extreme difficulty.
- Difficulty labels are ★, ★★, ★★★ and ★★★★★ only.
- Every included question has a fully worked, independently checked solution immediately after that chapter's question set.
- Select only high-quality, non-duplicative candidates across the project sources. Use third-party problem banks as idea/provenance references; independently write the statement and diagram. Do not copy Schaum's wording, diagrams or page design.
- Label new examination-style questions as Bagrut-style; do not falsely claim official paper provenance.
- Keep simple harmonic motion in a separately labelled enrichment chapter, outside 2027 written-exam preparation.

## Selection policy

Agent 1's 142-candidate register and batch reviews are read-only audit evidence. A KEEP disposition is only a preliminary screen, not automatic inclusion. Candidate ideas are selected only after checking the actual counterpart statement, arithmetic, assumptions, unique learning value and source mapping. Any question with an unresolved geometry/diagram, contradictory data, mismatched source ID, incorrect answer check or unclear rights is reconstructed or excluded.

## Source set

1. The 142-candidate human-authored mechanics bank and Agent 1's audit register.
2. The rough-draft PDF and handoff archives, used as candidate inventories only.
3. Verified official curriculum/exam references; new questions are not labelled official unless exact provenance is confirmed.
4. Schaum's Outline for progression and problem-archetype inspiration only.
5. Conceptual questions and challenge prompts, independently rewritten where useful.
6. The 471 Volume I and Volume II PDFs as visual references only.

## Reproducible output

The XeLaTeX source in `book/agent2_tex/` is the sole source of truth for the student PDF. The build workflow checks out main and Agent 1's branch read-only, installs Lora and Asana Math, compiles the complete new PDF, renders every page for QA, verifies fonts/A4/no blank pages, and commits outputs only to this branch. No PDF page from a source or reference volume is inserted into the output.

## Current build status

- Agent 2 branch created from main.
- Agent 1 branch and candidate audit inspected read-only.
- Selected question candidates are being independently reconstructed and fully solved in the new manuscript.
- The initial content starts with one-dimensional kinematics; further chapters are in progress.
- Do not call any artifact final until the complete source, solutions, font embedding and full rendered-page checks pass.
