# Agent 1 — 471-style Mechanics Masterwork

This is Agent 1's independent redesign of the mechanics workbook. It is isolated on branch agent-1/471-full-redesign and does not modify main, the production branch, or another agent's branch.

## Deliverable

The standalone A4 PDF will be release/Agent1_Mechanics_Masterwork_2027.pdf. It contains 80 selected and improved problems from the 142-item human-authored candidate register, ten introductory warm-ups, ten conceptual checkpoints, eight original core gap-fill problems, worked solutions for included items, and a separate Part II of selected five-star challenges/enrichment.

## Design reference

The page system follows the visual language of 471 Masterwork Volumes I and II: A4 portrait, Lora prose and headings, Asana Math for mathematics, restrained monochrome typography, fine rules, discreet running headers/footers, right-aligned star difficulty, compact one-column exercises, original diagrams and concise worked solutions.

## Reproducible source

The source generator is agent1/build_agent1.py; the corresponding generated TeX source is agent1/Mechanics_Masterwork_2027.tex. The GitHub Actions workflow .github/workflows/agent1-build.yml installs the licensed Lora font at build time, compiles the PDF twice with XeLaTeX, checks A4 dimensions and embedded fonts, commits the PDF to this branch and uploads the actual PDF as a workflow artifact.

## Editorial boundaries

- This is independently worded practice, not a Ministry publication or a reproduction of official Bagrut papers.
- The complete Simple Harmonic Motion chapter is optional enrichment and outside the 2027 written-exam focus.
- Differentiation-based motion problems and the equilibrium chapter are explicitly marked optional pending positive-scope confirmation.
- Candidates requiring unavailable source figures/graphs and rejected candidates are omitted rather than guessed.
- This is a complete designed edition for the selected 80-question practice set; it does not reproduce all 142 raw candidates. The 59 blocked and 3 rejected candidates remain excluded.
- Rights/provenance review and positive Ministry-syllabus mapping remain separate release gates.
