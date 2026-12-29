"""
Tests for automatic chunked book engraving (scripts/engrave_book.py).
"""

from typing import TYPE_CHECKING

import pytest

if TYPE_CHECKING:
    from pathlib import Path

from scripts.engrave_book import (
    BOOK_HEADER,
    CHUNK_PAPER,
    FOOTER_MARKER,
    LOOP_MARKER,
    TOC_LINE,
    TUNE_MARKER,
    build_chunk_ly,
    build_front_ly,
    chunk_count,
    read_labels,
    scheme_string,
    split_book_ly,
    split_chunks,
)


def sample_book_ly(titles: list[str]) -> str:
    """ Minimal rendered book .ly matching src/include/common.ly.weave's layout. """
    preamble = '\\version "2.24.4"\n\\paper {}\n'
    front = (
        BOOK_HEADER
        + "\\bookpart { \\markup { \"Title Page\" } }\n"
        + TOC_LINE
        + "\\pageBreak\n\n"
    )
    tunes = "".join(
        TUNE_MARKER
        + f'\\bookpart {{\n\\tocItem \\markup "{title}"\n\\score {{ {{ c\'4 }} }}\n}}\n'
        for title in titles
    )
    footer = FOOTER_MARKER + "% end\n"
    return preamble + front + LOOP_MARKER + tunes + footer


def test_chunk_count_scales_automatically() -> None:
    """ chunk_count never exceeds max_chunk_tunes per chunk """
    assert chunk_count(1, 250) == 1
    assert chunk_count(250, 250) == 1
    assert chunk_count(251, 250) == 2
    assert chunk_count(1000, 250) == 4
    with pytest.raises(ValueError, match="at least one tune"):
        chunk_count(0, 250)


def test_split_chunks_is_contiguous_and_balanced() -> None:
    """ chunks keep book order and differ in length by at most one """
    items = list(range(10))
    assert split_chunks(items, 3) == [[0, 1, 2, 3], [4, 5, 6], [7, 8, 9]]


def test_split_chunks_rejects_too_many_chunks() -> None:
    """ every chunk must hold at least one item """
    with pytest.raises(ValueError, match="cannot split 2 items into 3"):
        split_chunks([1, 2], 3)


def test_split_book_ly_extracts_tunes_and_tocnames() -> None:
    """ splitting a rendered book preserves every tune and TOC entry in order """
    titles = ["Alpha / Composer A", 'The \\"Medic\\" Theme / Composer B', "Gamma"]
    parts = split_book_ly(sample_book_ly(titles))
    assert len(parts.tunes) == 3
    assert parts.tocnames == titles
    assert "\\version" in parts.preamble
    assert TOC_LINE in parts.front_matter
    assert FOOTER_MARKER in parts.footer


def test_build_front_ly_replaces_toc_with_static_entries() -> None:
    """ front matter carries static-table-of-contents with exact page numbers """
    parts = split_book_ly(sample_book_ly(["Tune One / A", "Tune Two / B"]))
    front = build_front_ly(parts, "% chunked\n", ["3", "5"])
    assert TOC_LINE not in front
    assert "\\markuplist \\static-table-of-contents #'(" in front
    assert '("Tune One / A" "3")' in front
    assert '("Tune Two / B" "5")' in front
    assert "% chunked\n" in front


def test_build_chunk_ly_omits_title_page_and_keeps_tunes() -> None:
    """ chunk .ly has chunked support and CHUNK_PAPER but no title page """
    parts = split_book_ly(sample_book_ly(["Tune One", "Tune Two", "Tune Three"]))
    chunk = build_chunk_ly(parts, "% chunked\n", parts.tunes[:2])
    assert CHUNK_PAPER in chunk
    assert "Title Page" not in chunk
    assert "Tune One" in chunk
    assert "Tune Two" in chunk
    assert "Tune Three" not in chunk


def test_scheme_string_keeps_lilypond_escapes() -> None:
    """ already-escaped tocname goes into Scheme unchanged """
    assert scheme_string('The \\"Medic\\" Theme') == '"The \\"Medic\\" Theme"'


def test_read_labels(tmp_path: Path) -> None:
    """ the labels report maps tune indexes to start pages """
    report = tmp_path / "c00.labels"
    report.write_text("tune2 7\ntune1 5\n", encoding="utf-8")
    assert read_labels(report, 2) == ["5", "7"]
    with pytest.raises(ValueError, match=r"expected pages for tunes 1\.\.3"):
        read_labels(report, 3)
