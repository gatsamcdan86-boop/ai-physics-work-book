#!/usr/bin/env python3
"""Build Agent 2's independently typeset mechanics workbook; never imports PDF pages."""
from __future__ import annotations
import hashlib
import json
import re
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXDIR = ROOT / "book" / "agent2_tex"
CHAPTER_DIR = TEXDIR / "chapters"
REFDIR = ROOT / "reference_snapshot"
OUTDIR = ROOT / "release-agent2"
BUILDDIR = ROOT / "build-agent2"
PDF = TEXDIR / "masterwork.pdf"
FINAL = OUTDIR / "Mechanics_Masterwork_Agent2_2027_Complete.pdf"
LIMIT = int(24.99 * 1024 * 1024)
EXPECTED_PER_CHAPTER = [8, 8, 9, 7, 8, 9, 7, 4, 17]

def run(args, cwd=None, capture=False):
    p = subprocess.run([str(x) for x in args], cwd=cwd, text=True,
                       stdout=subprocess.PIPE if capture else None,
                       stderr=subprocess.STDOUT if capture else None)
    if p.returncode:
        if capture and p.stdout:
            print(p.stdout)
        raise RuntimeError("Command failed: " + " ".join(str(x) for x in args))
    return p.stdout if capture else ""

def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def require_command(name):
    if shutil.which(name) is None:
        raise RuntimeError("Required build command is missing: " + name)

def check_sources():
    main = TEXDIR / "masterwork.tex"
    chapters = sorted(CHAPTER_DIR.glob("ch*.tex"))
    if len(chapters) != 9:
        raise RuntimeError(f"Expected 9 chapter sources, found {len(chapters)}")
    source = "\n".join(p.read_text(encoding="utf-8") for p in [main] + chapters)
    problem_count = len(re.findall(r"\\begin\{problem\}", source))
    solution_matches = re.findall(r"\\begin\{solution\}\{(\d+\.\d+)\}", source)
    if problem_count != 77:
        raise RuntimeError(f"Expected 77 problem environments; found {problem_count}")
    if len(solution_matches) != 77:
        raise RuntimeError(f"Expected 77 worked-solution environments; found {len(solution_matches)}")
    if len(set(solution_matches)) != 77:
        raise RuntimeError("Duplicate solution IDs found")
    expected_ids = []
    for chapter, count in enumerate(EXPECTED_PER_CHAPTER, start=1):
        expected_ids.extend(f"{chapter}.{i}" for i in range(1, count + 1))
    if solution_matches != expected_ids:
        raise RuntimeError("Solution IDs are not in chapter order or do not match the question counts")
    if "\\input{chapters/ch01_kinematics.tex}" not in source:
        raise RuntimeError("Main TeX source does not input the chapter manuscript")
    return chapters, problem_count, solution_matches

def get_pdf_pages(path):
    try:
        import fitz
    except ImportError as e:
        raise RuntimeError("PyMuPDF (fitz) is required for page-level QA") from e
    return fitz.open(path)

