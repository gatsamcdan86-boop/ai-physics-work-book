#!/usr/bin/env python3
"""Extract a complete, searchable inventory of the mechanics source archives."""
from __future__ import annotations
import csv, hashlib, io, os, re, shutil, sys, zipfile
from pathlib import Path
import fitz

ROOT = Path(".").resolve()
WORK = ROOT / "build" / "source_audit"
RAW = WORK / "expanded"
TEXT = WORK / "texts"
RAW.mkdir(parents=True, exist_ok=True)
TEXT.mkdir(parents=True, exist_ok=True)

ARCHIVES = [
    ROOT / "Mechanics_Masterwork_AI_Handoff_PART_1_of_2.zip",
    ROOT / "Mechanics_Masterwork_AI_Handoff_PART_2_of_2.zip",
    ROOT / "AI_Diagram_Package_Sorted.zip",
    ROOT / "home.zip",
]
EXTRA_FILES = [
    ROOT / "Mechanics_All_Provided_Questions_Rough_Draft.pdf",
    ROOT / "schaums_outline_of_college_physics.pdf",
]

records = []
errors = []
seen = set()

def safe_extract(zf: zipfile.ZipFile, target: Path):
    for info in zf.infolist():
        p = (target / info.filename).resolve()
        if not str(p).startswith(str(target.resolve()) + os.sep) and p != target.resolve():
            errors.append(f"Unsafe path skipped: {info.filename}")
            continue
        if info.is_dir():
            p.mkdir(parents=True, exist_ok=True)
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info) as src, open(p, "wb") as dst:
                shutil.copyfileobj(src, dst)

def expand_zip(path: Path, dest: Path, depth=0):
    if depth > 5:
        errors.append(f"Nested zip depth limit reached: {path}")
        return
    try:
        with zipfile.ZipFile(path) as zf:
            bad = zf.testzip()
            if bad:
                errors.append(f"Bad member in {path}: {bad}")
            safe_extract(zf, dest)
    except Exception as e:
        errors.append(f"ZIP failed {path}: {e}")

for i, z in enumerate(ARCHIVES):
    if z.exists():
        expand_zip(z, RAW / f"archive_{i+1}_{z.stem}")
for p in EXTRA_FILES:
    if p.exists():
        dst = RAW / "top_level" / p.name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, dst)

# Expand nested archives, bounded and path-safe.
for depth in range(5):
    zips = [p for p in RAW.rglob("*.zip") if p.resolve() not in seen]
    if not zips:
        break
    for z in zips:
        seen.add(z.resolve())
        expand_zip(z, z.parent / (z.stem + "_contents"), depth+1)

def stable_name(path: Path) -> str:
    rel = str(path.relative_to(RAW)).replace("\\", "/")
    digest = hashlib.sha1(rel.encode()).hexdigest()[:10]
    stem = re.sub(r"[^A-Za-z0-9._-]+", "_", rel)[:100]
    return f"{stem}_{digest}.txt"

def put_text(path: Path, body: str, kind: str, pages=""):
    out = TEXT / stable_name(path)
    out.write_text(body, encoding="utf-8", errors="replace")
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    records.append({
        "relative_path": str(path.relative_to(RAW)).replace("\\", "/"),
        "type": kind, "bytes": path.stat().st_size, "pages": pages,
        "extracted_chars": len(body), "text_file": out.name,
        "sha256": sha
    })

for p in sorted(RAW.rglob("*")):
    if not p.is_file():
        continue
    ext = p.suffix.lower()
    try:
        if ext == ".pdf":
            doc = fitz.open(p)
            pages = []
            for n, page in enumerate(doc, 1):
                txt = page.get_text("text", sort=True)
                pages.append(f"\n\n===== PAGE {n} =====\n{txt}")
            body = "\n".join(pages)
            put_text(p, body, "PDF", len(doc))
            if len(body.strip()) < max(250, len(doc)*40):
                errors.append(f"Low-text PDF (visual inspection likely needed): {p.relative_to(RAW)} ({len(doc)} pages, {len(body)} chars)")
        elif ext in {".txt", ".md", ".tex", ".csv", ".tsv", ".json", ".py", ".svg", ".xml", ".html", ".yaml", ".yml"}:
            body = p.read_text(encoding="utf-8", errors="replace")
            put_text(p, body, ext.lstrip(".").upper())
        elif ext == ".docx":
            from docx import Document
            d = Document(p)
            body = "\n".join(x.text for x in d.paragraphs)
            for table in d.tables:
                for row in table.rows:
                    body += "\n" + " | ".join(c.text for c in row.cells)
            put_text(p, body, "DOCX")
        elif ext == ".pptx":
            from pptx import Presentation
            prs = Presentation(p)
            body = []
            for si, slide in enumerate(prs.slides, 1):
                body.append(f"\n===== SLIDE {si} =====")
                for shape in slide.shapes:
                    if hasattr(shape, "text") and shape.text:
                        body.append(shape.text)
            put_text(p, "\n".join(body), "PPTX")
    except Exception as e:
        errors.append(f"Extract failed {p.relative_to(RAW)}: {type(e).__name__}: {e}")

# One combined, path-labelled corpus is convenient for semantic and editorial review.
combined = []
for meta in records:
    combined.append(f"\n\n{'='*100}\nSOURCE: {meta['relative_path']}\nTYPE: {meta['type']} | PAGES: {meta['pages']} | CHARS: {meta['extracted_chars']}\n{'='*100}\n")
    combined.append((TEXT / meta["text_file"]).read_text(encoding="utf-8", errors="replace"))
(WORK / "all_extracted_text.md").write_text("".join(combined), encoding="utf-8")
with open(WORK / "inventory.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(records[0].keys()) if records else ["relative_path"])
    w.writeheader()
    w.writerows(records)
(WORK / "extraction_warnings.txt").write_text("\n".join(errors), encoding="utf-8")
print(f"Extracted {len(records)} text-bearing files; total chars={sum(r['extracted_chars'] for r in records):,}; warnings={len(errors)}")
print(f"Expanded files={sum(1 for p in RAW.rglob('*') if p.is_file())}")
print("PDFs:")
for r in records:
    if r["type"] == "PDF":
        print(f"  {r['pages']:>4} pages | {r['extracted_chars']:>9,} chars | {r['relative_path']}")
print("WARNINGS:")
for e in errors[:80]:
    print("  " + e)
if len(errors) > 80:
    print(f"  ... and {len(errors)-80} more")
shutil.make_archive(str(WORK / "source_corpus"), "zip", WORK)
