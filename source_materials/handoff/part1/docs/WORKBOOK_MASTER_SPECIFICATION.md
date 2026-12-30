# Mechanics Masterwork — detailed production specification

This file expands the execution prompt with implementation details for editorial, educational, and production work.

## 1. Scope philosophy

The workbook must prepare for the Israeli five-unit Physics Bagrut but also build transferable mechanics mastery. Separate three layers:

- **Core Bagrut mechanics:** verified by the current official syllabus and recent official exams.
- **Advanced mechanics:** mathematically/physically demanding topics that extend beyond standard examination expectations.
- **Cross-disciplinary/engineering extensions:** include only when they create a valuable connection; label clearly.

Curriculum status is metadata, not a ban on teaching something important.

## 2. Chapter construction

Use a progression based on prerequisites, not on the alphabetical order in the source website. A candidate chapter sequence is given in the master prompt. Every chapter needs an introductory ramp.

### Introductory ramp requirements

Each section should begin with approximately 2–4 short and clear introductory questions, depending on topic size. These should test core physical language and simple relationships. Their purpose is to prevent the student from meeting only compound examination problems before the basic model is secure.

Then increase difficulty naturally. Do not mechanically force the same number of problems at every star level. A small topic may use fewer questions; a major topic may need more.

### Variety audit

For each major chapter, seek a meaningful mix of:

- verbal/conceptual;
- straightforward numerical calculation;
- two- or multi-stage calculation;
- motion/force/energy/momentum graph;
- construct or interpret a graph;
- derive a general relationship;
- inverse problem;
- compare two physical situations;
- diagnose a proposed solution;
- explain the failure of an assumption;
- experimental data or model fitting;
- unfamiliar setting requiring independent modelling.

Use only modes that fit the physics. Do not insert artificial categories solely to tick a checklist.

## 3. Difficulty distribution and curation

The original user's target distribution was roughly 18% ★, 23% ★★, 39% ★★★, 20% ★★★★★, with 180–240 retained questions as a planning target. The official-question target was 30–40% direct official Bagrut and 10–15% adaptations, with 20–30 integrated end challenges. These are guideposts only. The final distribution should reflect the verified curriculum, available authentic source problems, and the actual quality pool.

A question's star level must not be inferred from the source's original tag. Re-rate every question.

## 4. Source handling

Use precise source classifications:

- Direct official: exact year, session, form, question number and official source URL/document.
- Adapted official: state the original question and explain modifications in the source register.
- User-supplied human-authored: original ID and source page/book if known.
- User-supplied legacy archive: archive page and original question ID.
- New original: explicit original-problem label.

Never call an adaptation direct official. Never guess a source reference.

## 5. Solution quality

Solutions are compact but complete. Avoid long essays when two equations and one explanation suffice. For advanced problems, show all essential modelling steps. Use consistent symbols, vector notation, units and sign conventions. Include answer checks when the problem is sensitive to direction or physical feasibility.

A solution can be marked verified only if it has been independently solved, checked for dimensions and sign consistency, and reconciled with the source solution if available.

## 6. Diagram style and workflow

Use small uniform, low-height, line-art illustrations. Standardize:

- outline and force-arrow line weights;
- arrowhead shape;
- labels and subscripts;
- dimension arrows;
- angle arcs;
- axis arrows;
- graph tick/label hierarchy.

Avoid coloured fills and gradients unless the user explicitly asks. Force diagrams should isolate one object and show actual forces only in inertial frames. Do not show components as extra forces; distinguish them with dashed projection marks if needed.

## 7. Typography and page design

Use the 471 Volume I reference as the concrete design specimen. Do not substitute generic LaTeX aesthetics or a new layout. The final PDF should have the same calm academic identity: title hierarchy, live width, margins, header/footer, body scale, mathematical font, separator weight, and page number treatment.

The user prefers:

- Lora for text;
- Asana Math for mathematics;
- compact solution formatting;
- moderate text size, not oversized;
- more breathing room between adjacent questions;
- thin dividers;
- simple, uniform, not-tall diagrams;
- balanced page density;
- no giant white voids in the middle of a page;
- no crowded or tiny text to hit a page count.

## 8. Answer placement

After every major section, add `Section X — Answers and Solutions` immediately before the next section. No separated global answer book can replace this rule. The final integrated challenge section also gets its own immediate answer section.

## 9. Final integrated challenge part

The final section should test independent recognition and combination of principles. Prefer a smaller, exceptional collection to a large repetitive one. Include some true multi-topic problems and some subtle conceptual/inverse challenges. Ensure each is answerable, physically valid, and fully solved.

## 10. Print and technical QA

- A4 portrait.
- Embedded Lora and Asana Math.
- All math is properly typeset; no broken symbols.
- Correct Greek letters, vectors, subscripts, exponents and units.
- No clipping, overlaps or text outside margins.
- No problem statement separated from its figure or subquestions.
- No subquestion awkwardly split across pages.
- No accidental blank pages.
- No half-empty answer pages.
- Render all pages at 150–200 dpi and visually inspect all pages, not only the first pages.
- Keep a release audit with date, version, question counts, source counts, solution counts, diagram counts, and remaining limitations.
