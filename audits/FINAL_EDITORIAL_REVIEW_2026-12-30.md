# Mechanics Masterwork — editorial review and release audit

Audit date: 30 December 2026  
Production branch: agent2/lora-471-volume1-2-design

## Source reconciliation

The supplied progress package contains 31 rendered work-in-progress page images but no matching editable manuscript or reproducible PDF. Its own audit labels those pages NOT APPROVED. They are historical layout evidence only and are not inserted into this edition.

The reproducible Agent 2 manuscript contained 60 problem stems and 60 matched worked-solution entries. Its problem/solution sequence was checked for internal calculation consistency, signs, units and stated idealisations. A further 17 exercises with worked solutions were added as a separate chapter so the original eight chapters and their numbering remain intact. The expanded edition contains 77 problem stems and 77 matched worked solutions.

## Final chapter counts

| Chapter | Subject | Stems | Classification |
|---|---|---:|---|
| 1 | One-dimensional motion | 8 | Core practice |
| 2 | Vectors and projectile motion | 8 | Core practice |
| 3 | Newton's laws and friction | 9 | Core practice |
| 4 | Circular motion and gravitation | 7 | Core practice |
| 5 | Work, energy and power | 8 | Core practice |
| 6 | Momentum, impulse and collisions | 9 | Core practice |
| 7 | Equilibrium, rotation and rolling | 7 | Advanced extension |
| 8 | Oscillations and springs | 4 | Optional SHM enrichment |
| 9 | Further practice and integrated challenges | 17 | Mixed reinforcement and synthesis |
| **Total** |  | **77** |  |

All 77 problem stems have a matching solution entry in the editable source. The permitted student-facing difficulty categories remain one, two, three and five stars; there is no four-star category.

## Checks of supplemental calculations

The new calculations were recomputed for pursuit time; signed velocity-graph areas; horizontal projectile range and impact velocity; relative rain/train velocity; static-friction threshold; conical pendulum; vertical-loop contact condition; force-position work; uphill/downhill power; inelastic collision; momentum after separation; ladder torque; six-block overhang; vertical spring oscillation; and three integrated challenges.

The collision/projectile question specifies that the collision occurs at the table edge, so no unprovided travel interval is needed. The six-block overhang uses the harmonic-series expression \(H_n=(L/2)\sum_{k=1}^{n}1/k\).

## Source and rights limitations

The separate user-supplied Real World Physics Problems collection contains 142 stems. Its earlier triage totals (57 keep candidates, 23 improve candidates, 59 reconstruct/blocked, 3 reject) are preliminary dispositions, not final rights clearance. The old archive total of 829 describes prompts across several collections, not a verified number of unique answerable problems.

This edition does not reproduce third-party wording or source diagrams. The current editable Agent 2 manuscript does not preserve a verified one-to-one source ID for every existing question, so no exact lineage has been invented. No claim is made that all 142 source candidates underwent a completed individual audit.

## 2027 scope and authenticity

The 2027 Physics Supervisor's Circular, Annex 2, excludes the complete SHM chapter from the written-examination focus. The official 2027 formula sheet was also checked for the mechanics formula groups. The teacher-authored examination map is explicitly identified as subjective and non-ministerial; it is used only as a question locator.

The Ministry curriculum document linked from the teachers' portal was not independently readable. This edition does not claim exhaustive positive-syllabus certification. Chapter 7 is marked advanced extension, not declared a 2027 core requirement. The practice exercises are independently worded and Bagrut-style; none is represented as a verbatim official examination question.

## Build release gates

After CI compilation, inspect every rendered page, including diagrams and page breaks. Confirm embedded Lora and Asana Math, no clipping or missing glyphs, no awkward problem/solution splits and no blank pages. Verify the final PDF size and split any file exceeding 24.99 MB. Record the final SHA-256 checksum.

A successful TeX compile alone is not expert release approval. Any uninspected page or unresolved layout defect remains a release blocker.
