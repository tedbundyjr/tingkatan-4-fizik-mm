#!/usr/bin/env python3
"""Extract chapter page slices from the Fizik Tingkatan 4 textbook PDF.

Usage:
  python3 tools/extract.py                 # all chapters -> /tmp/fizik-t4/bab-N.txt
  python3 tools/extract.py --chapter 1     # one chapter
  python3 tools/extract.py --chapter 1 --out /tmp/fizik-t4/custom.txt
"""
import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = Path("/tmp/fizik-t4")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapter", type=int, default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--pdf", default=None, help="path to the textbook PDF (defaults to source_pdf in chapters.json)")
    args = ap.parse_args()

    cfg = json.loads((ROOT / "tools" / "chapters.json").read_text())
    pdf = args.pdf or cfg["source_pdf"]
    WORK.mkdir(parents=True, exist_ok=True)
    chapters = cfg["chapters"]
    if args.chapter is not None:
        chapters = [c for c in chapters if c["chapter"] == args.chapter]
        if not chapters:
            raise SystemExit(f"unknown chapter {args.chapter}")

    for ch in chapters:
        a, b = ch["pages"]
        chunks = []
        for pg in range(a, b + 1):
            t = subprocess.run(
                ["pdftotext", "-layout", "-f", str(pg), "-l", str(pg), pdf, "-"],
                capture_output=True, text=True, check=True,
            ).stdout
            chunks.append(f"===== PDF PAGE {pg} =====\n{t}")
        out = Path(args.out) if args.out else WORK / f"bab-{ch['chapter']}.txt"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("\n".join(chunks))
        print(f"bab-{ch['chapter']} pages {a}-{b} -> {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
