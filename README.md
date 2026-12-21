# Fizik Tingkatan 4 KSSM — Mindmap Notes

Mindmap study notes for the KSSM Fizik Tingkatan 4 textbook (Malaysia), covering Bab 1–6.

Each chapter folder contains:

- **XMind map** (`.xmind`) — full topic tree: content sections and subtopics plus Inti Pati, Rumus & Unit, Eksperimen & Amali, Fakta Pantas, Glosari, and Soalan Ulang Kaji
- **FreeMind map** (`.mm`) — XML mindmap, importable into FreeMind or XMind
- **Printable pack** (`-print.pdf`, A4 landscape) — overview mindmap, one page per section, and an *Ulang Kaji Pantas* revision sheet
- **HTML source** (`-print.html`) — print-ready source for the PDF

## Chapters

| Bab | Tajuk | Tema | Sections | Topics | Print |
|---:|---|---|---:|---:|---|
| 01 | [Pengukuran](bab-01-pengukuran/) | Tema 1 Asas Fizik | 2 | 154 | [PDF](bab-01-pengukuran/bab-01-pengukuran-print.pdf) |
| 02 | [Daya dan Gerakan I](bab-02-daya-dan-gerakan-i/) | Tema 2 Mekanik Newton | 8 | 322 | [PDF](bab-02-daya-dan-gerakan-i/bab-02-daya-dan-gerakan-i-print.pdf) |
| 03 | [Kegravitian](bab-03-kegravitian/) | Tema 2 Mekanik Newton | 3 | 244 | [PDF](bab-03-kegravitian/bab-03-kegravitian-print.pdf) |
| 04 | [Haba](bab-04-haba/) | Tema 3 Haba | 4 | 278 | [PDF](bab-04-haba/bab-04-haba-print.pdf) |
| 05 | [Gelombang](bab-05-gelombang/) | Tema 4 Gelombang, Cahaya dan Optik | 7 | 357 | [PDF](bab-05-gelombang/bab-05-gelombang-print.pdf) |
| 06 | [Cahaya dan Optik](bab-06-cahaya-dan-optik/) | Tema 4 Gelombang, Cahaya dan Optik | 6 | 322 | [PDF](bab-06-cahaya-dan-optik/bab-06-cahaya-dan-optik-print.pdf) |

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
│   └── bab-01-pengukuran-print.html
├── bab-02-daya-dan-gerakan-i/
│   └── …
├── outlines/                    # chapter source outlines (JSON)
└── tools/                       # build, render, verify and overview scripts
```

Files follow the pattern `bab-<nn>-<slug>.{xmind,mm}` and `bab-<nn>-<slug>-print.{pdf,html}`.

## How to use

- **XMind**: open the `.xmind` file directly (XMind 2020+ / v26–27).
- **FreeMind**: open the `.mm` file in FreeMind, or import it into XMind (`File → Import → FreeMind`).
- **Print**: open `-print.pdf` and print at **100% scale**, A4 landscape (297 × 210 mm), no fit-to-page scaling. To print from a browser, open `-print.html` and use the browser's print dialog (A4 landscape, margins off, background graphics on).

## Rebuilding

Requires Python 3 with Playwright + Chromium, `xmllint`, and `pdfinfo` (Poppler).

```bash
python3 tools/build_all.py                       # rebuild and verify all 6 chapters
python3 tools/build.py outlines/bab-01-pengukuran.json
python3 tools/render_pdf.py bab-01-pengukuran/bab-01-pengukuran-print.html
python3 tools/verify.py outlines/bab-01-pengukuran.json
python3 tools/make_overview.py                   # regenerate docs/PROJECT-OVERVIEW.md
```

`tools/extract.py` extracts chapter text from the textbook PDF for outline drafting. The PDF itself is not included; pass its path explicitly:

```bash
python3 tools/extract.py --pdf "/path/to/BT FIZIK T4.pdf"
```

## Source and usage

Built from the KSSM Fizik Tingkatan 4 textbook (`BT FIZIK T4.pdf`, KPM 2019). Textbook content © Kementerian Pendidikan Malaysia; these notes are a study aid derived from the textbook for personal revision.