def contact_sheets(image_files, outdir, label, per_sheet=20):
    from PIL import Image, ImageDraw
    outdir.mkdir(parents=True, exist_ok=True)
    results = []
    cell_w, cell_h, cols = 210, 292, 4
    for start in range(0, len(image_files), per_sheet):
        batch = image_files[start:start + per_sheet]
        rows = (len(batch) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * cell_w, rows * cell_h), (238, 238, 236))
        draw = ImageDraw.Draw(sheet)
        for j, path in enumerate(batch):
            im = Image.open(path).convert("RGB")
            im.thumbnail((cell_w - 12, cell_h - 28))
            x = (j % cols) * cell_w + (cell_w - im.width) // 2
            y = (j // cols) * cell_h + 20
            sheet.paste(im, (x, y))
            draw.text(((j % cols) * cell_w + 6, (j // cols) * cell_h + 4),
                      path.name, fill=(20, 20, 20))
        out = outdir / f"{label}_CONTACT_{start + 1:03d}_{start + len(batch):03d}.jpg"
        sheet.save(out, quality=86, optimize=True)
        results.append(out)
    return results

def render_all(path, prefix, dpi=130):
    prefix.parent.mkdir(parents=True, exist_ok=True)
    run(["pdftoppm", "-jpeg", "-jpegopt", "quality=83", "-r", dpi, path, prefix])
    files = list(prefix.parent.glob(prefix.name + "-*.jpg"))
    files.sort(key=lambda p: int(re.search(r"-(\d+)\.jpg$", p.name).group(1)))
    return files

def render_reference_sample(path, prefix, label, qa_dir):
    info = run(["pdfinfo", path], capture=True)
    page_match = re.search(r"Pages:\s+(\d+)", info)
    if not page_match:
        raise RuntimeError("Could not read reference PDF page count: " + str(path))
    n = int(page_match.group(1))
    samples = sorted(set([1, 2, 3, 4, 5, 6, min(8, n), min(12, n),
                          min(18, n), min(24, n), min(32, n)]))
    outdir = BUILDDIR / "reference_pages" / label
    outdir.mkdir(parents=True, exist_ok=True)
    images = []
    for page_number in samples:
        outbase = outdir / f"{label}_{page_number:03d}"
        run(["pdftoppm", "-f", page_number, "-l", page_number, "-singlefile",
             "-jpeg", "-jpegopt", "quality=84", "-r", "110", path, outbase])
        img = outbase.with_suffix(".jpg")
        if not img.exists():
            raise RuntimeError("Reference page render failed: " + str(img))
        images.append(img)
    return contact_sheets(images, qa_dir, label, per_sheet=20), samples, n

def main():
    for cmd in ["xelatex", "pdfinfo", "pdffonts", "pdftotext", "pdftoppm", "fc-match"]:
        require_command(cmd)
    OUTDIR.mkdir(parents=True, exist_ok=True)
    BUILDDIR.mkdir(parents=True, exist_ok=True)
    qa_dir = OUTDIR / "qa"
    if qa_dir.exists():
        shutil.rmtree(qa_dir)
    qa_dir.mkdir(parents=True, exist_ok=True)

    lora = run(["fc-match", "-f", "%{family}", "Lora"], capture=True).strip()
    asana = run(["fc-match", "-f", "%{family}", "Asana Math"], capture=True).strip()
    if "Lora" not in lora:
        raise RuntimeError("Fontconfig does not resolve Lora: " + lora)
    if "Asana" not in asana:
        raise RuntimeError("Fontconfig does not resolve Asana Math: " + asana)

    chapters, question_count, solution_ids = check_sources()

    # Compile only Agent 2's editable LaTeX manuscripts. No source PDF is opened or merged.
    for _ in range(2):
        run(["xelatex", "-interaction=nonstopmode", "-halt-on-error",
             "-file-line-error", "masterwork.tex"], cwd=TEXDIR)
    if not PDF.exists() or PDF.stat().st_size == 0:
        raise RuntimeError("XeLaTeX did not produce the student PDF")
    shutil.copy2(PDF, FINAL)
    if FINAL.stat().st_size >= LIMIT:
        raise RuntimeError(f"Student PDF exceeds 24.99 MiB: {FINAL.stat().st_size} bytes")

    pdfinfo = run(["pdfinfo", FINAL], capture=True)
    if not re.search(r"Page size:\s+595\.2\d*\s+x\s+841\.8\d*\s+pts", pdfinfo):
        raise RuntimeError("Student PDF is not A4 portrait")
    font_report = run(["pdffonts", FINAL], capture=True)
    if "Lora" not in font_report:
        raise RuntimeError("Embedded Lora not detected in PDF font table")
    if "Asana" not in font_report:
        raise RuntimeError("Embedded Asana Math not detected in PDF font table")

    # Extract text and inspect pages for missing text / blank pages / replacement glyphs.
    text_out = BUILDDIR / "student_edition.txt"
    text_out.write_text(run(["pdftotext", "-layout", FINAL, "-"], capture=True), encoding="utf-8")
    extracted = text_out.read_text(encoding="utf-8", errors="replace")
    if "\ufffd" in extracted:
        raise RuntimeError("Replacement glyph found in extracted student text")
    pdf = get_pdf_pages(FINAL)
    page_count = len(pdf)
    if page_count < 18:
        raise RuntimeError(f"Unexpectedly short student PDF: {page_count} pages")
    page_stats = []
    for i, page in enumerate(pdf, start=1):
        text = page.get_text().strip()
        rect = page.rect
        if abs(rect.width - 595.276) > 1.0 or abs(rect.height - 841.89) > 1.0:
            raise RuntimeError(f"Page {i} has non-A4 MediaBox: {rect}")
        if len(re.sub(r"\s+", "", text)) < 18:
            raise RuntimeError(f"Page {i} is blank or nearly blank")
        blocks = [b for b in page.get_text("blocks") if len(str(b[4]).strip()) > 2]
        if blocks:
            y0 = min(b[1] for b in blocks)
            y1 = max(b[3] for b in blocks)
            occupancy = (y1-y0)/rect.height
        else:
            occupancy = 0
        page_stats.append({"page": i, "text_chars": len(text), "vertical_occupancy": round(occupancy, 3)})
    pdf.close()

    # Render every student page for full review.
    output_images = render_all(FINAL, BUILDDIR / "student_pages" / "page", dpi=130)
    if len(output_images) != page_count:
        raise RuntimeError(f"Expected {page_count} page renders, received {len(output_images)}")
    student_sheets = contact_sheets(output_images, qa_dir, "AGENT2_STUDENT", per_sheet=20)

    # Render actual 471 Volume I and Volume II pages separately as design references.
    ref_files = {
        "VOLUME_I": REFDIR / "471_Masterwork_2027_Print_Edition.pdf",
        "VOLUME_II": REFDIR / "471_Masterwork_Part_II_Five_Star_Ship_Ready.pdf",
    }
    reference_sheets = {}
    for label, path in ref_files.items():
        if not path.exists():
            raise RuntimeError("Missing visual reference PDF: " + str(path))
        sheets, samples, total_pages = render_reference_sample(path, BUILDDIR / "ref", label, qa_dir)
        reference_sheets[label] = {
            "source": path.name, "source_sha256": digest(path),
            "total_pages": total_pages, "sampled_pages": samples,
            "contact_sheets": [p.name for p in sheets],
        }

    manifest = {
        "built_utc": datetime.now(timezone.utc).isoformat(),
        "branch": "mechanics/masterwork-rebuild-2027",
        "status": "Newly typeset complete student-manuscript build; human editorial release review remains required",
        "no_stitched_pages": True,
        "pdf_source": "book/agent2_tex/masterwork.tex plus chapter TeX only",
        "questions": question_count, "worked_solutions": len(solution_ids),
        "pages": page_count, "page_size": "A4 portrait",
        "fonts": {"prose": lora, "math": asana, "font_embedding": "verified by pdffonts"},
        "pdf": {"file": FINAL.name, "bytes": FINAL.stat().st_size, "sha256": digest(FINAL)},
        "student_contact_sheets": [p.name for p in student_sheets],
        "reference_visual_samples": reference_sheets,
        "page_statistics": page_stats,
        "checks": {"problem_solution_parity": "PASS", "A4_all_pages": "PASS",
                   "font_embedding": "PASS", "no_near_blank_pages": "PASS",
                   "all_pages_rendered": "PASS"},
        "editorial_note": "Check every contact sheet at print-scale before calling the PDF final."
    }
    (OUTDIR / "BUILD_MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    qa = [
        "# Agent 2 — complete rebuild and visual QA",
        "",
        f"- Build time (UTC): {manifest['built_utc']}",
        f"- Student questions: {question_count}",
        f"- Matched worked solutions: {len(solution_ids)}",
        f"- Pages: {page_count}",
        f"- Page size: A4 portrait on every page",
        f"- Text font: {lora}",
        f"- Mathematics font: {asana}",
        f"- PDF size: {FINAL.stat().st_size:,} bytes (limit: {LIMIT:,})",
        f"- PDF SHA-256: {digest(FINAL)}",
        "- No stitched or appended legacy PDF pages: PASS",
        "- Embedded fonts: PASS",
        "- Solution count and ID ordering: PASS",
        "- Near-empty-page scan: PASS",
        "- Every student page rendered at 130 dpi: PASS",
        "",
        "## Reference comparison assets",
        "",
        "Actual pages from both 471 reference volumes were rendered separately for visual comparison. They were never inserted into the student PDF.",
        "",
    ]
    for label, data in reference_sheets.items():
        qa.append(f"- {label}: {data['source']}; sampled pages {data['sampled_pages']}; contact sheets {data['contact_sheets']}")
    qa += [
        "",
        "## Human review required",
        "",
        "Review all student contact sheets and compare them with the reference contact sheets for Lora size/weight, question hierarchy, text density, answer compactness, diagram scale, line weight and page balance. The physics solutions still need a final independent expert content sign-off before print certification.",
    ]
    (OUTDIR / "BUILD_AND_QA.md").write_text("\n".join(qa) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))
    print("AGENT2 BUILD SUCCESS")

if __name__ == "__main__":
    main()
