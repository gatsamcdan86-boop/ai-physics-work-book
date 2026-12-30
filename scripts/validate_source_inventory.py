#!/usr/bin/env python3
"""Validate a structured source bank without copying third-party text into this repo."""
import argparse, csv, pathlib
p = argparse.ArgumentParser()
p.add_argument("source_csv", help="Path to the separately held structured source CSV")
p.add_argument("--expected", type=int, default=142)
p.add_argument("--expected-figures", type=int, default=79)
a = p.parse_args()
rows = list(csv.DictReader(pathlib.Path(a.source_csv).open(encoding="utf-8-sig")))
ids = [r["id"] for r in rows]
assert len(rows) == a.expected, f"Expected {a.expected} source candidates, found {len(rows)}"
assert len(ids) == len(set(ids)), "Duplicate source IDs found"
figures = [r for r in rows if r["diagram_required"].lower() == "true"]
assert len(figures) == a.expected_figures, f"Expected {a.expected_figures} figure-dependent candidates, found {len(figures)}"
assert all(r["text"].strip() for r in rows), "Empty problem statement found"
print(f"PASS: {len(rows)} source candidates; {len(figures)} figure-dependent; unique IDs; non-empty statements")
