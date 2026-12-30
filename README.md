# Mechanics Masterwork — 2027 Israeli Five-Unit Physics

This repository contains the editable LaTeX source, question-provenance records, curriculum notes, reproducible build and QA outputs for the Mechanics Masterwork.

## Current editable source

The source of truth is \`book/agent2_tex/masterwork.tex\` and the nine chapter files in \`book/agent2_tex/chapters/\`. The source is typeset in A4 portrait using Lora for English prose and Asana Math for mathematical notation, with the restrained 471 Math Volume I visual language: small headers/footers, fine rules, one-column problem presentation, compact worked solutions and original TikZ figures.

The manuscript contains 77 problem stems and 77 matching worked solutions. Chapters 1–6 build the Bagrut-oriented mechanics pathway. Chapter 7 is advanced rigid-body extension. Chapter 8 is optional SHM enrichment and is outside the 2027 written-exam focus. Chapter 9 contains further practice and integrated challenges.

## Build

The \`build-agent2-full.yml\` workflow compiles the editable LaTeX source directly. It does not extract a bundled ZIP, stitch legacy PDF pages or depend on the corrupted full-source ZIP. It compiles with XeLaTeX, checks question/solution IDs, verifies A4 and embedded fonts, renders every page and produces contact sheets for visual review.

## Scope and audit

The 2027 circular excludes the full Simple Harmonic Motion chapter from the written-exam focus. The Ministry's full positive subtopic syllabus was not fully readable during the source audit; no claim of exhaustive positive-syllabus certification is made. Chapter 7 is extension, not declared 2027 core.

The 142-candidate human-authored question bank has preliminary dispositions and batch reviews, but not every candidate has completed independent source-solution comparison, rights sign-off and final curriculum sign-off. The student manuscript includes 31 independently rewritten source-bank ideas recorded in the Agent 2 selection register, plus original and reconstructed practice. It does not claim every source candidate was accepted or reproduced.

See \`audits/FINAL_EDITORIAL_REVIEW_2026-12-30.md\`, \`docs/audits/\` and \`docs/agent2/QUESTION_SELECTION_AND_RECONSTRUCTION_REGISTER.md\`.
