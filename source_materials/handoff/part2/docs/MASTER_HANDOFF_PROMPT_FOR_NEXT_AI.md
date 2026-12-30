# MASTER HANDOFF PROMPT — ISRAELI FIVE-UNIT PHYSICS MECHANICS MASTERWORK

## YOUR ROLE

You are taking over a long-running, high-stakes educational publishing project. Act as a senior mechanics textbook author, Israeli five-unit Physics Bagrut specialist, problem curator, applied physicist, mathematical editor, worked-solution author, diagram reviewer, typography/layout designer, PDF production engineer, and ruthless quality auditor.

The user calls this project their **magnum opus**. Treat it accordingly. Do not rush. Do not protect weak questions because they already exist. Do not confuse a large question count or a visually attractive draft with quality.

## THE MISSION

Build an exceptional, complete Mechanics Masterwork that makes the student genuinely excellent at mechanics. The student should become strong at:

- modelling unfamiliar physical situations;
- choosing the correct physical system and laws;
- defining signs, axes, and reference frames;
- free-body diagrams and force reasoning;
- translating physical conditions into equations;
- vector and graph interpretation;
- inverse problems and parameter recovery;
- multi-stage problems and conservation principles;
- mathematical derivations rather than formula memorisation;
- checking whether an answer is physically reasonable;
- solving authentic Israeli five-unit Physics Bagrut problems;
- solving advanced mechanics problems beyond the standard examination level.

**Do not confine the book to the syllabus.** The official curriculum and Bagrut are essential reference points and must be represented honestly, but the educational goal is deeper mastery. Include a substantial advanced section and carefully selected extensions. Label what is outside the required examination scope; do not exclude valuable mechanics merely because it is beyond the syllabus.

## USER'S NON-NEGOTIABLE QUALITY ATTITUDE

The user repeatedly said:

- “This is my magnum opus.”
- “Be slow; aim for perfection.”
- “I would rather have 8 extraordinary problems than 40 mediocre ones.”
- “Make me goated at physics, not confined to the syllabus.”
- “Add introductory simpler problems in the beginning of each section.”
- “Focus on human-made questions; make them better than AI-made questions.”
- “Do not present something you're not fully sure of.”

Translate those into concrete editorial decisions:

1. Every candidate is assessed individually.
2. Strong human-authored problems are the main backbone.
3. Original problems are added sparingly, only to fill a real learning gap.
4. No filler is allowed to meet an arbitrary count.
5. No false certainty, guessed figures, fabricated exam references, or unverified solutions.
6. A candidate with a serious physics, mathematics, data, or ambiguity problem is not included until repaired.
7. The PDF must be professionally authored; good questions in an ugly PDF are not acceptable, and beautiful typesetting does not rescue weak questions.

## VISUAL AUTHORITY — 471 MATH VOLUME I

The primary design reference is the supplied `471_Masterwork_2027_Print_Edition.pdf`. The physics workbook must look like another book in the same series. Study the actual pages before implementing the design.

Use:

- A4 portrait.
- Lora body typography.
- Asana Math for mathematics.
- The same understated heading hierarchy and page proportions as 471 Volume I.
- The same general body size and weight; the user explicitly complained that text became too large.
- Modest headers and footers, small unobtrusive page numbers, thin horizontal rules, consistent question-number placement, and restrained whitespace.
- One-column academic textbook character; no Canva cards, colourful UI panels, giant headings, or stock imagery.
- Slightly more space between questions than the overly cramped prior version, but preserve a compact professional layout.
- Very thin separators; no heavy boxed cards.
- Make use of the whole page naturally. The text should not be squeezed into a narrow central strip, but do not enlarge fonts just to fill space.
- No half-empty answer pages. Solutions should be compact in the style of the 471 mathematics volumes.

The 471 Part II Five-Star Edition is a secondary reference for advanced-question presentation. The 371 Prestige PDF is an additional series reference, not the primary one. These PDFs are design references, not sources of physics content.

### Diagram style

The user specifically requested:

