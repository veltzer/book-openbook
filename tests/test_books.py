"""
Tests that every book is built and publicized.

config/books.toml lists the books the website and the README present. A
directory of tunes under src/ that is missing from it is a book nobody
can find, and rsconstruct.toml must wire the generic book pipeline
(books_drivers, books_pdf, books_ps, books_index_csv) that builds and
indexes every book in config/books.toml automatically.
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


def test_generic_book_pipeline_is_configured() -> None:
    """ rsconstruct.toml has the book-agnostic pipeline covering all books """
    with open("rsconstruct.toml", "rb") as stream:
        processors = tomllib.load(stream)["processor"]
    assert "books_drivers" in processors["mass_generator"]["generic"]
    generators = processors["generator"]["generic"]
    assert "books_pdf" in generators
    assert "books_ps" in generators
    assert "books_index_csv" in generators


def test_every_other_book_has_its_own_title_page() -> None:
    """ only the jazz book carries the jazz title page """
    assert set(book_names()) - set(BOOK_TITLES) == {"openbook"}
