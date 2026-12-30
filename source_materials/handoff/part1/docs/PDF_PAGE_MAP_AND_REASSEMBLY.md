# Consolidated archive page map and reassembly instructions

The original user-supplied `Mechanics_Masterwork_Current_Consolidated_Archive_2027.pdf` is 283 A4 pages and 54,604,269 bytes. It exceeds the 24.99 MB upload/download cap, so it has been split into seven page-preserving PDF parts and placed across ZIP parts 1 and 2.

## Split files and page ranges

| Split PDF | Original PDF pages | Page count | Included in |
|---|---:|---:|---|
| `CORE_PART_A_PAGES_001-096.pdf` | 1–96 | 96 | ZIP 1 |
| `CORE_PART_B_PAGES_097-191.pdf` | 97–191 | 95 | ZIP 2 |
| `PART_II_ADVANCED_PAGES_192-220.pdf` | 192–220 | 29 | ZIP 2 |
| `INTEGRATED_CHALLENGES_PAGES_221-235.pdf` | 221–235 | 15 | ZIP 2 |
| `ADDITIONAL_CHALLENGES_PAGES_236-259.pdf` | 236–259 | 24 | ZIP 2 |
| `142_COMPANION_BANK_PAGES_260-278.pdf` | 260–278 | 19 | ZIP 2 |
| `APPLIED_MECHANICS_PAGES_279-283.pdf` | 279–283 | 5 | ZIP 2 |

The first two split files reconstruct the original archive's core section pages 1–191. The remaining five split files reconstruct pages 192–283. No page range is intentionally omitted.

## Reassemble the exact 283-page page sequence

After extracting both ZIPs into a single directory, run:

```bash
pdfunite \
  CORE_PART_A_PAGES_001-096.pdf \
  CORE_PART_B_PAGES_097-191.pdf \
  PART_II_ADVANCED_PAGES_192-220.pdf \
  INTEGRATED_CHALLENGES_PAGES_221-235.pdf \
  ADDITIONAL_CHALLENGES_PAGES_236-259.pdf \
  142_COMPANION_BANK_PAGES_260-278.pdf \
  APPLIED_MECHANICS_PAGES_279-283.pdf \
  Mechanics_Masterwork_Current_Consolidated_Archive_2027_REASSEMBLED.pdf
```

Or use Python/PyMuPDF to insert the pages in the same order. The reassembled PDF will preserve the page sequence and content, but it need not be byte-for-byte identical to the original container file because the pages were re-saved as separate PDFs.

## Important caution

The consolidated archive opening page says that it is a broad working archive and does not claim every inherited numerical answer is independently re-audited. It is a source collection/reference, not an approved final edition.