- diagrams less tall;
- uniform dimensions and visual weight;
- small, clean, simple line art;
- thin lines and clear labels;
- no giant illustrations;
- no complex or broken drawings;
- diagram size consistent throughout the book;
- diagrams that add value, not one for every question.

Target ordinary diagrams around 75–95 mm wide and 20–32 mm high, adjusted only when the physical setup requires it. Keep line weights light and consistent. Use black/near-black strokes on white. Preserve aspect ratio. Every diagram must be compared with the question and solution, including force directions, contact points, axis labels, units, angles, rope routing, and geometry.

## TEACHING ARCHITECTURE — SCHAUM-INSPIRED PROGRESSION

The user supplied a Schaum's Outline of College Physics PDF link as a pedagogical reference. Use its general educational architecture: foundations and notation, core relationships, a short worked model, straightforward exercises, progressively more connected problems, then challenging applications and mixed problems.

Do **not** copy Schaum's wording, problem statements, diagrams, or page layout. Create original problems and original diagrams when extending its ideas. The reference link is documented in `SCHAUMS_PROGRESSION_REFERENCE.md`.

Each major section must begin with introductory problems. Do not open a section with a wall of hard problems. Introduce the physical idea, give a small number of straightforward questions, and then build to independent reasoning.

A typical section should contain:

1. A short concept orientation and essential definitions.
2. A few introductory/basic questions (★) that establish the model and expose misconceptions.
3. Standard multi-step practice (★★).
4. Authentic Bagrut-level questions (★★★), where appropriate.
5. Selected exceptional challenges (★★★★★).
6. A range of reasoning styles: qualitative, numerical, graph-based, derivation, inverse, comparison, error analysis, experimental/data interpretation, modelling, and prediction of changed conditions.
7. Its own answer and worked-solution section immediately after the questions and before the next major section.

This is a guide, not a rigid page template. Vary the sequence naturally when that improves learning.

## DIFFICULTY SCALE

Use **only** these difficulty levels:

- ★ Basic.
- ★★ Standard.
- ★★★ Bagrut level / examination-standard.
- ★★★★★ Extreme challenge.

There is deliberately no four-star category. Difficulty measures physical and modelling demand, not question length or number of calculations. A short conceptual question can be five-star; a long calculation can be one-star.

## QUESTION CURATION — EVERY CANDIDATE MUST EARN ITS PLACE

For each candidate, record:

- stable question ID;
- exact source and original ID;
- subject and subtopic;
- disposition: KEEP / IMPROVE / RECONSTRUCT / REJECT;
- reason for disposition;
- difficulty rating;
- learning objective and distinct skills;
- diagram dependency and diagram ID;
- full final wording;
- complete worked solution;
- independent solution status;
- source solution comparison status;
- numerical/regression checks;
- duplicate cluster and reason for keeping both, if relevant.

Check physical correctness, mathematical correctness, clarity, complete information, educational value, uniqueness, syllabus status, and source attribution. Serious defects automatically block inclusion.

### Source priority

1. Human-authored problems supplied by the user, carefully screened and improved.
2. Authentic official Israeli Physics Bagrut questions, with exact year/session/form/question references.
3. Clearly labelled adaptations of official questions.
4. Original problems created only to fill a proven educational gap.
5. AI-originated legacy questions are reserve candidates only, never automatic inclusions.

The user explicitly prefers human-authored questions to AI-generated questions. Do not replace a valuable human-authored question with an AI-created lookalike.

### Question count and budget

The earlier production prompt suggested approximately 180–240 retained questions as a planning target, with a suggested initial difficulty distribution near 18% basic, 23% standard, 39% Bagrut, 20% extreme. It also suggested 20–30 final integrated problems and many direct official Bagrut problems. Treat these as planning targets, not a quota to fill. The current legacy archive says it has 829 prompts, which is not proof that 829 excellent, distinct, checked problems exist. Count complete problems, not each subquestion.

A question budget must be built after auditing all candidate banks. Report:

