# Mechanics Masterwork — locked production brief

## Mission
Produce a serious English-language mechanics workbook that builds exceptional physics intuition and problem-solving ability while fully preparing for the Israeli five-unit Physics Bagrut. The syllabus is the required foundation and examination benchmark, not a ceiling. Advanced material is allowed only when it is clearly labelled and pedagogically valuable.

## Visual authority
The controlling reference is **471 Math Masterwork Volume I**. Use A4 portrait, Lora English prose, Asana Math, restrained black-and-white typography, the same compact academic hierarchy, fine thin rules, modest headers/footers, understated page numbers, clean question numbering, and disciplined page balance. No colourful cards, icons, stock photos, decorative graphics, oversized headings, huge diagrams, or empty pages. Body text must remain comfortable and similar to the reference; use the live page area naturally rather than shrinking or enlarging text arbitrarily.

The user explicitly prefers:
- diagrams short in height, small, uniform, thin, clean and simple;
- a little more breathing room between questions and very thin separators;
- compact solutions modelled on the mathematics volumes;
- no half-empty answer pages;
- introductory questions at the start of each chapter;
- Lora + a proper mathematical font (Asana Math);
- source files and detailed production records maintained in GitHub.

## Learning architecture
Four difficulty labels only:
- ★ Basic
- ★★ Standard
- ★★★ Bagrut
- ★★★★★ Extreme Challenge

No four-star category. Difficulty measures reasoning demand, not length. Each chapter must have a genuine ramp: orientation and essential model, very short introductory problems, basic practice, standard multi-step problems, authentic/verified Bagrut-level practice, then a small set of excellent extreme challenges. Chapter solutions follow that chapter and remain compact without omitting essential reasoning.

## Planned chapter map
1. Vectors and mathematical foundations.
2. One-dimensional kinematics and motion graphs.
3. Projectile motion.
4. Relative motion.
5. Newton's laws and force analysis.
6. Friction, inclined planes, pulleys and connected systems.
7. Equilibrium and torque.
8. Work, energy and power.
9. Momentum, impulse and collisions.
10. Circular motion and gravitation.
11. Angular kinematics, rotation and rolling.
12. Oscillations and springs.
13. Systems of particles and applied mechanics.
14. Selected extensions (for example fluids, elasticity and simple machines), explicitly separated from the Bagrut core.

The current official Ministry syllabus controls which topics are core. The chapter list is a working architecture, not proof that every listed extension is examinable.

## Source hierarchy
1. User-supplied human-authored mechanics problem collection (142 parsed candidates): primary candidate bank, not automatically accepted.
2. Authentic Israeli Physics Bagrut questions: include only with verified year, session, form, question number and source URL/document.
3. Clearly labelled Bagrut adaptations: never claim verbatim provenance.
4. Schaum's Outline: learn progression, problem archetypes and explanatory sequence; do not copy wording, diagrams or page layouts.
5. Original problems: create only to fill verified gaps or add a genuinely distinctive challenge.
6. Conceptual questions and extreme challenge candidates: screen individually and distribute by chapter.

## Question acceptance protocol
Every candidate receives an ID and a complete record:
- KEEP / IMPROVE / RECONSTRUCT / REJECT;
- reason for decision;
- physical model and system boundary;
- mathematical derivation and numerical/unit check;
- clarity and sufficiency check;
- duplicate cluster and unique educational contribution;
- source/provenance and rights status;
- diagram match and diagram status;
- difficulty stars;
- independent solution file and verification status.

Any serious physical, mathematical, missing-data, source or figure defect blocks inclusion. A problem cannot be approved merely because it was in the source. Target quality is at least 9/10; the score is separate from the star difficulty.

## Diagram rules
Prefer rights-cleared, matching vector artwork or original TikZ/SVG diagrams. A figure must show exactly the geometry, labels, directions, dimensions, axes and conditions stated by the problem. Do not invent missing information. Keep ordinary diagrams compact (rough target 75–95 mm wide by 20–32 mm high where the setup permits), with consistent thin strokes, restrained labels and no distortion. Inspect every figure at print size.

The user-cited commit `5f11a8dfa5016d1957d1948a087692e841a08d30` has a 26-byte ZIP placeholder. The current main branch contains a separate 431,758-byte diagram ZIP. These are different objects; only the latter is a viable archive candidate and still requires per-file inspection and rights review.

## Solutions
Every retained problem must have a matching independently derived solution. Preserve model selection, sign convention, governing law, substitutions, units, and physical interpretation. Short routine solutions should be concise; difficult problems require full derivations. Do not replace solutions with answer-only checkpoints.

## Release gates
- Verified curriculum and source register.
- Every candidate dispositioned.
- Every retained problem independently solved and checked.
- No unresolved high-severity defects.
- All diagrams mapped, rights-checked and visually inspected.
- Questions and solutions matched by stable IDs.
- PDF compiled with embedded Lora and Asana Math.
- Every page rendered and visually inspected; no clipping, broken glyphs, overlapping labels, orphaned question parts or wasteful blank pages.
- PDF page size A4 and metadata checked.
- QA report records exact counts and known limitations.
Only then may the file be called final or released.
