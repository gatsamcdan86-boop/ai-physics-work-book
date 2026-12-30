# Mechanics Masterwork — editorial review and release audit

**Audit date:** 30 December 2026  
**Production branch:** \`mechanics/masterwork-rebuild-2027\`

## What is in this edition

The editable LaTeX manuscript contains nine chapters, 77 problem stems and 77 matching worked-solution entries. Chapters 1–6 form the main Bagrut-oriented mechanics pathway; Chapter 7 is marked advanced extension; Chapter 8 is optional SHM enrichment and outside the 2027 written-exam focus; Chapter 9 provides further practice and integrated challenges.

The design follows the 471 Volume I visual system: A4 portrait, Lora prose, Asana Math, a restrained black/grey palette, fine rules, small headers/footers, compact solutions and original TikZ figures. No legacy PDF pages are inserted into the manuscript.

## Content counts

| Chapter | Topic | Problems | Status |
|---|---|---:|---|
| 1 | One-dimensional motion | 8 | Core pathway |
| 2 | Vectors and projectile motion | 8 | Core pathway |
| 3 | Newton's laws and friction | 9 | Core pathway |
| 4 | Circular motion and gravitation | 7 | Core pathway |
| 5 | Work, energy and power | 8 | Core pathway |
| 6 | Momentum, impulse and collisions | 9 | Core pathway |
| 7 | Equilibrium, rotation and rolling | 7 | Advanced extension |
| 8 | Oscillations and springs | 4 | Optional enrichment; SHM excluded from 2027 written-exam focus |
| 9 | Further practice and integrated challenges | 17 | Reinforcement and synthesis |
| **Total** |  | **77** |  |

Each problem has one matched, sequentially identified worked solution. The build script checks totals and ID order.

## Editorial and source-bank status — important limitations

The repository includes a 142-candidate human-authored mechanics bank and its audit register. Preliminary dispositions are 57 KEEP candidates, 23 IMPROVE, 59 RECONSTRUCT/BLOCKED and 3 REJECT. These are screening dispositions, not final approvals. The 79 diagram-dependent candidates still require source-figure mapping or a physically complete, rights-cleared reconstruction. The detailed batch reports document 43 individually examined candidate records; the remainder do not have completed individual content and rights sign-off.

The Agent 2 selection register states that 31 problem ideas from the 142-candidate bank were independently reconstructed in the original 60-question manuscript. The remaining exercises are original introductory, conceptual or examination-style practice. The 17 Chapter 9 additions are independent supplemental problems. This edition does not claim that every source-bank problem has been included or fully audited.

The additional 20 challenge candidates and 10 conceptual prompts were not individually audited in the source dashboard. The six proposed recent-exam adaptations are original Bagrut-style practice, not official reproduced questions. The legacy archive's 829 figure describes mixed prompts, not 829 unique complete answerable problems; overlapping collections require stable-ID deduplication.

The WIP image package contains page screenshots but no matching editable master or reproducible PDF; its audit explicitly marks it NOT APPROVED. Those screenshots are not used as student-book pages.

No third-party source wording or diagrams are reproduced verbatim in the manuscript. Provenance and pending permissions remain in the audit registers. A preliminary KEEP label does not authorize republication.

## 2027 curriculum boundary

The 2027 Physics Supervisor's Circular, Annex 2, explicitly excludes the complete Simple Harmonic Motion chapter from the written-examination focus. The official 2027 formula sheet includes mechanics formula groups for kinematics, dynamics, work/energy/power, impulse/momentum, circular motion and gravitation; it is not a full syllabus.

The Ministry's complete positive subtopic document was not independently readable during the audit. This edition does not claim exhaustive positive-syllabus certification. Torque, rotational dynamics and rolling remain in a clearly marked advanced-extension chapter and are not asserted as 2027 written-exam core. The source appendix identifies the circular, formula sheet and teacher-authored question map; the latter is labelled subjective and non-ministerial. No workbook problem is falsely represented as a verbatim official Bagrut question.

## Targeted repairs in this rebuild

- Chapter 6, Problem 6.7: corrected the relative displacement signpost to use the stated 2.50 m walk, consistent with the equation and final answer.
- Chapter 9, Problem 9.15: specified the 1.00 m horizontal rough-track segment before the spring, included its frictional work and recalculated maximum compression.
- Chapter 9, Problem 9.13: clarified that the requested distance is the top block's right edge beyond the third block, distinguishing the \(3L/4\) top-two-block extension from the full six-block harmonic-series overhang.
- Added concise instructional pages on sign conventions, graphs, vectors, force systems, circular motion, work and energy, momentum, and rigid-body constraints.

## Build and release gate

The previous three-edition workflow depended on a corrupted 7.5 KB ZIP file with no central directory and no chapter TeX sources. Its latest run failed during archive extraction, before compilation. This branch replaces it with a direct build from the editable LaTeX manuscript.

The direct build checks 77 problem environments; 77 matching and correctly ordered solutions; Lora and Asana Math resolution/embedding; A4 media boxes; no near-blank pages; full page rendering; and per-file sizes below 24.99 MiB. The generated PDF and contact sheets still require human visual inspection. A successful TeX compile or automated scan alone is not expert editorial approval.
