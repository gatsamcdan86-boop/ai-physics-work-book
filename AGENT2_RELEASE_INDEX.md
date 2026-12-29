# Agent 2 — Mechanics Masterwork release index

**Working branch:** `agent2/lora-471-volume1-2-design`  
**Build commit:** `4272201e2cd16c5a42b3dd89298d3ef9c40fdf38`  
**Latest successful build:** GitHub Actions run [#31](https://github.com/gatsamcdan86-boop/ai-physics-work-book/actions/runs/52591308419)  
**Branch isolation:** this Agent 2 work is separate. The default branch and Agent 1's branch are not modified by this release.

## Latest student PDF

- [Mechanics Masterwork — Agent 2, 2027 complete typeset edition](release-agent2/Mechanics_Masterwork_Agent2_2027_Complete.pdf)
- A4 portrait, 18 pages.
- 60 selected questions and 60 corresponding worked solutions.
- Lora for English prose; Asana Math for mathematical typesetting. Both are embedded in the PDF.
- Newly typeset from the Agent 2 LaTeX source. No pages have been stitched, appended or imported from another PDF.
- SHA-256: `24389f6fba8953268c4840eb7f5128e345aed362c69ecff3a372770d7b67d849`.

The same compiled PDF is also present at `book/agent2_tex/masterwork.pdf` as the direct TeX build output. The release copy is the canonical student download.

## Latest production and QA records

- [Build and QA report](release-agent2/BUILD_AND_QA.md)
- [Machine-readable build manifest](release-agent2/BUILD_MANIFEST.json)
- [Full student page contact sheet](release-agent2/qa/AGENT2_STUDENT_CONTACT_001_018.jpg)
- [471 Volume I comparison contact sheet](release-agent2/qa/VOLUME_I_CONTACT_001_011.jpg)
- [471 Volume II comparison contact sheet](release-agent2/qa/VOLUME_II_CONTACT_001_011.jpg)

The reference sheets are comparison materials only. Reference pages are not inserted into the student PDF.

## Complete editable source

- Main document and design system: `book/agent2_tex/masterwork.tex`
- Chapter 1 — One-dimensional motion: `book/agent2_tex/chapters/ch01_kinematics.tex`
- Chapter 2 — Vectors and projectile motion: `book/agent2_tex/chapters/ch02_vectors_projectiles.tex`
- Chapter 3 — Newton's laws and friction: `book/agent2_tex/chapters/ch03_newton_friction.tex`
- Chapter 4 — Circular motion and gravitation: `book/agent2_tex/chapters/ch04_circular_gravitation.tex`
- Chapter 5 — Work, energy and power: `book/agent2_tex/chapters/ch05_work_energy.tex`
- Chapter 6 — Momentum, impulse and collisions: `book/agent2_tex/chapters/ch06_momentum.tex`
- Chapter 7 — Equilibrium, rotation and rolling (advanced extension): `book/agent2_tex/chapters/ch07_advanced_mechanics.tex`
- Chapter 8 — Oscillations and springs (optional enrichment): `book/agent2_tex/chapters/ch08_oscillations_extension.tex`

## Editorial and selection documents

- [Production plan and isolation rules](docs/agent2/AGENT2_PRODUCTION_PLAN.md)
- [Question selection and reconstruction register](docs/agent2/QUESTION_SELECTION_AND_RECONSTRUCTION_REGISTER.md)

The register records the selected source ideas, independent reconstructions, rejected or withheld candidates, and the distinction between Bagrut-style practice and verified official questions.

## Reproducible build

- Build script: `scripts/agent2_build.py`
- GitHub Actions workflow: `.github/workflows/build-agent2.yml`
- Lora font licence: `assets/fonts/Lora-OFL.txt`

The build compiles only the Agent 2 TeX manuscripts. It verifies problem/solution ID parity, A4 MediaBoxes, embedded fonts, file size, blank pages and full-page renders. It separately renders samples of the two 471 references for visual comparison.

## Reference and candidate PDFs retained in the repository

These are source or design-reference documents, not pages used in the student PDF:

- `471_Masterwork_2027_Print_Edition.pdf` — Volume I design reference.
- `471_Masterwork_Part_II_Five_Star_Ship_Ready.pdf` — Volume II design reference.
- `Mechanics_All_Provided_Questions_Rough_Draft.pdf` — candidate inventory.
- `schaums_outline_of_college_physics.pdf` — progression and problem-archetype reference.

## Status and caveat

This is the latest complete **Agent 2 typeset working edition**. Automated layout/font/page checks pass, and the whole 18-page output was rendered for review. It is not represented as expert-certified or print-final: a final independent physics sign-off and any later curriculum verification remain editorial work. Advanced rotation/rolling and oscillations are labelled separately from the 2027 exam-core pathway.
