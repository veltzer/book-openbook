#!/usr/bin/env python

"""
Engrave any book from its rendered LilyPond source, splitting it into
chunks automatically so LilyPond never runs out of memory.

Why: LilyPond keeps every score of a book in memory until it has broken
the whole book into pages (5 to 10MB per tune), so large books like the
openbook (4,100+ tunes) and folk book (9,600+ tunes) get OOM-killed if
engraved in a single LilyPond run. This script splits any rendered book
(<book>.ly) into balanced chunks of at most MAX_CHUNK_TUNES tunes,
engraves each piece in its own LilyPond run inside a scratch directory,
and merges them into the final book PDF with working internal TOC links:

    front_probe   title page + table of contents with placeholder page
                  numbers, engraved to learn how many pages the front
                  matter takes
    c00 .. cNN    consecutive runs of tunes, each starting right after
                  the previous piece's last page and reporting each
                  tune's start page via src/include/chunked.ly.tera
    front         the real front matter with actual page numbers, linked
                  to internal pages when merged

Invoked per the rsconstruct generator-processor contract with (input,
output) pairs:

    python -m scripts.engrave_book in1.ly out1.pdf [in2.ly out2.pdf ...]

Because each book is one generator product (1 .ly -> 1 .pdf, batch=false),
rsconstruct runs all books in parallel, caches each book independently,
and needs zero per-book or per-chunk stanzas in rsconstruct.toml.
"""

import os
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject, DictionaryObject, NameObject

CHUNKED_LY = Path("src/include/chunked.ly.tera")

# Most tunes engraved in a single LilyPond process (~5-10MB per tune keeps
# each run comfortably under 2.5GB).
MAX_CHUNK_TUNES = 250

# Exact markers emitted by src/include/common.ly.weave into every book .ly.
BOOK_HEADER = "% book header\n"
LOOP_MARKER = "% from here everything needs to go into a loop\n"
TUNE_MARKER = "% a tune that writes scores of its own (an Own part) asks this before it\n"
FOOTER_MARKER = "% book footer\n"
TOC_LINE = "\\markuplist \\table-of-contents\n"

# Tunes are bookparts and every bookpart starts a page, so print page
# numbers on a chunk's first page just like the rest.
CHUNK_PAPER = "\\paper { print-first-page-number = ##t }\n"
PROBE_PAGE = "999"
URI_PREFIX = "chunkpage:"

RE_TOC_ITEM = re.compile(r'^\\tocItem \\markup "(.*)"$', re.MULTILINE)
RE_LABEL_LINE = re.compile(r"^tune(\d+) (\d+)$")


@dataclass(frozen=True)
class BookParts:
    """ A rendered book .ly split into its reusable pieces. """

    preamble: str
    front_matter: str
    tunes: list[str]
    tocnames: list[str]
    footer: str


def split_chunks[T](items: list[T], count: int) -> list[list[T]]:
    """ Cut items into count consecutive runs of near-equal length. """
    if count < 1 or len(items) < count:
        raise ValueError(f"cannot split {len(items)} items into {count} chunks")
    base, extra = divmod(len(items), count)
    chunks: list[list[T]] = []
    start = 0
    for index in range(count):
        end = start + base + (1 if index < extra else 0)
        chunks.append(items[start:end])
        start = end
    return chunks


