# 471 Volume I — visual reference audit

**Reference:** `471_Masterwork_2027_Print_Edition.pdf`  
**Inspection date:** 2026-12-29  
**Role:** Primary design reference for the Mechanics Masterwork.

## Verified production facts

- 48 pages; A4 portrait (595.28 × 841.89 pt).
- Embedded fonts include Lora Regular/Bold/Italic and Asana Math. Some italic mathematical glyphs use embedded STIX General.
- On representative question pages, the dominant prose and mathematics size is approximately 9 pt. The median extracted text span size on pages inspected was 8.97 pt.
- The main text block spans approximately x=40–555 pt, giving roughly 40 pt left/right margins. Running header/footer and page number occupy modest, separate areas.
- One-column academic layout; modest bold section headings; thin horizontal question separators; small right-aligned difficulty marks; small unobtrusive page number centred at the foot.
- Diagrams are embedded in the text flow and sized to the mathematical content rather than used as decorative panels.
- The cover is restrained and typographic, with centered title and short metadata; no decorative colour system or card UI.

## Translation to the physics book

1. Use A4 portrait and reproduce the 471 Volume I page grid, typography hierarchy and restrained academic tone.
2. Target approximately 9 pt Lora body and Asana Math, then adjust only when physics notation or long statements genuinely require it. Do not enlarge type to fill a page.
3. Use the same modest running header, thin separators, small page number and restrained section hierarchy.
4. Keep figures small, uniform and low-height where the physics permits; give a more complex setup only the space it actually needs.
5. The physics workbook has no student answer-writing lines unless a particular exercise explicitly requires a graph or a constructed diagram. Do not copy exam-writing-space pages as the default workbook layout.
6. Use the user's locked difficulty scale ★, ★★, ★★★ and ★★★★★. The reference PDF's own star markings are not authority for the physics difficulty scheme.
7. Place compact answers and worked solutions immediately after each chapter, as specified in the mechanics brief. This is a content-structure rule, not something inferred from the math PDF.

## Visual inspection completed so far

- Cover page inspected.
- Representative problem pages inspected (including a text-dense page and a graph/diagram page).
- Font embedding checked with `pdffonts`.
- Remaining task: inspect all 48 pages as a full contact sheet for any reference-specific page variants before finalising the TeX template.

## Font availability note

Asana Math is installed in the current environment. Lora is embedded in the reference PDF but is not currently installed as a build font in the environment. The handoff includes font licence/setup documentation but intentionally omits the font binaries. Do not substitute another serif family in the final PDF; obtain and install a properly licensed Lora family, then verify that Lora and Asana Math are embedded in the output.
