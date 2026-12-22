"""
Tests for scripts.check_all: the cross-file uniqueness checks on song uuids
and on tunes (a tune appears once in a book).
"""


from pathlib import Path
from typing import TYPE_CHECKING

from scripts import check_all

if TYPE_CHECKING:
    from pathlib import Path

SONG = '{#\n[attributes]\ntitle = "Song %d"\nuuid = "%s"\n#}\n'
TUNE = '{#\n[attributes]\ntitle = "%s"\nsubtitle = "%s"\ncomposer = "%s"\nuuid = "u%d"\n#}\n'


def _check(tmp_path: Path, uuids: list[str]) -> check_all.Checker:
    checker = check_all.Checker()
    for num, uuid in enumerate(uuids):
        path = tmp_path / f"song{num}.ly.tera"
        path.write_text(SONG % (num, uuid), encoding="utf-8")
        checker.check_file(path)
    return checker


def _check_tunes(tmp_path: Path, tunes: list[tuple[str, str, str]]) -> list[str]:
    """ the findings of tunes given as (title, subtitle, composer) """
    checker = check_all.Checker()
    for num, (title, subtitle, composer) in enumerate(tunes):
        path = tmp_path / f"song{num}.ly.tera"
        path.write_text(TUNE % (title, subtitle, composer, num), encoding="utf-8")
        checker.check_file(path)
    return [f.reason for f in checker.findings]


def test_unique_uuids_pass(tmp_path: Path) -> None:
    assert _check(tmp_path, ["u1", "u2"]).errors == 0


def test_duplicate_uuid_is_reported(tmp_path: Path) -> None:
    checker = _check(tmp_path, ["u1", "u2", "u1"])
    assert [f.reason for f in checker.findings] == [
        f"duplicate uuid (also in {tmp_path / 'song0.ly.tera'})",
    ]


def test_same_title_is_a_duplicate_tune(tmp_path: Path) -> None:
    duplicate = f"duplicate tune (also in {tmp_path / 'song0.ly.tera'})"
    assert _check_tunes(tmp_path, [
        ("Someday My Prince Will Come", "", "Frank Churchill"),
        ("Someday My Prince Will Come", "", "Frank Churchill"),
    ]) == [duplicate]


def test_article_case_and_parentheses_do_not_tell_titles_apart(tmp_path: Path) -> None:
    duplicate = f"duplicate tune (also in {tmp_path / 'song0.ly.tera'})"
    assert _check_tunes(tmp_path, [
        ("Moontrane", "", "Woody Shaw"),
        ("The Moontrane", "", "Woody Shaw"),
    ]) == [duplicate]
    assert _check_tunes(tmp_path, [
        ("Pfrancing", "", "Miles Davis"),
        ("PFRANCING (No Blues)", "", "Miles Davis"),
    ]) == [duplicate]


def test_title_that_is_another_tunes_subtitle_is_a_duplicate(tmp_path: Path) -> None:
    duplicate = f"duplicate tune (also in {tmp_path / 'song0.ly.tera'})"
    assert _check_tunes(tmp_path, [
        ("A Day In The Life Of A Fool", "Manha De Carnaval / Black Orpheus", "Luiz Bonfa"),
        ("Black Orpheus", "", "Luiz Bonfa"),
    ]) == [duplicate]


def test_title_shared_by_different_composers_passes(tmp_path: Path) -> None:
    assert _check_tunes(tmp_path, [
        ("Rio", "", "Victor Feldman"),
        ("Rio", "", "Roberto Menescal, Ronaldo Boscoli"),
    ]) == []


def test_title_shared_with_a_tune_of_no_composer_is_a_duplicate(tmp_path: Path) -> None:
    duplicate = f"duplicate tune (also in {tmp_path / 'song0.ly.tera'})"
    assert _check_tunes(tmp_path, [
        ("Saint James Infirmary", "", "Traditional"),
        ("Saint James Infirmary", "", "Joe Primrose"),
    ]) == [duplicate]


def test_equal_subtitles_pass(tmp_path: Path) -> None:
    assert _check_tunes(tmp_path, [
        ("Oh What A Beautiful Mornin'", "From 'Oklahoma'", "Richard Rodgers"),
        ("People Will Say We're In Love", "From 'Oklahoma'", "Richard Rodgers"),
    ]) == []


def test_same_title_in_two_books_passes(tmp_path: Path) -> None:
    checker = check_all.Checker()
    for num, book in enumerate(("openbook", "christmas")):
        path = tmp_path / "src" / book / "song.ly.tera"
        path.parent.mkdir(parents=True)
        path.write_text(TUNE % ("Silver Bells", "", "Jay Livingston", num), encoding="utf-8")
        checker.check_file(path)
    assert checker.errors == 0
