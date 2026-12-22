"""
Tests for scripts.gen_index_csv, the forScore index.csv generator (issue #121).

The PDF-reading helpers are exercised by the real build; here we pin the pure
logic: reading the tunes from the book's source, matching them with the links
of the table of contents, and turning parsed TOC entries into rows with correct
start/end pages (including the single-page and last-tune cases).
"""

from pathlib import Path
from unittest.mock import Mock

import pytest

from scripts import gen_index_csv


def test_split_title_composer_basic() -> None:
    assert gen_index_csv.split_title_composer("A Foggy Day / George Gershwin, Ira Gershwin") == (
        "A Foggy Day",
        "George Gershwin, Ira Gershwin",
    )


def test_split_title_composer_no_composer() -> None:
    assert gen_index_csv.split_title_composer("Always") == ("Always", "")


def test_build_rows_pages(monkeypatch: pytest.MonkeyPatch) -> None:
    # Three tunes: the first spans two pages (next starts on 7), the second is
    # one page, the last runs to the end of a 10-page book.
    entries = [
        ("First", "Composer A", 5),
        ("Second", "Composer B", 7),
        ("Third", "Composer C", 8),
    ]
    monkeypatch.setattr(gen_index_csv, "parse_toc", Mock(return_value=entries))
    monkeypatch.setattr(gen_index_csv, "pdf_page_count", Mock(return_value=10))

    rows = gen_index_csv.build_rows(Path("dummy.pdf"), Path("dummy.ly"), "OpenBook")
    assert [(r["Title"], r["Start Page"], r["End Page"]) for r in rows] == [
        ("First", 5, 6),
        ("Second", 7, 7),
        ("Third", 8, 10),
    ]
    assert all(r["Book Name"] == "OpenBook" for r in rows)


def test_build_rows_single_page_when_successor_shares_page(monkeypatch: pytest.MonkeyPatch) -> None:
    # Two tunes engraved onto the same page: end must not fall below start.
    entries = [("First", "A", 5), ("Second", "B", 5)]
    monkeypatch.setattr(gen_index_csv, "parse_toc", Mock(return_value=entries))
    monkeypatch.setattr(gen_index_csv, "pdf_page_count", Mock(return_value=5))

    rows = gen_index_csv.build_rows(Path("dummy.pdf"), Path("dummy.ly"), "OpenBook")
    assert rows[0]["Start Page"] == 5
    assert rows[0]["End Page"] == 5


def test_parse_toc_titles_from_source(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # Hebrew, escaped quotes and long credits: what the rendered page garbles
    source = tmp_path / "book.ly"
    source.write_text(
        '\\tocItem \\markup "גשם / יחיאל אמסלם, יעקב גלעד"\n'
        '\\tocItem \\markup "Blue Star (The \\"Medic\\" Theme) / Victor Young"\n'
        f'\\tocItem \\markup "Lost / {"Alan Chang, " * 20}Jann Arden"\n',
        encoding="utf-8",
    )
    monkeypatch.setattr(gen_index_csv, "link_pages", Mock(return_value=[3, 3, 4, 4, 6, 6]))
    entries = gen_index_csv.parse_toc(Path("dummy.pdf"), source)
    assert [(title, page) for title, _composer, page in entries] == [
        ("גשם", 3),
        ('Blue Star (The "Medic" Theme)', 4),
        ("Lost", 6),
    ]
    assert entries[0][1] == "יחיאל אמסלם, יעקב גלעד"


@pytest.mark.parametrize("links", [[3, 3], [3, 3, 4], [3, 4, 4, 5]])
def test_parse_toc_rejects_mismatched_links(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, links: list[int]
) -> None:
    source = tmp_path / "book.ly"
    source.write_text('\\tocItem \\markup "A / X"\n\\tocItem \\markup "B / Y"\n', encoding="utf-8")
    monkeypatch.setattr(gen_index_csv, "link_pages", Mock(return_value=links))
    with pytest.raises(ValueError, match="table of contents"):
        gen_index_csv.parse_toc(Path("dummy.pdf"), source)
