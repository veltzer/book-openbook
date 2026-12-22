"""
Tests that every book is built and publicized.

config/books.toml lists the books the website and the README present. A
directory of tunes under src/ that is missing from it, or that rsconstruct.toml
does not engrave and index, is a book nobody can find.
"""

import tomllib
from pathlib import Path

from scripts.drivers import BOOK_TITLES

# Directories under src/ that are not books: shared includes and the demo song.
NOT_BOOKS = {"include", "test"}


def book_names() -> list[str]:
    """ the names of the published books, in their published order """
    with open("config/books.toml", "rb") as stream:
        return [book["name"] for book in tomllib.load(stream)["book"]]


def test_every_source_directory_is_a_published_book() -> None:
    """ config/books.toml lists exactly the directories of tunes under src/ """
    sources = {path.name for path in Path("src").iterdir() if path.is_dir()} - NOT_BOOKS
    names = book_names()
    assert len(names) == len(set(names))
    assert set(names) == sources


def test_every_published_book_is_built() -> None:
    """ each book has the stanzas that make its driver, pdf and tune index """
    with open("rsconstruct.toml", "rb") as stream:
        stanzas = tomllib.load(stream)["processor"]["explicit"]["generic"]
    for name in book_names():
        assert f"{name}_driver" in stanzas
        assert name in stanzas
        assert f"{name}_index_csv" in stanzas


def test_every_other_book_has_its_own_title_page() -> None:
    """ only the jazz book carries the jazz title page """
    assert set(book_names()) - set(BOOK_TITLES) == {"openbook"}
