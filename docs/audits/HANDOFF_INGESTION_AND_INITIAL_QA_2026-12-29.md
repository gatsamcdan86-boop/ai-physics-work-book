# Mechanics Masterwork — handoff ingestion and initial QA

**Audit date:** 2026-12-29  
**Status:** Initial intake complete; editorial audit in progress. This is not a release approval.

## 1. Intake verification

- Both user-uploaded handoff ZIPs were located in the repository and extracted.
- Both source ZIPs passed `unzip -t` in the GitHub Actions extraction job.
- The combined extraction contains 76 files (including package manifests and checksums), approximately 42.8 MB uncompressed.
- The seven page-range PDFs were reassembled in the documented order. The resulting PDF has 283 A4 pages.
- Reference PDFs are present: 471 Volume I (48 pages), 471 Part II (50 pages), and 371 Prestige (56 pages), all A4 portrait.
- The 142-problem human-authored bank is present in TXT, Markdown, CSV and JSON forms. The CSV contains 142 unique source IDs and 79 explicit figure dependencies.
- The supplied 20 extra-challenge statements and editorial notes, ten conceptual questions with correction notes, proposed 2024 Bagrut adaptations, font documentation and rights guide are present.

## 2. What the archive is—and is not

The 283-page consolidated PDF is a legacy candidate archive, not a certified workbook. Its front matter reports 829 prompts across several collections and explicitly warns that not every inherited answer has been independently re-audited. Its constituent collections include the 48-problem advanced Part II (288 linked tasks), 20 integrated challenges, 48 additional challenges, 142 companion questions and 11 applied-mechanics problems. These counts are inherited descriptions, not final retained-question counts. Complete problems, subquestions and prompt fragments must be counted separately after parsing.

The reassembled PDF has 283 pages and A4 dimensions. The first 24 pages contain the bilingual/advanced-volume material and its front matter; the core archive begins later. Text extraction alone is insufficient for some pages because parts of the supplied PDF use non-standard text encoding. Visual page inspection is therefore required; apparent empty text extraction must not be mistaken for a blank printed page.

## 3. Early editorial and production findings

1. **Difficulty-scale conflict:** the legacy archive contains 124 visible `★★★★☆` labels, as well as 100 `★★★☆☆`, 54 `★★★★★` and 42 `★★☆☆☆` labels in extractable text. The user's locked scale allows only 1, 2, 3 and 5 stars. Every retained item must be re-rated; four-star labels are not to be carried forward.
2. **Source-count caution:** the archive's 829-prompt headline is not an audited count of 829 distinct, complete, answerable problems. Stable IDs and duplicate-cluster analysis are required before a final question budget can be stated.
3. **Human-authored bank:** 142 candidates are structured; 79 contain explicit source-figure markers. Each requires individual review for completeness, assumptions, mathematics, uniqueness, source-solution comparison and permissions. The register deliberately starts every item as `PENDING`, not pre-approved.
4. **Diagram package:** the GitHub ZIP contains 14 files marked finished (8 PNG and 6 SVG) and a completion log of 91 tasks, with 77 tasks still blocked on source figures. PNGs are 3125 px wide and roughly 938–1000 px high. SVGs render correctly in Inkscape; the first CairoSVG contact-sheet attempt produced a renderer-specific text issue, so Inkscape is the reference renderer for subsequent inspection. None of the 14 is automatically approved: map each to a question and check physics, labels, provenance and print-size legibility.
5. **Diagram provenance:** the repository snapshot contains no clear asset licence statement. The package log points many blocked figures to an external site. Do not reproduce third-party figures without permission/licence confirmation. User-supplied or repository-hosted does not itself prove redistribution rights.
6. **Fonts:** the 471 Volume I PDF embeds Lora and Asana Math. Asana Math is installed in the current build environment; Lora is not currently installed. The handoff contains licence/setup documentation but intentionally omits font binaries. Install a properly licensed Lora family and verify embedding before producing the book.
7. **Bagrut provenance:** the six proposed 2024 adaptations are explicitly unverified in the handoff. Treat them as original Bagrut-style candidates until each is checked against the official paper and exact question mapping. Do not label them as official or adapted from a specific question prematurely.
8. **Official curriculum:** the project still needs a current-cycle Ministry curriculum/syllabus matrix. An older official programme and a 2026 exam-focus document are not substitutes for verifying the applicable 2027 scope. Separate core Bagrut, advanced mechanics and optional cross-disciplinary extensions.
9. **Rights and text reuse:** the 142 source candidates are attributed to Real World Physics Problems. Their exact wording and diagrams should not be republished until rights are confirmed. Preserve the ideas and source IDs for editorial work; where permission is unavailable, write genuinely original adaptations and credit the inspiration accurately.

## 4. Locked production decisions

- Primary design authority: 471 Math Masterwork Volume I; A4 portrait; Lora prose and Asana Math; understated academic typography; compact one-column pages; thin separators; small, uniform, low-height diagrams; compact chapter-local solutions.
- Chapter progression: short orientation, introductory questions, basic/standard practice, Bagrut-level questions, then selected five-star challenges. Every major chapter is followed immediately by its own answers and worked solutions.
- Only difficulty labels: ★, ★★, ★★★ and ★★★★★. Difficulty measures reasoning/model demand, not length.
- Human-authored source questions are the preferred backbone, but only after screening. Original questions are added to fill demonstrated gaps, not inflate counts.
- Every retained problem needs a stable ID, source record, complete wording, diagram mapping if relevant, independently checked solution, dimensional/sign/unit checks, duplicate review and curriculum classification.
- No final label until every question, solution, diagram and rendered page passes the release gates.

## 5. Immediate next work

1. Finish repository ingestion and preserve source files without overwriting the originals.
2. Build stable IDs and source/rights registers for all candidate banks.
3. Inspect the 471 Volume I PDF pages directly and derive a measured layout specification.
4. Retrieve and audit the diagram package against its exact source questions.
5. Verify the current Ministry curriculum and authentic Bagrut papers.
6. Audit the 142 human-authored questions in small topic batches, then the legacy collections; independently solve only candidates that pass the first editorial gate.
7. Create a question budget only after dispositions and duplicate analysis are real.

## 6. Release status

**NOT RELEASE-READY.** No final workbook has been produced or certified in this intake phase. No question in the new 142-item register is marked accepted yet. The archive is preserved as source material, not promoted as a finished book.