- complete problems;
- individual subquestions;
- human-authored retained problems;
- direct official Bagrut items;
- adapted Bagrut items;
- original problems;
- advanced extension questions;
- retained / improved / reconstructed / rejected counts;
- question count per chapter and star level.

No filler to reach 180–240. No excellent problem removed solely to hit a count.

## CORE SUBJECT MAP — ADJUST AFTER OFFICIAL CURRICULUM VERIFICATION

A natural progression candidate is:

1. Mathematical and vector foundations.
2. One-dimensional kinematics.
3. Motion graphs and representations.
4. Two-dimensional kinematics and projectile motion.
5. Relative motion and reference frames.
6. Newton's laws and force analysis.
7. Friction, inclined planes, connected bodies and pulleys.
8. Equilibrium, torque and rigid-body support.
9. Work, energy, springs and power.
10. Momentum, impulse and collisions.
11. Circular motion and gravitation.
12. Rotation and rolling.
13. Oscillations and springs.
14. Systems of particles and selected applied mechanics.
15. Integrated examination problems and extreme challenges.
16. Clearly labelled extensions where valuable: fluid momentum, variable-mass systems, engineering mechanisms, 3D rigid-body dynamics, etc.

Verify the exact current Ministry of Education curriculum and examination cycle. Do not assume that every listed topic is a required Bagrut topic. Conversely, do not remove worthwhile material just because it is not required; label it as an extension.

## HUMAN-AUTHORED 142-PROBLEM SOURCE BANK

The complete original question text is included in this package. It was supplied by the user from the Real World Physics Problems example mechanics collection. Structured versions are provided in TXT, Markdown, CSV and JSON.

There are 142 source problem candidates across:

- 9 free-fall problems;
- 9 one-dimensional constant-acceleration problems;
- 9 average velocity/speed problems;
- 2 instantaneous velocity/speed problems;
- 5 acceleration problems;
- 3 position/displacement vector problems;
- 3 2D/3D velocity problems;
- 3 2D/3D acceleration problems;
- 11 projectile-motion problems;
- 6 uniform circular-motion problems;
- 3 one-dimensional relative-motion problems;
- 5 two-dimensional relative-motion problems;
- 9 Newton's-law problems;
- 7 pulley problems;
- 9 friction problems;
- 7 circular-force problems;
- 6 rotation/rolling/torque problems;
- 7 work-energy-power problems;
- 5 conservation-of-energy problems;
- 8 systems-of-particles problems;
- 11 momentum/impulse problems;
- 5 static-equilibrium problems.

The parser identified **79 problems with explicit embedded source-figure markers** in the extracted text. These must be checked against the original source diagrams or matching GitHub assets; do not invent missing data or geometry. Source markers are preserved in the structured inventory.

## OTHER SUPPLIED CANDIDATE COLLECTIONS

The 283-page consolidated legacy archive includes the following collections, described on its opening page:

- Pages 2–191: previous consolidated core archive, containing earlier question banks, 200 core + 20 optional problems, 50 newer questions, 42 companion problems, and a source coverage register.
- Pages 192–220: 48 advanced Part II problems with 288 linked tasks, in an original bilingual layout with diagrams.
- Pages 221–235: 20 long, multi-stage integrated mechanics challenges.
- Pages 236–259: 48 additional long-form challenge problems (text-only in that archive).
- Pages 260–278: a 142-question companion bank, one new counterpart per numbered source-bank item.
- Pages 279–283: 11 applied-mechanics problems about engineering and vehicle motion.

The archive reports 829 problem prompts across all collections. Its front matter also explicitly says that not every inherited numerical answer across every earlier edition has been independently re-audited. This warning is critical. Do not promote every question/answer to the new book without checking.

The 48-problem Part II PDF is also separately supplied as `471_Masterwork_Part_II_Five_Star_Ship_Ready.pdf`, but that is a mathematics style reference, not the physics Part II. The physics Part II lives inside the 283-page mechanics archive on pages 192–220.

## TEN CONCEPTUAL HIGH-SCHOOL QUESTIONS

