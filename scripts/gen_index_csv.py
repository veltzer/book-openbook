""" Generate a forScore-compatible index.csv from a built book PDF.

forScore (https://forscore.co/) imports an ``index.csv`` and turns each row
into a bookmark, so a musician who loads the OpenBook PDF on an iPad lands on
any tune with a couple of taps. See book-openbook issue #121.

The CSV columns are exactly what forScore expects::

    Title,Book Name,Start Page,End Page,Composer
    All The Things You Are,OpenBook,18,18,"J.Kern, O.Hammerstein"

The titles and composers come from the ``\\tocItem`` lines of the book's
LilyPond source, and the start pages from the links of the PDF's table of
contents, which LilyPond makes in the same order: two per tune, one on the
title and one on the page number. The rendered text of the table of contents
is not used: a long entry wraps or runs into its page number there, and what
Hebrew titles come out as depends on the fonts of the machine. A tune's end
page is the next tune's start page minus one (the last tune runs to the final
page of the book). The Book Name is taken from the PDF's basename so the same
script serves openbook, israeli, etc.

Usage (wired into rsconstruct as an explicit processor):
    python -m scripts.gen_index_csv --inputs <book.pdf> <book.ly> --output-files <index.csv>
"""

import argparse
import csv
import re
import subprocess
import sys
from pathlib import Path

from pypdf import PdfReader

# The table of contents entry of one tune in the book's source.
_TOC_ITEM = re.compile(r'^\\tocItem \\markup "(?P<body>.*)"$', re.MULTILINE)
# LilyPond links both the title and the page number of an entry.
_LINKS_PER_TUNE = 2


def pdf_page_count(pdf: Path) -> int:
    """ Total number of pages in the PDF, via pdfinfo. """
    out = subprocess.run(
        ["pdfinfo", str(pdf)], capture_output=True, text=True, check=True
    ).stdout
    for line in out.splitlines():
        if line.startswith("Pages:"):
            return int(line.split(":", 1)[1].strip())
    raise ValueError(f"pdfinfo reported no page count for {pdf}")


def toc_bodies(source: Path) -> list[str]:
    """ The "Title / Composer" text of every tune, in book order. """
    text = source.read_text(encoding="utf-8")
    return [
        re.sub(r"\\(.)", r"\1", match.group("body"))
        for match in _TOC_ITEM.finditer(text)
    ]


def link_pages(pdf: Path) -> list[int]:
    """ The 1-based target page of every internal link of *pdf*, in order.

    The only internal links of a book are those of its table of contents. """
    reader = PdfReader(str(pdf))
    numbers: dict[int, int] = {}
    for number, page in enumerate(reader.pages, start=1):
        if page.indirect_reference is not None:
            numbers[page.indirect_reference.idnum] = number
    targets: list[int] = []
    for page in reader.pages:
        for ref in page.get("/Annots", []):
            annot = ref.get_object()
            dest = annot.get("/Dest")
            if dest is None and "/A" in annot:
                # merge_chunks writes the links as GoTo actions
                dest = annot["/A"].get_object().get("/D")
            if dest is not None:
                targets.append(numbers[dest.get_object()[0].idnum])
    return targets


def split_title_composer(body: str) -> tuple[str, str]:
    """ Split a TOC entry body "Title / Composer, Composer" into the two.

    A tune with no composer keeps an empty composer field. """
    if " / " in body:
        title, composer = body.split(" / ", 1)
        return title.strip(), composer.strip()
    return body.strip(), ""


def parse_toc(pdf: Path, source: Path) -> list[tuple[str, str, int]]:
    """ Return (title, composer, start_page) for every tune, in book order. """
    bodies = toc_bodies(source)
    targets = link_pages(pdf)
    starts = targets[::_LINKS_PER_TUNE]
    if targets != [start for start in starts for _ in range(_LINKS_PER_TUNE)]:
        raise ValueError(f"the table of contents links of {pdf} do not come in pairs")
    if len(starts) != len(bodies):
        raise ValueError(
            f"{source} has {len(bodies)} tunes but the table of contents of {pdf} links {len(starts)}"
        )
    return [
        (*split_title_composer(body), start)
        for body, start in zip(bodies, starts, strict=True)
    ]


def build_rows(pdf: Path, source: Path, book_name: str) -> list[dict[str, object]]:
    """ Turn the parsed TOC into forScore rows with start and end pages. """
    entries = parse_toc(pdf, source)
    if not entries:
        raise ValueError(f"parsed no tunes from the TOC of {pdf}")
    total = pdf_page_count(pdf)
    rows: list[dict[str, object]] = []
    for index, (title, composer, start) in enumerate(entries):
        # End page is the page before the next tune starts; the last tune
        # runs to the end of the book.
        end = entries[index + 1][2] - 1 if index + 1 < len(entries) else total
        # a single-page tune whose successor starts on the same page
        end = max(end, start)
        rows.append(
            {
                "Title": title,
                "Book Name": book_name,
                "Start Page": start,
                "End Page": end,
                "Composer": composer,
            }
        )
    return rows


def write_csv(rows: list[dict[str, object]], out: Path) -> None:
    """ Write the rows as forScore's index.csv (quoting only where needed). """
    out.parent.mkdir(parents=True, exist_ok=True)
    fields = ["Title", "Book Name", "Start Page", "End Page", "Composer"]
    with open(out, "w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def book_inputs(inputs: list[str]) -> tuple[Path, Path]:
    """ The book's PDF and LilyPond source among the --inputs. """
    pdfs = [Path(p) for p in inputs if p.endswith(".pdf")]
    sources = [Path(p) for p in inputs if p.endswith(".ly")]
    if len(pdfs) != 1 or len(sources) != 1:
        raise ValueError(f"expected exactly one .pdf and one .ly input, got {inputs}")
    return pdfs[0], sources[0]


def generate_one(pdf: Path, source: Path, out: Path) -> None:
    """ Generate one book's forScore index.csv. """
    # Book Name is the PDF stem, capitalised the way OpenBook presents it.
    stem = pdf.stem
    book_name = "OpenBook" if stem == "openbook" else stem
    rows = build_rows(pdf, source, book_name)
    write_csv(rows, out)
    print(f"wrote {len(rows)} tunes to {out}")


def main() -> None:
    """ main entry point """
    argv = sys.argv[1:]
    if argv and not argv[0].startswith("-"):
        # rsconstruct generator contract: (input.pdf, output.csv) pairs,
        # reading each book's sibling .ly source.
        if len(argv) % 2 != 0:
            raise SystemExit(f"usage: {sys.argv[0]} in.pdf out.csv [in2.pdf out2.csv ...]")
        for pdf_arg, out_arg in zip(argv[::2], argv[1::2], strict=False):
            pdf = Path(pdf_arg)
            generate_one(pdf, pdf.with_suffix(".ly"), Path(out_arg))
        return

    parser = argparse.ArgumentParser(description="Generate a forScore index.csv from a book PDF")
    parser.add_argument("--inputs", nargs="+", required=True, help="the built book PDF and its .ly source")
    parser.add_argument(
        "--output-files", nargs="+", required=True, dest="output_files", help="the index.csv to write"
    )
    args = parser.parse_args(argv)
    pdf, source = book_inputs(args.inputs)
    generate_one(pdf, source, Path(args.output_files[0]))


if __name__ == "__main__":
    main()
