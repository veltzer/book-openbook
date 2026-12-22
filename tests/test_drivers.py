"""
Golden tests for the driver generator (scripts/drivers.py).

DriverEmitter is a whitespace-exact partial evaluator whose output feeds
every render in the build; a regression there silently changes all 200
outputs. These tests pin its behavior on the test song
(src/test/demo.ly.tera) against a checked-in expected driver, and check
the derived-metadata contract the templates rely on.

Regenerate the fixture deliberately after an intended weave/emitter
change:

    python -m scripts.drivers songs out/derived/test/demo.ly.toml \\
        tests/expected_demo_driver.ly.tera
"""

from pathlib import Path
from typing import TYPE_CHECKING

from scripts.drivers import (
    BOOK_TITLES,
    GATTR_BOOK,
    GATTR_SINGLE,
    SINGLE_VARS,
    DriverEmitter,
    book_gattr,
    derived_content,
    driver_header,
    parse_song_meta,
    song_meta_from_derived,
    toml_to_song,
)

if TYPE_CHECKING:
    import pytest

DEMO_SONG = Path("src/test/demo.ly.tera")
EXPECTED_DRIVER = Path("tests/expected_demo_driver.ly.tera")
WEAVE = Path("src/include/common.ly.weave")


def generate_demo_driver() -> str:
    """ produce the demo song's driver exactly as the build does """
    meta = parse_song_meta(DEMO_SONG)
    emitter = DriverEmitter(GATTR_SINGLE, [meta])
    body = emitter.run(WEAVE.read_text(encoding="utf-8"))
    return driver_header(SINGLE_VARS) + body


def test_demo_driver_matches_golden() -> None:
    """ the emitter's output for the demo song is byte-identical to the fixture """
    assert generate_demo_driver() == EXPECTED_DRIVER.read_text(encoding="utf-8")


def test_derived_content_contract() -> None:
    """ the derived toml carries the sections the driver templates load """
    meta = parse_song_meta(DEMO_SONG)
    content = derived_content(meta)
    assert "[attributes]" in content
    assert "[has]" in content
    assert "[computed]" in content
    assert "tocname = " in content
    assert "copyright = " in content


def test_toml_to_song_roundtrip() -> None:
    """ derived-toml paths map back to the song sources they came from """
    meta = parse_song_meta(DEMO_SONG)
    assert toml_to_song(meta.derived_toml) == DEMO_SONG


def test_song_meta_from_derived_roundtrip(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """ round-trip a SongMeta through derived_content + song_meta_from_derived """
    original = parse_song_meta(DEMO_SONG)
    dst = tmp_path / original.derived_toml
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(derived_content(original), encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    recovered = song_meta_from_derived(original.derived_toml)
    assert recovered.default_version == original.default_version
    assert recovered.versions == original.versions
    assert recovered.videos == original.videos
    # attrs are filtered by ATTR_ORDER in derived_content; check the ones
    # that always survive that filter (title, uuid) rather than full equality
    assert recovered.attrs["title"] == original.attrs["title"]
    assert recovered.attrs["uuid"] == original.attrs["uuid"]


def test_book_gattr_titles() -> None:
    """ a genre book has a title page of its own, the others the jazz one """
    assert book_gattr("country")["booktitle"] == "Country book"
    assert book_gattr("openbook") is GATTR_BOOK
    for book in BOOK_TITLES:
        assert Path("src", book).is_dir()