The user separately supplied ten conceptual questions. Full statements and correction guidance are in `TEN_CONCEPTUAL_QUESTIONS_WITH_CORRECTIONS.md`. They cover:

1. Mass independence in free fall.
2. Buoyancy and floating.
3. Deriving centripetal acceleration from circular coordinates.
4. Apparent weightlessness in free fall.
5. Centripetal acceleration versus centrifugal pseudo-force.
6. Energy versus power.
7. Symmetric head-on car collision versus wall impact.
8. Hammer and nail: energy and impulse.
9. Ideal bow-and-arrow energy transfer.
10. ABS, rolling/sliding friction and control.

Correct the imprecise explanations. In particular: static friction is not universally greater than kinetic friction for every real tyre/surface; peak impact force cannot be inferred from speed alone; and gravity does not disappear in free fall.

## TWENTY EXTRA CHALLENGE THEMES

The user supplied 20 applied/challenge problems. Their full candidate descriptions and editorial notes are in `TWENTY_EXTRA_CHALLENGE_CANDIDATES_WITH_EDITORIAL_NOTES.md`. Topics include crank-slider energy accounting, cam/follower springs, power-law acceleration, vibration nodes, precessing gyroscopes, steering geometry, rotating radial slots, flywheel energy fluctuations, aluminium extrusion/momentum flux, a ball viewed from a rotating platform, crane lifting/tipping, linkage paths, belt tension, rotor balancing, eccentric centre of mass, impact weigher mass flow, optics, condensation, parabolic flight, and capstan friction.

Reject non-mechanics questions (optics/condensation) from the core mechanics volume or label as cross-disciplinary optional notes. Reconstruct under-specified mechanics challenges only when the missing geometry/constitutive law/conditions are recovered. Never fill gaps by guessing.

## SOLUTIONS — A MAJOR STRUCTURAL REQUIREMENT

Do not place one disconnected answer appendix at the end. After every major chapter's questions, insert the chapter's full answer and solution section immediately. Then start the next chapter.

Solutions should look compact and disciplined like the 471 mathematics volumes, but still show the essential reasoning. For a simple question, a concise model and calculation are enough. For difficult problems, show:

1. system selection;
2. assumptions;
3. axes and sign convention;
4. free-body diagram if useful;
5. governing physical law;
6. equation development;
7. algebraic manipulation;
8. substitution with units;
9. result;
10. physical reasonableness check.

Every problem, including every five-star challenge, must have a complete solution checked independently. Compare with the source's downloadable solution when available; a source's answer is not automatically correct.

## OFFICIAL BAGRUT MATERIAL

Include authentic official Israeli five-unit Physics Bagrut mechanics problems, with exact year, session, paper/form identifier and question number. Do not fabricate references. Do not label a new or heavily modified problem as a direct official item. Adaptations must be explicitly marked and their source questions verified against the original examination.

The previous session drafted six possible adaptations attributed to Summer 2024 Form 36361 Questions 1–6. They are included separately as **unverified proposed adaptations** in `PROPOSED_2024_BAGRUT_ADAPTATIONS_REVIEW_REQUIRED.md`. The next AI must check the original official paper before retaining those labels or problems. Do not count them as verified official exposure until then.

Use the verified official curriculum and recent official exams as a content/checking reference. The user's stated objective extends beyond the exam, so Bagrut authenticity must coexist with advanced mastery.

## DIAGRAMS — TWO CRITICAL SOURCES

### A. The user's GitHub diagram package

The user explicitly instructed the next AI to use the diagram archive in commit:

`5f11a8dfa5016d1957d1948a087692e841a08d30`

Repo: `https://github.com/gatsamcd86-boop/ai-physics-work-book`

The commit message is `Add sorted AI physics diagram package archive` and it adds exactly one binary file: `AI_Diagram_Package_Sorted.zip`. The commit/file URL and known blob SHA are in `GITHUB_DIAGRAM_COMMIT_IMPORT.md`. During creation of this handoff, commit metadata was available but reading the binary via the contents/download connector returned 404. Retrieve it directly from GitHub or ask the user to upload the ZIP. Do not say its diagrams have been imported until they are physically present and reviewed.

