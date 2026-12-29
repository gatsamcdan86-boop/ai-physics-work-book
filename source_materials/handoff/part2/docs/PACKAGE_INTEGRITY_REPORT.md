# Handoff package integrity report

## ZIP size checks

The requested maximum is 24.99 MB (24,990,000 bytes). The two ZIPs are deliberately kept below 24,900,000 bytes to leave a safety margin.

Final ZIP sizes are reported in the message accompanying the download links; re-check sizes if files are modified after handoff.

## Legacy archive page integrity

The original 283-page `Mechanics_Masterwork_Current_Consolidated_Archive_2027.pdf` was split into seven page-range PDFs. Every page was compared against the same page in the original using PyMuPDF:

- page counts checked;
- page rectangle (A4 page size) checked;
- extracted page text compared exactly, page by page;
- total page count verified as 283;
- first and last pages of each split PDF were rendered and visually reviewed together in a contact sheet.

The split PDFs preserve page sequence and page content. Reassembly may not be byte-for-byte identical to the original PDF file because the PDF was re-saved into separate parts, but the pages and page order are preserved.

## ZIP checks

- Both ZIP files were opened and tested with `ZipFile.testzip()`.
- No ZIP member returned a CRC error.
- No `.ttf`, `.otf`, `.woff`, or `.woff2` font binaries are present.
- Every member path is within the `Mechanics_Masterwork_Handoff/` root directory.

## Reference PDF metadata

| PDF | Pages | Page size |
|---|---:|---|
| 371 Prestige 2027 | 56 | A4 |
| 471 Masterwork Volume I | 48 | A4 |
| 471 Masterwork Part II Five-Star | 50 | A4 |
| Consolidated mechanics archive | 283 | A4; distributed as seven split PDF files |

The 471 Volume I PDF's embedded font table contains Lora and Asana Math. This confirms the correct visual/font reference from the PDF itself.

## Important limitations

- The GitHub diagram ZIP binary is referenced but not bundled because the available endpoint returned 404 when retrieving the binary. Its commit metadata and exact file URLs are included.
- The complete Schaum's Outline book is not bundled; only its user-supplied source URL and permitted pedagogical use are recorded.
- Font binaries are not included; licence/setup documentation is included.
- The package does not certify the inherited 829 prompts or the old answer key. The legacy PDF itself warns that inherited answers have not all been re-audited.
