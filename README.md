# Fizik Tingkatan 4 KSSM — Mindmap Notes

Mindmap study notes for the KSSM Fizik Tingkatan 4 textbook (Malaysia), covering Bab 1–6.

**Release:** [v1.0](CHANGELOG.md) — initial public release.

Each chapter folder contains:

- **XMind map** (`.xmind`) — full topic tree: content sections and subtopics plus Inti Pati, Rumus & Unit, Eksperimen & Amali, Fakta Pantas, Glosari, and Soalan Ulang Kaji
- **FreeMind map** (`.mm`) — XML mindmap, importable into FreeMind or XMind
- **Printable pack** (`-print.pdf`, A4 landscape) — overview mindmap, one page per section, and an *Ulang Kaji Pantas* revision sheet
- **Black & white print pack** (`-print-bw.pdf`) — same layout, grayscale-optimised for mono laser printers (solid black root, dark-gray branch bars, white leaf cards, no colour tints)
- **HTML sources** (`-print.html`, `-print-bw.html`) — print-ready sources for the PDFs

## Chapters

| Bab | Tajuk | Tema | Sections | Topics | Print | B&W |
|---:|---|---|---:|---:|---|---|
| 01 | [Pengukuran](bab-01-pengukuran/) | Tema 1 Asas Fizik | 2 | 154 | [PDF](bab-01-pengukuran/bab-01-pengukuran-print.pdf) | [PDF](bab-01-pengukuran/bab-01-pengukuran-print-bw.pdf) |
| 02 | [Daya dan Gerakan I](bab-02-daya-dan-gerakan-i/) | Tema 2 Mekanik Newton | 8 | 322 | [PDF](bab-02-daya-dan-gerakan-i/bab-02-daya-dan-gerakan-i-print.pdf) | [PDF](bab-02-daya-dan-gerakan-i/bab-02-daya-dan-gerakan-i-print-bw.pdf) |
| 03 | [Kegravitian](bab-03-kegravitian/) | Tema 2 Mekanik Newton | 3 | 244 | [PDF](bab-03-kegravitian/bab-03-kegravitian-print.pdf) | [PDF](bab-03-kegravitian/bab-03-kegravitian-print-bw.pdf) |
| 04 | [Haba](bab-04-haba/) | Tema 3 Haba | 4 | 278 | [PDF](bab-04-haba/bab-04-haba-print.pdf) | [PDF](bab-04-haba/bab-04-haba-print-bw.pdf) |
| 05 | [Gelombang](bab-05-gelombang/) | Tema 4 Gelombang, Cahaya dan Optik | 7 | 357 | [PDF](bab-05-gelombang/bab-05-gelombang-print.pdf) | [PDF](bab-05-gelombang/bab-05-gelombang-print-bw.pdf) |
| 06 | [Cahaya dan Optik](bab-06-cahaya-dan-optik/) | Tema 4 Gelombang, Cahaya dan Optik | 6 | 322 | [PDF](bab-06-cahaya-dan-optik/bab-06-cahaya-dan-optik-print.pdf) | [PDF](bab-06-cahaya-dan-optik/bab-06-cahaya-dan-optik-print-bw.pdf) |

Total: **1,677 topics** across **76 A4 landscape pages**.

See [docs/PROJECT-OVERVIEW.md](docs/PROJECT-OVERVIEW.md) for the full section list and file links per chapter.

## Repository layout

```text
.
├── README.md
├── docs/
│   └── PROJECT-OVERVIEW.md
├── bab-01-pengukuran/
│   ├── bab-01-pengukuran.xmind
│   ├── bab-01-pengukuran.mm
│   ├── bab-01-pengukuran-print.pdf
│   ├── bab-01-pengukuran-print-bw.pdf
│   ├── bab-01-pengukuran-print.html
│   └── bab-01-pengukuran-print-bw.html
├── bab-02-daya-dan-gerakan-i/
│   └── …
├── outlines/                    # chapter source outlines (JSON)
└── tools/                       # build, render, verify, overview and B&W scripts
```

Files follow the pattern `bab-<nn>-<slug>.{xmind,mm}` and `bab-<nn>-<slug>-print{,-bw}.{pdf,html}`.

## How to use

- **XMind**: open the `.xmind` file directly (XMind 2020+ / v26–27).
- **FreeMind**: open the `.mm` file in FreeMind, or import it into XMind (`File → Import → FreeMind`).
- **Print (colour)**: open `-print.pdf` and print at **100% scale**, A4 landscape (297 × 210 mm), no fit-to-page scaling. To print from a browser, open `-print.html` and use the browser's print dialog (A4 landscape, margins off, background graphics on).
- **Print (black & white)**: open `-print-bw.pdf` — same pages and layout, tuned for mono printers (black root, dark-gray branches, white leaf cards, black text, no colour tints).

## Rebuilding

Requires Python 3 with Playwright + Chromium, `xmllint`, and `pdfinfo` (Poppler).

```bash
python3 tools/build_all.py                       # rebuild and verify all 6 chapters
python3 tools/build.py outlines/bab-01-pengukuran.json
python3 tools/render_pdf.py bab-01-pengukuran/bab-01-pengukuran-print.html
python3 tools/verify.py outlines/bab-01-pengukuran.json
python3 tools/make_overview.py                   # regenerate docs/PROJECT-OVERVIEW.md
python3 tools/make_bw.py                         # regenerate the B&W print packs
```

`tools/make_bw.py` rewrites each `-print.html` to the grayscale palette and renders `-print-bw.pdf` with the same A4 landscape settings (requires Playwright Chromium and `pdfinfo`).

`tools/extract.py` extracts chapter text from the textbook PDF for outline drafting. The PDF itself is not included; pass its path explicitly:

```bash
python3 tools/extract.py --pdf "/path/to/BT FIZIK T4.pdf"
```

## Source and usage

Built from the KSSM Fizik Tingkatan 4 textbook (`BT FIZIK T4.pdf`, KPM 2019). Textbook content © Kementerian Pendidikan Malaysia; these notes are a study aid derived from the textbook for personal revision.