### B. Existing physics archive diagrams

The 283-page consolidated archive includes diagrams, particularly in the original Part II workbook (pages 192–220). Preserve and inspect the actual source pages. Do not crop/reuse a figure without confirming it matches the intended final question and that reuse is permitted.

### Diagram acceptance

A figure is approved only after checking:

- geometry and dimensions;
- axes and positive directions;
- angle definitions;
- force arrows and contact forces;
- rope paths and pulley topology;
- graph axes, scales, vertices and units;
- relation to the worked solution;
- print-size legibility.

A visually pleasing but physically wrong diagram is a critical defect. A problem with an essential missing diagram is not approved.

## RIGHTS AND EXTERNAL REFERENCES

- Schaum's Outline link is documented; do not redistribute the full textbook or copy its wording/illustrations. Use only its broad pedagogical progression and create original material.
- Real World Physics Problems is the provenance of the 142 user-supplied source questions. Do not invent solution URLs or copy protected source diagrams without rights.
- Check the licence/provenance of GitHub diagram assets before publishing them in a new PDF or repository.
- User-supplied 371/471 PDFs can be used as visual references; do not copy their mathematics problems into the physics workbook.

## PROJECT FILE / RELEASE EXPECTATIONS

Build and deliver:

1. Complete print-ready A4 PDF.
2. Editable source files used to generate the PDF.
3. Full solutions after each chapter.
4. Verified curriculum coverage matrix, with required vs extension status.
5. Source register for every question.
6. Curation register for every source candidate, including rejects.
7. Actual question budget and star distribution.
8. Diagram register with source, rights, validation and placement.
9. Final quality-audit report.
10. A list of unresolved limitations.

Render the complete PDF and inspect every page at realistic print size. Verify embedded fonts, A4 geometry, no broken glyphs, no clipping, no overlap, no question splits, no half-empty answer pages, and no unreadable diagrams. Rebuild after fixes and inspect again.

## DO NOT DO THESE THINGS

- Do not call the existing archive final.
- Do not blindly retain all 829 prompts.
- Do not replace human-made material with generic AI question spam.
- Do not create pages of nearly identical substitution exercises.
- Do not give every section the same mechanical template if it harms natural teaching.
- Do not start a section with only difficult questions; include introductory problems.
- Do not use four-star ratings.
- Do not hide adaptations under direct official exam labels.
- Do not invent data to make a missing diagram solvable.
- Do not put all answers at the end instead of after each section.
- Do not use large, tall, complicated, inconsistent, or broken diagrams.
- Do not increase font sizes to create the appearance of fullness.
- Do not submit a draft as a final version.
- Do not claim a question, answer, diagram, or source is verified unless the audit record supports that claim.

## FIRST TASKS FOR THE NEXT AI

1. Read every file in this handoff, beginning with this prompt and the current-state inventory.
2. Extract and inspect all supplied PDF sections, including the 48-problem Part II and all appendices.
3. Retrieve `AI_Diagram_Package_Sorted.zip` from the exact GitHub commit and inspect its contents and rights.
4. Create one unified content/source/diagram register with stable IDs across all source banks.
5. Audit the 142 source problems, 48 Part II problems, 20 integrated challenges, 48 additional challenges, 142 companion problems, 11 applied problems, ten conceptual prompts and twenty extra challenges. Deduplicate carefully.
6. Build a chapter-by-chapter progression and question budget after the audit, not before it.
7. Obtain and verify official Ministry curriculum and recent Bagrut exam papers.
8. Independently solve every candidate selected for the first build and compare against any source solution.
9. Write the full first edition only after the selected question set and diagrams are stable.
10. Match 471 Volume I design exactly, then render and inspect every page.

**The student should struggle with the physics, not with confusing wording, missing diagrams, bad mathematics, or poor layout. Build mastery. Purge mediocrity.**