def chunk_count(tunes: int, max_chunk_tunes: int = MAX_CHUNK_TUNES) -> int:
    """ Minimum number of chunks so no chunk exceeds max_chunk_tunes. """
    if tunes < 1:
        raise ValueError(f"a book needs at least one tune, got {tunes}")
    return max(1, -(-tunes // max_chunk_tunes))


def split_book_ly(text: str) -> BookParts:
    """ Split a rendered book .ly into preamble, front matter, tunes, TOC names, and footer. """
    for marker in (BOOK_HEADER, LOOP_MARKER, FOOTER_MARKER, TOC_LINE):
        count = text.count(marker)
        if count != 1:
            raise ValueError(f"expected exactly one {marker!r} in book .ly, found {count}")
    header_pos = text.index(BOOK_HEADER)
    loop_pos = text.index(LOOP_MARKER)
    footer_pos = text.index(FOOTER_MARKER)
    if not (header_pos < loop_pos < footer_pos):
        raise ValueError("book .ly markers are out of order")

    preamble = text[:header_pos]
    front_matter = text[header_pos:loop_pos]
    loop_body = text[loop_pos + len(LOOP_MARKER):footer_pos]
    footer = text[footer_pos:]

    raw_parts = loop_body.split(TUNE_MARKER)
    tunes = [TUNE_MARKER + part for part in raw_parts[1:]]
    if not tunes:
        raise ValueError("no tunes found in book .ly")

    tocnames: list[str] = []
    for tune in tunes:
        matches = RE_TOC_ITEM.findall(tune)
        if len(matches) != 1:
            raise ValueError(f"expected exactly one \\tocItem in tune block, found {len(matches)}")
        tocnames.append(matches[0])

    return BookParts(
        preamble=preamble,
        front_matter=front_matter,
        tunes=tunes,
        tocnames=tocnames,
        footer=footer,
    )


def scheme_string(text: str) -> str:
    """ A Scheme string literal holding an already-escaped LilyPond tocname. """
    return '"' + text + '"'


def build_front_ly(parts: BookParts, chunked_ly: str, pages: list[str]) -> str:
    """ Build the front-matter .ly with static TOC entries pointing at pages. """
    entries = "".join(
        f"\n\t({scheme_string(name)} {scheme_string(page)})"
        for name, page in zip(parts.tocnames, pages, strict=True)
    )
    toc = "\\markuplist \\static-table-of-contents #'(" + entries + "\n)\n"
    front = parts.front_matter.replace(TOC_LINE, toc, 1)
    return parts.preamble + "\n" + chunked_ly + "\n" + front + parts.footer


def build_chunk_ly(parts: BookParts, chunked_ly: str, chunk_tunes: list[str]) -> str:
    """ Build one tune chunk's .ly (no title page or TOC). """
    return (
        parts.preamble
        + "\n"
        + chunked_ly
        + "\n"
        + CHUNK_PAPER
        + "".join(chunk_tunes)
        + parts.footer
    )


def read_labels(labels: Path, tunes: int) -> list[str]:
    """ Read start pages of a chunk's tunes from its .labels report. """
    pages: dict[int, str] = {}
    for line in labels.read_text(encoding="utf-8").splitlines():
        match = RE_LABEL_LINE.match(line)
        if match is None:
            raise ValueError(f"{labels}: unexpected line {line!r}")
        pages[int(match.group(1))] = match.group(2)
    if sorted(pages) != list(range(1, tunes + 1)):
        raise ValueError(f"{labels}: expected pages for tunes 1..{tunes}, got {sorted(pages)}")
    return [pages[index] for index in range(1, tunes + 1)]


def run_lilypond(source: Path, base: Path, first_page: int, *, need_labels: bool) -> tuple[Path, Path | None]:
    """ Run LilyPond on one piece and return (pdf_path, labels_path_or_None). """
    pdf = base.with_suffix(".pdf")
    labels = base.with_suffix(".labels")
    command = ["lilypond", "--pdf", "-o", str(base), str(source)]
    env = {**os.environ, "CHUNK_FIRST_PAGE": str(first_page)}
    result = subprocess.run(command, capture_output=True, text=True, check=False, env=env)
    expected = [pdf] + ([labels] if need_labels else [])
    missing = [p for p in expected if not p.is_file()]
    if result.returncode != 0 or missing:
        sys.stderr.write(result.stdout)
        sys.stderr.write(result.stderr)
        raise RuntimeError(f"[{' '.join(command)}] failed (rc={result.returncode}, missing={missing})")
    return pdf, (labels if need_labels else None)


def link_toc(writer: PdfWriter, front_pages: int) -> int:
    """ Convert chunkpage:<N> URI links in the front matter into internal GoTo links. """
    converted = 0
    for page in writer.pages[:front_pages]:
        for ref in page.get("/Annots", []):
            annot = ref.get_object()
            action = annot.get("/A")
            if action is None:
                continue
            uri = action.get_object().get("/URI")
            if uri is None or not str(uri).startswith(URI_PREFIX):
                continue
            target = int(str(uri)[len(URI_PREFIX):])
            if not 1 <= target <= len(writer.pages):
                raise ValueError(f"table of contents links to page {target} of {len(writer.pages)}")
            annot[NameObject("/A")] = DictionaryObject({
                NameObject("/S"): NameObject("/GoTo"),
                NameObject("/D"): ArrayObject([
                    writer.pages[target - 1].indirect_reference,
                    NameObject("/Fit"),
                ]),
            })
            converted += 1
    return converted


def engrave_book(source: Path, output_pdf: Path) -> None:
    """ Engrave one book .ly into output_pdf using automatic chunking. """
    parts = split_book_ly(source.read_text(encoding="utf-8"))
    chunked_ly = CHUNKED_LY.read_text(encoding="utf-8")
    n_chunks = chunk_count(len(parts.tunes))
    chunks = split_chunks(parts.tunes, n_chunks)

    with tempfile.TemporaryDirectory(prefix=f"engrave_{source.stem}.") as scratch_name:
        scratch = Path(scratch_name)

        # 1. Probe front matter to learn its exact page count.
        probe_ly = scratch / "front_probe.ly"
        probe_ly.write_text(
            build_front_ly(parts, chunked_ly, [PROBE_PAGE] * len(parts.tunes)),
            encoding="utf-8",
        )
        probe_pdf, _ = run_lilypond(probe_ly, scratch / "front_probe", 1, need_labels=False)
        probe_pages = len(PdfReader(str(probe_pdf)).pages)

        # 2. Engrave chunks sequentially, passing each chunk's starting page number.
        next_page = 1 + probe_pages
        chunk_pdfs: list[tuple[Path, int]] = []
        all_pages: list[str] = []
        for idx, chunk_tunes in enumerate(chunks):
            name = f"c{idx:02}"
            chunk_ly = scratch / f"{name}.ly"
            chunk_ly.write_text(build_chunk_ly(parts, chunked_ly, chunk_tunes), encoding="utf-8")
            chunk_pdf, labels_path = run_lilypond(chunk_ly, scratch / name, next_page, need_labels=True)
            assert labels_path is not None
            all_pages.extend(read_labels(labels_path, len(chunk_tunes)))
            pages_in_chunk = len(PdfReader(str(chunk_pdf)).pages)
            next_page += pages_in_chunk
            chunk_pdfs.append((chunk_pdf, next_page))

        # 3. Engrave the real front matter with the resolved page numbers.
        front_ly = scratch / "front.ly"
        front_ly.write_text(build_front_ly(parts, chunked_ly, all_pages), encoding="utf-8")
        front_pdf, _ = run_lilypond(front_ly, scratch / "front", 1, need_labels=False)
        front_pages = len(PdfReader(str(front_pdf)).pages)
        if front_pages != probe_pages:
            raise ValueError(
                f"{source}: front matter takes {front_pages} pages but chunks were numbered "
                f"for {probe_pages}; table of contents would be wrong"
            )

        # 4. Merge front matter + chunks and rewrite TOC links to internal GoTo links.
        writer = PdfWriter()
        writer.append(PdfReader(str(front_pdf)))
        for chunk_pdf, expected_next in chunk_pdfs:
            start = len(writer.pages) + 1
            writer.append(PdfReader(str(chunk_pdf)))
            if expected_next != len(writer.pages) + 1:
                raise ValueError(
                    f"{chunk_pdf} lands on pages {start}-{len(writer.pages)} "
                    f"but was engraved to end before page {expected_next}"
                )
        links = link_toc(writer, front_pages)
        if links == 0:
            raise ValueError(f"no {URI_PREFIX} links found in the table of contents of {source}")

        output_pdf.parent.mkdir(parents=True, exist_ok=True)
        tmp_out = output_pdf.with_suffix(".pdf.tmp")
        with open(tmp_out, "wb") as stream:
            writer.write(stream)
        tmp_out.replace(output_pdf)


def main() -> int:
    """ main entry point """
    args = sys.argv[1:]
    if not args or len(args) % 2 != 0:
        print(f"usage: {sys.argv[0]} input.ly output.pdf [input2.ly output2.pdf ...]", file=sys.stderr)
        return 1
    for source, output in zip(args[::2], args[1::2], strict=False):
        engrave_book(Path(source), Path(output))
    return 0


if __name__ == "__main__":
    sys.exit(main())
