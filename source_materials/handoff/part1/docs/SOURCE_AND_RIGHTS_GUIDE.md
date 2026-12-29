# Source and rights guide

## 1. User-supplied materials

| Source | Intended use | Handling |
|---|---|---|
| 142-question raw text bank | Human-authored problem candidates | Preserve stable IDs and attribution; assess each item; download/compare solutions where possible |
| 283-page Mechanics Masterwork archive | Legacy candidate collection and diagrams | Split into seven page-aligned PDFs; do not treat inherited answers as audited |
| 471 Volume I | Primary visual reference | Study and reproduce its visual identity; do not take mathematics content for physics questions |
| 471 Part II | Advanced layout reference | Use visual/organisational conventions only, not its maths content |
| 371 Prestige | Secondary series design reference | Visual reference only |
| Font setup and licence documentation | Local font installation | Font binaries are intentionally excluded from this package |

## 2. Human-authored problem source

User-provided text identifies the 142-question collection as sourced from *Real World Physics Problems — Example Mechanics Problems*. Main page:

`https://www.real-world-physics-problems.com/example-mechanics-problems.html`

The source text includes `Download solution` markers but does not contain actual solution PDFs. Find the correct source solution for each problem where possible; record exact URL/file and access date; then solve independently. Never assume source solution correctness.

## 3. Diagram inspiration and source

User-provided diagrams page:

`https://www.real-world-physics-problems.com/physics-diagrams.html`

User's exact GitHub diagram archive commit is documented in `GITHUB_DIAGRAM_COMMIT_IMPORT.md`. Inspect the repository's licence and asset provenance. Do not assume a public GitHub repo automatically grants all reproduction rights.

## 4. Schaum's Outline

User-provided source PDF link:

`https://ismailabdi.wordpress.com/wp-content/uploads/2016/12/schaums_outline_of_college_physics.pdf`

This textbook is not included as a file. Use as a high-level pedagogical sequence reference only. Do not copy its questions or drawings.

## 5. Official Israeli Bagrut

A prior working reference for Summer 2024 Form 36361 was:

`https://meyda.education.gov.il/sheeloney_bagrut/2024/9/HEB/36361.pdf`

Verify it directly against the official Ministry source before using the form or question numbers. Fetch the applicable current Ministry syllabus and current exam structure for the target cycle. Official direct questions and adaptations must be distinguished.

## 6. Fonts

The local source bundle included Lora, Asana Math, Readex Pro, Julia Mono, Hebrew fonts, installers and licence notes. The font binaries are not included here. The chosen English physics book should match Lora + Asana Math per the 471 Volume I design reference. Use properly licensed installed fonts and embed them in the PDF. Do not distribute the font files in a public Git repository unless the relevant licence permits it.

## 7. Attribution labels

Use one of these exact classes in the final book:

- `Source: Israeli Physics Bagrut — [year], [session], [form], Question [number].`
- `Source: Adapted from Israeli Physics Bagrut — [year], [session], [form], Question [number].`
- `Source: Real World Physics Problems — Example Mechanics Problems, [problem ID].`
- `Source: User-supplied Mechanics Masterwork archive — [section/page/problem ID].`
- `Source: Original problem created for this workbook.`

Do not make up any missing year/session/question data. If attribution is not verified, state that honestly in the source register and do not label it as official.
