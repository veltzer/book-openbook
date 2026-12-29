#!/usr/bin/env python3
"""
Import public-domain traditional tunes from adactio/TheSession-data into
src/folk/ as .ly.tera files.

Each candidate is:
  1. Filtered to public-domain traditional or pre-1928 historical repertoire.
  2. Checked against the entire repository by title, subtitle, loose spelling
     variants, TheSession aliases, and 16-interval melody n-grams.
  3. Converted from ABC notation to LilyPond .ly.tera (retaining melody,
     chords when cleanly convertible, pickups, repeats, numbered endings,
     grace notes, simultaneous melody chord notes, tuplets, key/meter changes,
     and irregular written measure lengths via Timing.measureLength).
  4. Verified with an independent written-order pitched-note audit (M check).
  5. Compiled individually with LilyPond (PDF + unfolded MIDI) with zero
     tune-specific warnings (E check).
  6. Written in serial sub-batches of 10 and checked with scripts.check_all
     (S check).
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
import urllib.request
import uuid
from collections import defaultdict
from dataclasses import dataclass, field
from fractions import Fraction
from pathlib import Path
from typing import Any

from scripts.check_all import title_key

REPO = Path(__file__).resolve().parent.parent

THESESSION_DATA_URLS: dict[str, str] = {
    "tunes.json": "https://media.githubusercontent.com/media/adactio/TheSession-data/main/json/tunes.json",
    "tune_popularity.json": "https://media.githubusercontent.com/media/adactio/TheSession-data/main/json/tune_popularity.json",
    "aliases.json": "https://media.githubusercontent.com/media/adactio/TheSession-data/main/json/aliases.json",
}

# Pre-1928 historical public-domain composers accepted from TheSession's composer field.
PD_COMPOSERS: dict[str, str] = {
    "": "Traditional Irish",
    "Turlough O'Carolan": "Turlough O'Carolan",
    "James Scott Skinner": "J. Scott Skinner",
    "William Marshall": "William Marshall",
    "Niel Gow": "Niel Gow",
    "Nathaniel Gow": "Nathaniel Gow",
}

# Specific tune_ids excluded after title review (modern/copyrighted/duplicate).
EXCLUDE_TUNE_IDS: set[str] = {
    "9809",   # The Chuck Norris'
    "12125",  # The Log Driver's (Wade Hemsworth, 1956)
    "2841",   # The Weapons Of Non Existence
    "6046",   # Decoherence
    "25365",  # Shore Road Punk
    "6715",   # Dicky Deegan's Wasabi
    "8009",   # Mr. Toad's Wild Ride
    "13597",  # Rhyfelgyrch Gwyr Harlech (Men of Harlech)
    "9274",   # Down By The River Side (Down By The Riverside)
    "14333",  # Comin' Thro' The Rye
    "25089",  # The Ramblin' Rover (Andy M. Stewart)
    "24641",  # Micho Russell's Mason Apron Fling
    "11574",  # Lament For Frankie
    "9341",   # In Memory Of Chris Langan
    "10981",  # Hommage A Andre Alain
    "8834",   # Dan R's Favourite (Dan R. MacDonald)
    "2346",   # Pee In The Dark
    "10890",  # Fires At Midnight (Blackmore's Night)
    "15254",  # The Popcorn
    # Batch 30 exclusions
    "4341",   # Slip Jig De Chocobo (Final Fantasy)
    "20856",  # Wolfwalkers (2020 film score)
    "10523",  # The Elven Cloak
    "8714",   # Martyn Bennett's
    "5816",   # My Precious
    "12220",  # Attaboy (Goat Rodeo)
    "3349",   # Paul Cranford's Map Of Cape Breton
    "16218",  # Red House
    "13305",  # Ag Criost An Siol (Sean O Riada, 1969)
    "10338",  # Emergency Pants
    "6480",   # The Whistling Bitch
    "7085",   # Currach The (malformed title)
    # Batch 31 exclusions
    "8428",   # Slayer In The Kitchen
    "8886",   # Jack Palance's
    "5872",   # The Samurai
    "16782",  # The Fart That Woke The Baby
    "2475",   # Thirteen Dwarfs
    "3444",   # Speed The Traktor
    "8449",   # Jerry Holland's
    "4816",   # Shanghai Lil (1933)
    "6481",   # St. Elmo's Fire (1985)
    # Batch 32 exclusions
    "8943",   # Alien Dream
    # Batch 33 exclusions
    "18048",  # Get Your Crap Off The Stage
    "23309",  # Gas Station Sushi
    "13683",  # Sega
    "14480",  # The Wizard Fingers
    "18088",  # Round The (malformed title)
    # Batch 34 exclusions
    "3190",   # Sommer 2003
    "6507",   # Meirionethshire The (malformed title)
    "7005",   # Full Length Metal Strap Handle Digging Spade
    "9279",   # Theme Of Casket
    "11601",  # My Time Inside 2005
    # Batch 35 exclusions
    "13905",  # Island Theme
    "14257",  # Mazur'jazz
    "16405",  # UBC Fiddle Club Theme
}

# Obvious modern/copyrighted/pop/novelty title keywords to skip even when composer == "".
MODERN_TITLE_PATTERNS = re.compile(
    r"\b("
    r"hobbit|tolkien|zelda|mario|tetris|minecraft|pokemon|simpsons|star wars|"
    r"harry potter|lord of the rings|game of thrones|doctor who|pink panther|"
    r"disney|spongebob|muppet|sesame|beatles|abba|queen|elton|presley|elvis|"
    r"cheney|obama|trump|biden|clinton|reagan|thatcher|brexit|covid|lockdown|"
    r"quarantine|pandemic|internet|email|wi-?fi|laptop|iphone|facebook|twitter|"
    r"google|zoom|netflix|spotify|youtube|tiktok|bitcoin|tesla|starbucks|"
    r"titanic|avatar|frozen|shrek|batman|superman|spiderman|gandalf|frodo|"
    r"bilbo|gollum|mordor|shire|rivendell|hogwarts|dumbledore|voldemort|"
    r"klingon|vulcan|dalek|tardis|jedi|vader|skywalker|yoda|pikachu|"
    r"chariots of fire|rocky|james bond|mission impossible|jurassic|"
    r"supermario|pac-?man|sonic|doom|halo|skyrim|witcher|final fantasy|"
    r"ghibli|totoro|spirited away|howl|mononoke|anime|manga|"
    r"hip-?hop|techno|disco|rock and roll|boogie woogie|bossa nova|"
    r"space shuttle|astronaut|computer|microchip|smartphone|selfie|podcast|"
    r"skateboard|snowboard|surfboard|helicopter|airplane|aeroplane|tractor|"
    r"mercedes|ferrari|volkswagen|toyota|honda|harley|"
    r"apple|apples|äppel"
    r")\b",
    re.IGNORECASE,
)

# Shared common.ly.weave preamble warnings (not tune-specific).
SHARED_PREAMBLE_WARNING = "warning: deprecated: missing `.' in property path"

# ─── Key signature and mode tables ───────────────────────────────────────────

SHARP_ORDER = ["F", "C", "G", "D", "A", "E", "B"]
FLAT_ORDER = ["B", "E", "A", "D", "G", "C", "F"]

MAJOR_FIFTHS: dict[str, int] = {
    "C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "B": 5, "F#": 6, "C#": 7,
    "F": -1, "Bb": -2, "Eb": -3, "Ab": -4, "Db": -5, "Gb": -6, "Cb": -7,
}
FIFTHS_TO_MAJOR_LY: dict[int, str] = {
    -7: "ces", -6: "ges", -5: "des", -4: "as", -3: "es", -2: "bes", -1: "f",
    0: "c", 1: "g", 2: "d", 3: "a", 4: "e", 5: "b", 6: "fis", 7: "cis",
}
FIFTHS_TO_MINOR_LY: dict[int, str] = {
    -7: "as", -6: "es", -5: "bes", -4: "f", -3: "c", -2: "g", -1: "d",
    0: "a", 1: "e", 2: "b", 3: "fis", 4: "cis", 5: "gis", 6: "dis", 7: "ais",
}
MODE_FIFTHS_OFFSET: dict[str, int] = {
    "major": 0, "maj": 0, "ionian": 0, "ion": 0, "": 0,
    "minor": -3, "min": -3, "m": -3, "aeolian": -3, "aeo": -3,
    "dorian": -2, "dor": -2,
    "phrygian": -4, "phr": -4,
    "lydian": 1, "lyd": 1,
    "mixolydian": -1, "mix": -1,
    "locrian": -5, "loc": -5,
}
MODE_CANONICAL: dict[str, str] = {
    "major": "major", "maj": "major", "ionian": "major", "ion": "major", "": "major",
    "minor": "minor", "min": "minor", "m": "minor", "aeolian": "minor", "aeo": "minor",
    "dorian": "dorian", "dor": "dorian",
    "phrygian": "phrygian", "phr": "phrygian",
    "lydian": "lydian", "lyd": "lydian",
    "mixolydian": "mixolydian", "mix": "mixolydian",
    "locrian": "locrian", "loc": "locrian",
}
MODE_USE_MINOR = {"minor", "dorian", "phrygian", "locrian"}

NATURAL_SEMITONES = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
STEP_TO_LY = {"C": "c", "D": "d", "E": "e", "F": "f", "G": "g", "A": "a", "B": "b"}


def parse_abc_key(spec: str) -> tuple[dict[str, int], str, str | None]:
    """Parse an ABC key/mode spec like 'Dmajor' or 'Edorian'."""
    s = spec.strip()
    m = re.match(r"^([A-Ga-g])([#b]?)\s*([A-Za-z]*)$", s)
    if not m:
        raise ValueError(f"Unsupported key spec: {spec!r}")
    tonic = m.group(1).upper() + m.group(2)
    mode_raw = m.group(3).lower()
    if tonic not in MAJOR_FIFTHS:
        raise ValueError(f"Unsupported tonic: {tonic!r}")
    if mode_raw not in MODE_FIFTHS_OFFSET:
        raise ValueError(f"Unsupported mode: {mode_raw!r} in {spec!r}")
    fifths = MAJOR_FIFTHS[tonic] + MODE_FIFTHS_OFFSET[mode_raw]
    if fifths < -7 or fifths > 7:
        raise ValueError(f"Key signature out of range: {spec!r} (fifths={fifths})")
    acc: dict[str, int] = dict.fromkeys("CDEFGAB", 0)
    if fifths > 0:
        for ch in SHARP_ORDER[:fifths]:
            acc[ch] = 1
    elif fifths < 0:
        for ch in FLAT_ORDER[:-fifths]:
            acc[ch] = -1
    canon = MODE_CANONICAL[mode_raw]
    if canon in MODE_USE_MINOR:
        ly_key = f"\\key {FIFTHS_TO_MINOR_LY[fifths]} \\minor"
    else:
        ly_key = f"\\key {FIFTHS_TO_MAJOR_LY[fifths]} \\major"
    modal_label = f"{tonic} {canon}" if canon not in ("major", "minor") else None
    return acc, ly_key, modal_label


def dutch_pitch(step: str, alter: int) -> str:
    """Convert step ('A'..'G') and alteration (-2..+2) to Dutch LilyPond note name."""
    base = STEP_TO_LY[step]
    if alter == 0:
        return base
    if alter == 1:
        return base + "is"
    if alter == 2:
        return base + "isis"
    if alter == -1:
        return base + ("s" if base in ("e", "a") else "es")
    if alter == -2:
        return base + ("ses" if base in ("e", "a") else "eses")
    raise ValueError(f"Unsupported alteration {alter}")


def octave_marks(octave: int) -> str:
    """Convert scientific octave (4 = C4 = c') to LilyPond absolute octave marks."""
    diff = octave - 3
    if diff > 0:
        return "'" * diff
    if diff < 0:
        return "," * (-diff)
    return ""


LY_DURATIONS: dict[Fraction, str] = {}
for _denom in (1, 2, 4, 8, 16, 32, 64):
    _base = Fraction(1, _denom)
    LY_DURATIONS[_base] = str(_denom)
    LY_DURATIONS[_base * Fraction(3, 2)] = f"{_denom}."
    LY_DURATIONS[_base * Fraction(7, 4)] = f"{_denom}.."
LY_DURATIONS[Fraction(3, 2)] = "1."
LY_DURATIONS[Fraction(7, 4)] = "1.."


def dur_to_ly(dur: Fraction) -> str | None:
    return LY_DURATIONS.get(dur)


def spacer_dur_to_ly(dur: Fraction) -> str:
    exact = LY_DURATIONS.get(dur)
    if exact is not None:
        return exact
    if dur.denominator == 1:
        return f"1*{dur.numerator}"
    return f"1*{dur.numerator}/{dur.denominator}"


# ─── Chord symbol parser ─────────────────────────────────────────────────────

CHORD_RE = re.compile(r"^([A-G])([#b]?)(.*?)(?:/([A-G])([#b]?))?$")

CHORD_QUALITIES: dict[str, str] = {
    "": "",
    "M": "",
    "maj": "",
    "m": ":m",
    "min": ":m",
    "-": ":m",
    "7": ":7",
    "dom7": ":7",
    "m7": ":m7",
    "min7": ":m7",
    "-7": ":m7",
    "maj7": ":maj7",
    "M7": ":maj7",
    "6": ":6",
    "m6": ":m6",
    "min6": ":m6",
    "sus": ":sus4",
    "sus4": ":sus4",
    "sus2": ":sus2",
    "7sus": ":7sus4",
    "7sus4": ":7sus4",
    "dim": ":dim",
    "o": ":dim",
    "dim7": ":dim7",
    "o7": ":dim7",
    "m7b5": ":m7.5-",
    "aug": ":aug",
    "+": ":aug",
    "5": ":1.5",
    "9": ":9",
    "m9": ":m9",
    "maj9": ":maj9",
    "add9": ":5.9",
    "2": ":5.9",
    "madd9": ":m5.9",
    "6/9": ":6.9",
    "7b9": ":7.9-",
    "7#9": ":7.9+",
    "m(maj7)": ":m7+",
    "mmaj7": ":m7+",
}


def parse_chord_symbol(raw: str) -> str | None:
    s = raw.strip()
    if not s:
        return None
    if s.upper() in ("N.C.", "NC", "NO CHORD"):
        return ""
    m = CHORD_RE.match(s)
    if not m:
        return None
    root_step, root_acc, qual, bass_step, bass_acc = m.groups()
    if qual not in CHORD_QUALITIES:
        return None
    alter = 1 if root_acc == "#" else (-1 if root_acc == "b" else 0)
    res = dutch_pitch(root_step, alter) + CHORD_QUALITIES[qual]
    if bass_step:
        balter = 1 if bass_acc == "#" else (-1 if bass_acc == "b" else 0)
        res += "/" + dutch_pitch(bass_step, balter)
    return res


# ─── Data structures ─────────────────────────────────────────────────────────

@dataclass
class NotePitch:
    step: str
    octave: int
    alter: int

    def to_ly(self) -> str:
        return dutch_pitch(self.step, self.alter) + octave_marks(self.octave)


@dataclass
class GraceGroup:
    pitches: list[tuple[NotePitch, Fraction]]


@dataclass
class MusicAtom:
    kind: str
    pitches: list[NotePitch] = field(default_factory=list)
    dur: Fraction = Fraction(0)
    metered_dur: Fraction = Fraction(0)
    tie: bool = False
    graces: list[GraceGroup] = field(default_factory=list)
    chords_at_start: list[str] = field(default_factory=list)
    tuplet_p: int = 0
    tuplet_q: int = 0
    children: list[MusicAtom] = field(default_factory=list)


@dataclass
class Bar:
    source_num: int
    atoms: list[MusicAtom] = field(default_factory=list)
    meter: tuple[int, int] = (4, 4)
    end_barline: str = "|"
    ending_num: int | None = None
    repeat_start: bool = False
    repeat_end: bool = False
    double_bar_after: bool = False
    key_change_before: tuple[str, str | None] | None = None
    time_change_before: tuple[int, int] | None = None

    @property
    def total_dur(self) -> Fraction:
        return sum((a.metered_dur for a in self.atoms), Fraction(0))

    @property
    def expected_dur(self) -> Fraction:
        return Fraction(self.meter[0], self.meter[1])


@dataclass
class ParsedTune:
    bars: list[Bar]
    init_meter: tuple[int, int]
    init_ly_key: str
    modal_labels: list[str]
    has_chords: bool
    has_grace: bool
    has_chord_notes: bool
    key_meter_change_measures: list[int]
    pitch_events: list[tuple[str, int, int, Fraction | None]]


@dataclass
class SectionItem:
    kind: str
    bar: Bar | None = None
    body: list[Bar] = field(default_factory=list)
    alternatives: list[list[Bar]] = field(default_factory=list)


def parse_meter(meter_str: str) -> tuple[int, int]:
    s = meter_str.strip()
    if s == "C":
        return (4, 4)
    if s == "C|":
        return (2, 2)
    m = re.match(r"^(\d+)/(\d+)$", s)
    if not m:
        raise ValueError(f"Unsupported meter: {meter_str!r}")
    num, den = int(m.group(1)), int(m.group(2))
    if den not in (1, 2, 4, 8, 16) or num <= 0 or num > 16:
        raise ValueError(f"Out of range meter: {meter_str!r}")
    return (num, den)


def parse_fraction(s: str) -> Fraction:
    m = re.match(r"^(\d+)/(\d+)$", s.strip())
    if not m:
        raise ValueError(f"Bad fraction: {s!r}")
    return Fraction(int(m.group(1)), int(m.group(2)))


def is_compound_meter(meter: tuple[int, int]) -> bool:
    num, den = meter
    return num > 3 and num % 3 == 0 and den in (8, 16, 4)


def default_tuplet_q(p: int, meter: tuple[int, int]) -> int:
    if p in (2, 4, 8):
        return 3
    if p in (3, 6):
        return 2
    if p in (5, 7, 9):
        return 3 if is_compound_meter(meter) else 2
    raise ValueError(f"Unsupported tuplet p={p}")


def parse_abc_dur_suffix(s: str, pos: int, unit: Fraction) -> tuple[Fraction, int]:
    n = len(s)
    start = pos
    num_str = ""
    while pos < n and s[pos].isdigit():
        num_str += s[pos]
        pos += 1
    if pos < n and s[pos] == "/":
        slashes = 0
        while pos < n and s[pos] == "/":
            slashes += 1
            pos += 1
        den_str = ""
        if slashes == 1:
            while pos < n and s[pos].isdigit():
                den_str += s[pos]
                pos += 1
            num = int(num_str) if num_str else 1
            den = int(den_str) if den_str else 2
        else:
            num = int(num_str) if num_str else 1
            den = 2 ** slashes
        if den == 0:
            raise ValueError("Zero denominator in duration")
        return unit * Fraction(num, den), pos
    if num_str:
        return unit * int(num_str), pos
    return unit, start


def parse_abc_note_pitch(
    s: str,
    pos: int,
    key_acc: dict[str, int],
    bar_acc: dict[tuple[str, int], int],
    tied_from_prev_bar: dict[tuple[str, int], int],
) -> tuple[NotePitch, int]:
    n = len(s)
    explicit_acc: int | None = None
    if s[pos:pos + 2] == "^^":
        explicit_acc = 2
        pos += 2
    elif s[pos:pos + 2] == "__":
        explicit_acc = -2
        pos += 2
    elif pos < n and s[pos] == "^":
        explicit_acc = 1
        pos += 1
    elif pos < n and s[pos] == "_":
        explicit_acc = -1
        pos += 1
    elif pos < n and s[pos] == "=":
        explicit_acc = 0
        pos += 1

    if pos >= n or s[pos] not in "ABCDEFGabcdefg":
        raise ValueError(f"Expected note letter at {s[pos:pos + 10]!r}")
    ch = s[pos]
    pos += 1
    step = ch.upper()
    octave = 4 if ch.isupper() else 5
    while pos < n and s[pos] in ",'":
        octave = octave - 1 if s[pos] == "," else octave + 1
        pos += 1
    if explicit_acc is not None:
        alter = explicit_acc
        bar_acc[(step, octave)] = alter
    elif (step, octave) in bar_acc:
        alter = bar_acc[(step, octave)]
    elif (step, octave) in tied_from_prev_bar:
        alter = tied_from_prev_bar[(step, octave)]
    else:
        alter = key_acc[step]
    return NotePitch(step=step, octave=octave, alter=alter), pos


# ─── ABC Parser ──────────────────────────────────────────────────────────────

def parse_abc_setting(setting: dict[str, Any]) -> ParsedTune:
    abc_raw = str(setting.get("abc") or "")
    if not abc_raw.strip():
        raise ValueError("Empty ABC")
    if re.search(r"(^|\n)\s*([VwW]:|%%)", abc_raw) or "[V:" in abc_raw:
        raise ValueError("Unsupported multi-voice/lyrics/directive")
    if re.search(r"clef=|transpose=|octave=|middle=", abc_raw, re.IGNORECASE):
        raise ValueError("Unsupported clef/transposition")

    init_meter = parse_meter(str(setting["meter"]))
    key_acc, init_ly_key, init_modal = parse_abc_key(str(setting["mode"]))
    modal_labels: list[str] = [init_modal] if init_modal else []

    unit = Fraction(1, 8)
    cur_meter = init_meter

    cleaned_lines: list[str] = []
    for raw_line in abc_raw.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        line = re.sub(r"%.*$", "", raw_line).strip()
        if not line:
            continue
        hm = re.match(r"^([A-Za-z]):(.*)$", line)
        if hm:
            hkey, hval = hm.group(1), hm.group(2).strip()
            if hkey in ("K", "M", "L"):
                cleaned_lines.append(f"[{hkey}:{hval}]")
            elif hkey in ("P", "Q", "R", "N", "C", "O", "S", "Z", "B", "D", "F", "G", "H", "I", "T", "X"):
                continue
            else:
                raise ValueError(f"Unsupported header line: {line!r}")
        else:
            line = line.removesuffix("\\")
            cleaned_lines.append(line)

    abc = "\n".join(cleaned_lines)

    tokens: list[tuple[str, Any]] = []
    pos = 0
    n = len(abc)
    bar_acc: dict[tuple[str, int], int] = {}
    tied_from_prev_bar: dict[tuple[str, int], int] = {}
    last_was_tie = False
    last_pitches: list[NotePitch] = []

    has_grace = False
    has_chord_notes = False
    any_chord_syms = False

    while pos < n:
        ch = abc[pos]
        if ch in " \t\n":
            pos += 1
            continue

        if ch in "~.HLMOPSTuv()":
            if ch == "(":
                tm = re.match(r"\((\d)(?::(\d*)(?::(\d*))?)?", abc[pos:])
                if tm:
                    p = int(tm.group(1))
                    if p < 2 or p > 9:
                        raise ValueError(f"Bad tuplet p={p}")
                    q_s = tm.group(2)
                    r_s = tm.group(3)
                    q = int(q_s) if q_s else default_tuplet_q(p, cur_meter)
                    r = int(r_s) if r_s else p
                    if q <= 0 or r <= 0:
                        raise ValueError(f"Bad tuplet ({p}:{q}:{r})")
                    tokens.append(("TUPLET", (p, q, r)))
                    pos += tm.end()
                    continue
            pos += 1
            continue

        if ch in "!+":
            end = abc.find(ch, pos + 1)
            if end == -1:
                raise ValueError(f"Unclosed decoration {ch!r}")
            dec = abc[pos + 1:end].strip().lower()
            if dec in ("d.c.", "d.s.", "segno", "coda", "fine", "dacapo", "dalsegno"):
                raise ValueError(f"Navigation decoration unsupported: {dec!r}")
            pos = end + 1
            continue

        if ch == '"':
            end = abc.find('"', pos + 1)
            if end == -1:
                raise ValueError("Unclosed quote")
            qtext = abc[pos + 1:end].strip()
            pos = end + 1
            if not qtext:
                continue
            if qtext[0] in "^_<>@":
                if re.search(r"\b(d\.?c\.?|d\.?s\.?|fine|coda|segno)\b", qtext, re.IGNORECASE):
                    raise ValueError(f"Navigation annotation: {qtext!r}")
                continue
            parsed_ch = parse_chord_symbol(qtext)
            if parsed_ch is None:
                raise ValueError(f"Unsupported chord symbol: {qtext!r}")
            tokens.append(("CHORD_SYM", parsed_ch))
            if parsed_ch:
                any_chord_syms = True
            continue

        if ch == "{":
            end = abc.find("}", pos + 1)
            if end == -1:
                raise ValueError("Unclosed grace group")
            gbody = abc[pos + 1:end].strip()
            pos = end + 1
            if gbody.startswith("/"):
                gbody = gbody[1:].strip()
            if not gbody:
                continue
            gpos = 0
            gn = len(gbody)
            gpitches: list[tuple[NotePitch, Fraction]] = []
            while gpos < gn:
                if gbody[gpos] in " \t":
                    gpos += 1
                    continue
                gp, gpos = parse_abc_note_pitch(gbody, gpos, key_acc, bar_acc, {})
                _gdur, gpos = parse_abc_dur_suffix(gbody, gpos, Fraction(1, 8))
                gpitches.append((gp, Fraction(1, 8)))
            if gpitches:
                has_grace = True
                tokens.append(("GRACE", gpitches))
            continue

        if ch in "<>":
            bm = re.match(r"(>>|<<|>|<)", abc[pos:])
            if bm is None:
                raise ValueError("Bad broken rhythm")
            tokens.append(("BROKEN", bm.group(1)))
            pos += bm.end()
            continue

        if ch == "-":
            tokens.append(("TIE", "-"))
            last_was_tie = True
            pos += 1
            continue

        if ch in "|:[]":
            if ch == "[" and pos + 2 < n and abc[pos + 1] in "KMLPQRN" and abc[pos + 2] == ":":
                end = abc.find("]", pos + 1)
                if end == -1:
                    raise ValueError("Unclosed inline field")
                fkey = abc[pos + 1]
                fval = abc[pos + 3:end].strip()
                pos = end + 1
                if fkey == "K":
                    key_acc, ly_k, mod_lbl = parse_abc_key(fval)
                    if mod_lbl and mod_lbl not in modal_labels:
                        modal_labels.append(mod_lbl)
                    tokens.append(("KEY", (ly_k, mod_lbl)))
                elif fkey == "M":
                    cur_meter = parse_meter(fval)
                    tokens.append(("METER", cur_meter))
                elif fkey == "L":
                    unit = parse_fraction(fval)
                continue

            if ch == "[" and pos + 1 < n and abc[pos + 1] in "ABCDEFGabcdefg^_=":
                end = abc.find("]", pos + 1)
                if end == -1:
                    raise ValueError("Unclosed melody chord")
                cbody = abc[pos + 1:end]
                pos = end + 1
                cpos = 0
                cn = len(cbody)
                cpitches: list[NotePitch] = []
                cdurs: list[Fraction] = []
                while cpos < cn:
                    if cbody[cpos] in " \t":
                        cpos += 1
                        continue
                    cp, cpos = parse_abc_note_pitch(cbody, cpos, key_acc, bar_acc, tied_from_prev_bar)
                    cd, cpos = parse_abc_dur_suffix(cbody, cpos, unit)
                    cpitches.append(cp)
                    cdurs.append(cd)
                if not cpitches:
                    raise ValueError("Empty melody chord []")
                outer_dur, pos = parse_abc_dur_suffix(abc, pos, Fraction(1, 1))
                eff_durs = [d * outer_dur for d in cdurs]
                if len(set(eff_durs)) != 1:
                    raise ValueError(f"Mismatched durations in chord: {eff_durs}")
                if len(cpitches) == 1:
                    tokens.append(("NOTE", (cpitches[0], eff_durs[0])))
                else:
                    has_chord_notes = True
                    tokens.append(("CHORD_NOTES", (cpitches, eff_durs[0])))
                last_was_tie = False
                last_pitches = cpitches
                tied_from_prev_bar = {}
                continue

            bm = re.match(r"(:+\|+:|\|+:+|:+\|+|:+|\|\||\|\]|\[\||\|)(\[?[1-9](?:[,-][1-9])*)?", abc[pos:])
            if bm:
                bstr = bm.group(1)
                estr = bm.group(2)
                pos += bm.end()
                tokens.append(("BAR", bstr))
                tied_from_prev_bar = {(p.step, p.octave): p.alter for p in last_pitches} if last_was_tie else {}
                bar_acc = {}
                if estr:
                    estr_clean = estr.lstrip("[")
                    if not estr_clean.isdigit():
                        raise ValueError(f"Complex ending label unsupported: {estr!r}")
                    tokens.append(("ENDING", int(estr_clean)))
                continue

            em = re.match(r"\[([1-9](?:[,-][1-9])*)", abc[pos:])
            if em:
                estr_clean = em.group(1)
                if not estr_clean.isdigit():
                    raise ValueError(f"Complex ending label unsupported: {em.group(0)!r}")
                tokens.append(("ENDING", int(estr_clean)))
                pos += em.end()
                continue

            raise ValueError(f"Unexpected bar/bracket token at {abc[pos:pos + 12]!r}")

        if ch in "zx":
            pos += 1
            rdur, pos = parse_abc_dur_suffix(abc, pos, unit)
            tokens.append(("REST", rdur))
            last_was_tie = False
            last_pitches = []
            tied_from_prev_bar = {}
            continue

        if ch == "Z":
            raise ValueError("Multi-bar rest Z unsupported")

        if ch in "ABCDEFGabcdefg^_=":
            np, pos = parse_abc_note_pitch(abc, pos, key_acc, bar_acc, tied_from_prev_bar)
            ndur, pos = parse_abc_dur_suffix(abc, pos, unit)
            tokens.append(("NOTE", (np, ndur)))
            last_was_tie = False
            last_pitches = [np]
            tied_from_prev_bar = {}
            continue

        raise ValueError(f"Unexpected character {ch!r} at {abc[pos:pos + 15]!r}")

    bars: list[Bar] = []
    cur_meter = init_meter
    cur_bar = Bar(source_num=1, meter=cur_meter)
    pending_chords: list[str] = []
    pending_graces: list[GraceGroup] = []
    pending_tuplet: tuple[int, int, int] | None = None
    tuplet_buf: list[MusicAtom] = []
    pending_broken: str | None = None

    def get_last_atom_in_bar() -> MusicAtom:
        if tuplet_buf:
            return tuplet_buf[-1]
        if cur_bar.atoms:
            return cur_bar.atoms[-1]
        raise ValueError("Broken rhythm/tie with no preceding note in bar")

    def apply_broken(atom_a: MusicAtom, op: str, atom_b: MusicAtom) -> None:
        if atom_a.kind not in ("note", "chord", "rest") or atom_b.kind not in ("note", "chord", "rest"):
            raise ValueError("Broken rhythm on non-note/rest")
        factors = {
            ">": (Fraction(3, 2), Fraction(1, 2)),
            ">>": (Fraction(7, 4), Fraction(1, 4)),
            "<": (Fraction(1, 2), Fraction(3, 2)),
            "<<": (Fraction(1, 4), Fraction(7, 4)),
        }
        fa, fb = factors[op]
        atom_a.dur *= fa
        atom_a.metered_dur *= fa
        atom_b.dur *= fb
        atom_b.metered_dur *= fb

    def flush_bar(barline: str) -> None:
        nonlocal cur_bar, pending_broken, pending_tuplet, tuplet_buf
        if pending_tuplet is not None:
            raise ValueError("Tuplet crosses barline")
        if pending_broken is not None:
            raise ValueError("Broken rhythm crosses barline")
        if re.fullmatch(r":+", barline) or re.fullmatch(r":+\|+:+", barline):
            is_rep_end, is_rep_start = True, True
        elif re.fullmatch(r"\|+:+", barline):
            is_rep_end, is_rep_start = False, True
        elif re.fullmatch(r":+\|+", barline):
            is_rep_end, is_rep_start = True, False
        else:
            is_rep_end, is_rep_start = False, False
        is_dbl = barline in ("||", "|]", "[|")

        if cur_bar.atoms:
            cur_bar.end_barline = barline
            if is_rep_end:
                cur_bar.repeat_end = True
            if is_dbl:
                cur_bar.double_bar_after = True
            bars.append(cur_bar)
            cur_bar = Bar(source_num=len(bars) + 1, meter=cur_meter)
            if is_rep_start:
                cur_bar.repeat_start = True
        else:
            if is_rep_end:
                if bars:
                    bars[-1].repeat_end = True
                else:
                    raise ValueError("Leading repeat end")
            if is_rep_start:
                cur_bar.repeat_start = True
            if is_dbl and bars:
                bars[-1].double_bar_after = True

    for tkind, tval in tokens:
        if tkind == "BAR":
            flush_bar(tval)
        elif tkind == "ENDING":
            if cur_bar.atoms:
                raise ValueError("Ending marker mid-bar")
            cur_bar.ending_num = tval
        elif tkind == "KEY":
            if cur_bar.atoms:
                raise ValueError("Mid-bar key change unsupported")
            cur_bar.key_change_before = tval
        elif tkind == "METER":
            if cur_bar.atoms:
                raise ValueError("Mid-bar meter change unsupported")
            cur_meter = tval
            cur_bar.meter = cur_meter
            cur_bar.time_change_before = cur_meter
        elif tkind == "CHORD_SYM":
            pending_chords.append(tval)
        elif tkind == "GRACE":
            pending_graces.append(GraceGroup(pitches=tval))
        elif tkind == "TUPLET":
            if pending_tuplet is not None:
                raise ValueError("Nested tuplet unsupported")
            pending_tuplet = tval
            tuplet_buf = []
        elif tkind == "BROKEN":
            if pending_broken is not None:
                raise ValueError("Consecutive broken rhythms")
            pending_broken = tval
        elif tkind == "TIE":
            prev_atom = get_last_atom_in_bar()
            if prev_atom.kind not in ("note", "chord"):
                raise ValueError("Tie on rest")
            prev_atom.tie = True
        elif tkind in ("NOTE", "CHORD_NOTES", "REST"):
            if tkind == "NOTE":
                np, ndur = tval
                atom = MusicAtom(kind="note", pitches=[np], dur=ndur, metered_dur=ndur)
            elif tkind == "CHORD_NOTES":
                nps, ndur = tval
                atom = MusicAtom(kind="chord", pitches=nps, dur=ndur, metered_dur=ndur)
            else:
                atom = MusicAtom(kind="rest", dur=tval, metered_dur=tval)

            if pending_chords:
                atom.chords_at_start = pending_chords
                pending_chords = []
            if pending_graces:
                atom.graces = pending_graces
                pending_graces = []
            if pending_broken is not None:
                prev_atom = get_last_atom_in_bar()
                apply_broken(prev_atom, pending_broken, atom)
                pending_broken = None

            if pending_tuplet is not None:
                p, q, r = pending_tuplet
                atom.metered_dur = atom.dur * Fraction(q, p)
                tuplet_buf.append(atom)
                if len(tuplet_buf) == r:
                    t_atom = MusicAtom(
                        kind="tuplet",
                        tuplet_p=p,
                        tuplet_q=q,
                        children=tuplet_buf,
                        metered_dur=sum((c.metered_dur for c in tuplet_buf), Fraction(0)),
                    )
                    cur_bar.atoms.append(t_atom)
                    pending_tuplet = None
                    tuplet_buf = []
            else:
                cur_bar.atoms.append(atom)

    if cur_bar.atoms:
        bars.append(cur_bar)
    if pending_tuplet is not None:
        raise ValueError("Unfinished tuplet at end of tune")
    if pending_broken is not None:
        raise ValueError("Trailing broken rhythm")
    if len(bars) < 8:
        raise ValueError(f"Too short ({len(bars)} bars)")

    flat_atoms: list[MusicAtom] = []
    for b in bars:
        for a in b.atoms:
            if a.kind == "tuplet":
                for c in a.children:
                    if dur_to_ly(c.dur) is None:
                        raise ValueError(f"Unrepresentable tuplet child dur {c.dur}")
                    flat_atoms.append(c)
            else:
                if dur_to_ly(a.dur) is None:
                    raise ValueError(f"Unrepresentable dur {a.dur}")
                flat_atoms.append(a)

    for idx, a in enumerate(flat_atoms):
        if a.tie:
            if idx + 1 >= len(flat_atoms):
                raise ValueError("Trailing tie at end of tune")
            nxt = flat_atoms[idx + 1]
            cur_set = {(p.step, p.octave, p.alter) for p in a.pitches}
            nxt_set = {(p.step, p.octave, p.alter) for p in nxt.pitches}
            if nxt.kind not in ("note", "chord") or cur_set != nxt_set:
                raise ValueError("Tie to different pitch or rest")

    pitch_events: list[tuple[str, int, int, Fraction | None]] = []
    for b in bars:
        for a in b.atoms:
            items = a.children if a.kind == "tuplet" else [a]
            for it in items:
                for gg in it.graces:
                    for gp, _gd in gg.pitches:
                        pitch_events.append((gp.step, gp.octave, gp.alter, None))
                pitch_events.extend((p.step, p.octave, p.alter, it.metered_dur) for p in it.pitches)

    if len(pitch_events) < 20:
        raise ValueError(f"Too few notes ({len(pitch_events)})")

    km_changes: list[int] = []
    cur_k = init_ly_key
    cur_m = init_meter
    for b in bars:
        changed = False
        if b.key_change_before is not None:
            if b.source_num == 1 and b.key_change_before[0] == cur_k:
                b.key_change_before = None
            else:
                cur_k = b.key_change_before[0]
                changed = True
        if b.time_change_before is not None:
            if b.source_num == 1 and b.time_change_before == cur_m:
                b.time_change_before = None
            else:
                cur_m = b.time_change_before
                changed = True
        if changed:
            km_changes.append(b.source_num)

    chord_bar_count = 0
    for b in bars:
        has_c = False
        for a in b.atoms:
            items = a.children if a.kind == "tuplet" else [a]
            for it in items:
                if any(c for c in it.chords_at_start):
                    has_c = True
        if has_c:
            chord_bar_count += 1
    if any_chord_syms and chord_bar_count < max(4, len(bars) // 4):
        raise ValueError("Sparse/stray chord symbols")

    return ParsedTune(
        bars=bars,
        init_meter=init_meter,
        init_ly_key=init_ly_key,
        modal_labels=modal_labels,
        has_chords=any_chord_syms and chord_bar_count >= max(4, len(bars) // 4),
        has_grace=has_grace,
        has_chord_notes=has_chord_notes,
        key_meter_change_measures=km_changes,
        pitch_events=pitch_events,
    )


# ─── Repeat Structure Builder ────────────────────────────────────────────────

def build_structure(bars: list[Bar]) -> tuple[list[SectionItem], list[int]]:
    items: list[SectionItem] = []
    assumed_starts: list[int] = []
    i = 0
    n = len(bars)
    while i < n:
        b = bars[i]
        if b.ending_num is not None:
            raise ValueError(f"Stray ending [{b.ending_num} outside repeat at bar {b.source_num}")
        if b.repeat_start:
            rep_item, next_i = _consume_repeat(bars, i)
            items.append(rep_item)
            i = next_i
            continue
        j = i
        found_rep = False
        while j < n:
            if j > i and bars[j].repeat_start:
                break
            if bars[j].repeat_end or bars[j].ending_num == 1:
                found_rep = True
                break
            if bars[j].double_bar_after:
                break
            j += 1
        if found_rep:
            assumed_starts.append(bars[i].source_num)
            rep_item, next_i = _consume_repeat(bars, i)
            items.append(rep_item)
            i = next_i
        else:
            items.append(SectionItem(kind="bar", bar=b))
            i += 1
    return items, assumed_starts


def _consume_repeat(bars: list[Bar], start: int) -> tuple[SectionItem, int]:
    n = len(bars)
    body: list[Bar] = []
    alts: list[list[Bar]] = []
    i = start
    while i < n:
        b = bars[i]
        if i > start and b.repeat_start:
            raise ValueError(f"Nested repeat_start at bar {b.source_num}")
        if b.ending_num is not None:
            if b.ending_num != 1:
                raise ValueError(f"Expected ending 1, got {b.ending_num} at bar {b.source_num}")
            break
        body.append(b)
        i += 1
        if b.repeat_end:
            return SectionItem(kind="repeat", body=body, alternatives=[]), i
    if i >= n:
        raise ValueError(f"Unclosed repeat starting at bar {bars[start].source_num}")

    alt1: list[Bar] = []
    while i < n:
        b = bars[i]
        if i > start and b.repeat_start and alt1:
            raise ValueError(f"Unexpected repeat_start inside ending 1 at bar {b.source_num}")
        if b.ending_num is not None and alt1:
            raise ValueError(f"Unexpected ending {b.ending_num} inside ending 1")
        alt1.append(b)
        i += 1
        if b.repeat_end:
            break
    else:
        raise ValueError("Ending 1 never closed with :|")
    alts.append(alt1)

    if i < n and bars[i].ending_num == 2:
        alt2: list[Bar] = []
        target_len = len(alt1)
        while i < n:
            b = bars[i]
            if alt2 and (b.repeat_start or b.ending_num is not None):
                break
            alt2.append(b)
            i += 1
            if b.double_bar_after or b.repeat_end:
                break
            if len(alt2) == target_len:
                break
        if alt2 and alt2[-1].repeat_end:
            raise ValueError("Ending 2 has repeat_end")
        alts.append(alt2)
    else:
        raise ValueError("Ending 1 without ending 2")

    if not body:
        raise ValueError("Empty repeat body")
    return SectionItem(kind="repeat", body=body, alternatives=alts), i


# ─── LilyPond Emitter ────────────────────────────────────────────────────────

def format_tempo(meter: tuple[int, int]) -> str:
    if is_compound_meter(meter):
        return '\\tempo "Moderato" 4. = 112'
    return '\\tempo "Moderato" 4 = 120'


def _emit_single_atom_voice(a: MusicAtom) -> str:
    parts: list[str] = []
    for gg in a.graces:
        gnotes = " ".join(f"{gp.to_ly()}{dur_to_ly(gd)}" for gp, gd in gg.pitches)
        parts.append(f"\\grace {{ {gnotes} }}")
    d = dur_to_ly(a.dur)
    if d is None:
        raise ValueError(f"Unrepresentable dur {a.dur}")
    if a.kind == "note":
        s = f"{a.pitches[0].to_ly()}{d}"
    elif a.kind == "chord":
        s = f"<{' '.join(p.to_ly() for p in a.pitches)}>{d}"
    elif a.kind == "rest":
        s = f"r{d}"
    else:
        raise ValueError(f"Bad atom kind {a.kind}")
    if a.tie:
        s += " ~"
    parts.append(s)
    return " ".join(parts)


def emit_bar_voice(bar: Bar, *, is_first_bar: bool, prev_measure_len: Fraction) -> tuple[str, Fraction, bool]:
    prefix_parts: list[str] = []
    if bar.time_change_before is not None:
        prefix_parts.append(f"\\time {bar.time_change_before[0]}/{bar.time_change_before[1]}")
    if bar.key_change_before is not None:
        prefix_parts.append(bar.key_change_before[0])

    total = bar.total_dur
    expected = bar.expected_dur
    irregular = False
    new_ml = prev_measure_len

    if is_first_bar and total < expected:
        pdur = dur_to_ly(total)
        if pdur is None:
            raise ValueError(f"Unrepresentable pickup duration {total}")
        prefix_parts.append(f"\\partial {pdur}")
        new_ml = expected
    elif total != expected:
        irregular = True
        prefix_parts.append(f"\\set Timing.measureLength = #(ly:make-moment {total.numerator}/{total.denominator})")
        new_ml = total
    elif prev_measure_len != expected:
        prefix_parts.append(f"\\set Timing.measureLength = #(ly:make-moment {expected.numerator}/{expected.denominator})")
        new_ml = expected

    tokens: list[str] = []
    for a in bar.atoms:
        if a.kind == "tuplet":
            inner = [_emit_single_atom_voice(c) for c in a.children]
            tokens.append(f"\\tuplet {a.tuplet_p}/{a.tuplet_q} {{ {' '.join(inner)} }}")
        else:
            tokens.append(_emit_single_atom_voice(a))

    return " ".join(prefix_parts + tokens) + " |", new_ml, irregular


def emit_bar_chords(bar: Bar, *, is_first_bar: bool, has_chords: bool) -> str:
    total = bar.total_dur
    expected = bar.expected_dur
    prefix = ""
    if is_first_bar and total < expected:
        pdur = dur_to_ly(total)
        if pdur is None:
            raise ValueError(f"Unrepresentable pickup duration {total}")
        prefix = f"\\partial {pdur} "

    if not has_chords:
        return f"{prefix}s{spacer_dur_to_ly(total)} |"

    events: list[tuple[Fraction, str]] = []
    offset = Fraction(0)
    for a in bar.atoms:
        items = a.children if a.kind == "tuplet" else [a]
        for it in items:
            if it.chords_at_start:
                if len(it.chords_at_start) > 1:
                    raise ValueError("Multiple chord symbols at same offset")
                events.append((offset, it.chords_at_start[0]))
            offset += it.metered_dur

    if not events:
        return f"{prefix}s{spacer_dur_to_ly(total)} |"

    ctoks: list[str] = []
    if events[0][0] > 0:
        ctoks.append(f"s{spacer_dur_to_ly(events[0][0])}")
    for idx, (ev_off, cname) in enumerate(events):
        next_off = events[idx + 1][0] if idx + 1 < len(events) else total
        span = next_off - ev_off
        if span <= 0:
            raise ValueError("Zero-span chord")
        sd = spacer_dur_to_ly(span)
        if not cname:
            ctoks.append(f"s{sd}")
        else:
            m = re.match(r"^([a-z]+)(.*)$", cname)
            if m is None:
                raise ValueError(f"Bad chord token {cname!r}")
            ctoks.append(f"{m.group(1)}{sd}{m.group(2)}")

    return f"{prefix}{' '.join(ctoks)} |"


def convert_setting_to_tera(
    setting: dict[str, Any],
    title: str,
    composer: str,
    tune_uuid: str,
) -> tuple[str, ParsedTune, list[int]]:
    parsed = parse_abc_setting(setting)
    sections, assumed_starts = build_structure(parsed.bars)

    voice_lines: list[str] = []
    chord_lines: list[str] = []
    irregular_measures: list[int] = []
    last_bar_num = parsed.bars[-1].source_num
    cur_ml = Fraction(parsed.init_meter[0], parsed.init_meter[1])

    def block_ends_irregular(blist: list[Bar]) -> bool:
        return bool(blist) and blist[-1].total_dur != blist[-1].expected_dur

    bars_on_line = 0

    def emit_one(
        bar: Bar,
        *,
        is_in_volta: bool,
        volta_is_last_bar: bool,
        volta_is_last_alt: bool,
        force_reset_ml: bool,
    ) -> None:
        nonlocal cur_ml, bars_on_line
        is_first = bar.source_num == 1
        prev_ml = Fraction(-1, 1) if force_reset_ml else cur_ml
        if force_reset_ml and is_first and bar.total_dur < bar.expected_dur:
            vline, cur_ml, irr = emit_bar_voice(bar, is_first_bar=is_first, prev_measure_len=cur_ml)
            exp = bar.expected_dur
            vline = f"\\set Timing.measureLength = #(ly:make-moment {exp.numerator}/{exp.denominator}) " + vline
        else:
            vline, cur_ml, irr = emit_bar_voice(bar, is_first_bar=is_first, prev_measure_len=prev_ml)
        if irr:
            irregular_measures.append(bar.source_num)
        voice_lines.append("\t" + vline)

        cline = emit_bar_chords(bar, is_first_bar=is_first, has_chords=parsed.has_chords)
        bars_on_line += 1
        if is_in_volta and volta_is_last_bar:
            tag = " \\myEndLineVoltaLast" if volta_is_last_alt else " \\myEndLineVoltaNotLast"
            chord_lines.append("\t" + cline + tag)
            bars_on_line = 0
        elif bar.source_num != last_bar_num and bars_on_line >= 4:
            chord_lines.append("\t" + cline + " \\myEndLine")
            bars_on_line = 0
        else:
            chord_lines.append("\t" + cline)

    for sec in sections:
        if sec.kind == "bar":
            if sec.bar is None:
                raise ValueError("Missing bar in section")
            emit_one(sec.bar, is_in_volta=False, volta_is_last_bar=False, volta_is_last_alt=False, force_reset_ml=False)
        elif sec.kind == "repeat":
            voice_lines.append("\t\\repeat volta 2 {")
            chord_lines.append("\t\\repeat volta 2 {")
            need_reset = block_ends_irregular(sec.body) or any(block_ends_irregular(a) for a in sec.alternatives)
            for idx, b in enumerate(sec.body):
                emit_one(
                    b,
                    is_in_volta=False,
                    volta_is_last_bar=False,
                    volta_is_last_alt=False,
                    force_reset_ml=(idx == 0 and need_reset),
                )
            if sec.alternatives:
                voice_lines.append("\t} \\alternative {")
                chord_lines.append("\t} \\alternative {")
                for alt_idx, alt_bars in enumerate(sec.alternatives):
                    is_last_alt = alt_idx == len(sec.alternatives) - 1
                    voice_lines.append("\t{")
                    chord_lines.append("\t{")
                    saved_ml = cur_ml
                    for b_idx, b in enumerate(alt_bars):
                        emit_one(
                            b,
                            is_in_volta=True,
                            volta_is_last_bar=(b_idx == len(alt_bars) - 1),
                            volta_is_last_alt=is_last_alt,
                            force_reset_ml=(b_idx == 0 and alt_idx > 0 and cur_ml != saved_ml),
                        )
                    voice_lines.append("\t}")
                    chord_lines.append("\t}")
                    if not is_last_alt:
                        cur_ml = saved_ml
                voice_lines.append("\t}")
                chord_lines.append("\t}")
            else:
                voice_lines.append("\t}")
                chord_lines.append("\t}")

    tid = setting["tune_id"]
    sid = setting["setting_id"]
    ttype = setting["type"]
    done_lines = [
        f"\t- imported melody from The Session (thesession.org/tunes/{tid}#setting{sid}, {ttype}).",
        "\t- traditional public-domain tune imported for the folk book.",
        "\t- retained written melody, pickups, repeats, numbered endings, grace notes and tuplets; slurs and roll ornaments omitted.",
        "\t- tempo is an editorial practice suggestion.",
    ]
    done_lines.extend(
        f"\t- source mode {ml} notated using its equivalent major/minor key signature."
        for ml in parsed.modal_labels
    )
    if not parsed.has_chords:
        done_lines.append("\t- the source setting has no chord symbols, so doChords is false.")
    if parsed.has_chord_notes:
        done_lines.append("\t- kept simultaneous melody chord notes using LilyPond <...> chord notation.")
    if parsed.has_grace:
        done_lines.append("\t- kept source grace notes as LilyPond grace notes.")
    if parsed.key_meter_change_measures:
        mstr = ", ".join(str(x) for x in parsed.key_meter_change_measures)
        word = "measure" if len(parsed.key_meter_change_measures) == 1 else "measures"
        done_lines.append(f"\t- kept the written key and meter changes at source {word} {mstr}.")
    if irregular_measures:
        mstr = ", ".join(str(x) for x in irregular_measures)
        word = "measure" if len(irregular_measures) == 1 else "measures"
        done_lines.append(f"\t- preserved irregular written bar length via Timing.measureLength at source {word} {mstr}.")

    todo_lines: list[str] = []
    if not parsed.has_chords:
        todo_lines.append("\t- add chords.")
    todo_lines.append("\t- proofread the complete melody, harmony and form against an authoritative edition and check by ear.")
    todo_lines.extend(
        f"\t- check the repeat start: the source marks no forward repeat; it was assumed at source measure {am}."
        for am in assumed_starts
    )

    do_chords_str = "true" if parsed.has_chords else "false"
    tempo_cmd = format_tempo(parsed.init_meter)
    time_cmd = f"\\time {parsed.init_meter[0]}/{parsed.init_meter[1]}"
    key_cmd = parsed.init_ly_key

    tera = (
        "{#\n"
        'default_version = "TheSession"\n'
        "\n"
        "[attributes]\n"
        f'title = "{title}"\n'
        'style = "Folk"\n'
        f'composer = "{composer}"\n'
        'piece = "Folk"\n'
        'typesetter = "OpenBook contributors (ABC import)"\n'
        'completion = "3"\n'
        f'uuid = "{tune_uuid}"\n'
        f'location = "TheSession:{tid}"\n'
        'copyright = "Public Domain"\n'
        "\n"
        "[versions.TheSession]\n"
        f"doChords = {do_chords_str}\n"
        "doVoice = true\n"
        "doLyrics = false\n"
        "doLyricsmore = false\n"
        "doLyricsmoremore = false\n"
        "doChordBars = false\n"
        "doGuitar = false\n"
        "doExtra = false\n"
        "doPrep = false\n"
        "doOwn = false\n"
        "#}\n"
        '{% if part == "Vars" %}\n'
        "{% endif %}\n"
        '{% if part == "Doc" %}\n'
        "\tDONE:\n"
        + "\n".join(done_lines) + "\n"
        "\tTODO:\n"
        + "\n".join(todo_lines) + "\n"
        "{% endif %}\n"
        '{% if part == "ChordsTheSession" %}\\chordmode {\n'
        "\t\\startChords\n"
        "\t\\startSong\n"
        "\n"
        '\t\\myMark "A"\n'
        "\t\\startPart\n"
        + "\n".join(chord_lines) + "\n"
        "\t\\endBar\n"
        "\t\\endPart\n"
        "\n"
        "\t\\endSong\n"
        "\t\\endChords\n"
        "}\n"
        "{% endif %}\n"
        '{% if part == "VoiceTheSession" %}\\absolute {\n'
        f"\t{tempo_cmd}\n"
        f"\t{time_cmd}\n"
        f"\t{key_cmd}\n"
        "\n"
        + "\n".join(voice_lines) + "\n"
        "\t\\endBar\n"
        "}\n"
        "{% endif %}\n"
    )
    return tera, parsed, assumed_starts


# ─── Independent LilyPond Voice M-Audit Parser ──────────────────────────────

LY_PITCH_MAP: dict[str, tuple[str, int]] = {}
for _st in "CDEFGAB":
    for _al in (-2, -1, 0, 1, 2):
        LY_PITCH_MAP[dutch_pitch(_st, _al)] = (_st, _al)
LY_PITCH_MAP["ees"] = ("E", -1)
LY_PITCH_MAP["aes"] = ("A", -1)
LY_PITCH_MAP["eeses"] = ("E", -2)
LY_PITCH_MAP["aeses"] = ("A", -2)

LY_NOTE_RE = re.compile(r"([a-g](?:isis|eses|is|es|ses|s)?)([',]*)(\d+\.{0,2})?")


def parse_ly_dur_str(d: str) -> Fraction:
    m = re.match(r"^(\d+)(\.*)$", d)
    if not m:
        raise ValueError(f"Bad ly dur {d!r}")
    base = Fraction(1, int(m.group(1)))
    dots = len(m.group(2))
    if dots == 0:
        return base
    if dots == 1:
        return base * Fraction(3, 2)
    if dots == 2:
        return base * Fraction(7, 4)
    raise ValueError(f"Too many dots in {d!r}")


def audit_ly_voice_pitches(tera_text: str) -> list[tuple[str, int, int, Fraction | None]]:
    """Independently parse VoiceTheSession and extract written-order pitched-note events."""
    m = re.search(r'\{% if part == "VoiceTheSession" %\}\\absolute \{(.*?)^\}\s*\{% endif %\}', tera_text, re.DOTALL | re.MULTILINE)
    if not m:
        raise ValueError("Could not find VoiceTheSession")
    body = m.group(1)
    events: list[tuple[str, int, int, Fraction | None]] = []

    body = re.sub(r'\\tempo\s+"[^"]*"\s+\S+\s*=\s*\d+', " ", body)
    body = re.sub(r"\\time\s+\d+/\d+", " ", body)
    body = re.sub(r"\\key\s+\S+\s+\\\S+", " ", body)
    body = re.sub(r"\\set\s+Timing\.measureLength\s*=\s*#\(ly:make-moment\s+\d+/\d+\)", " ", body)
    body = re.sub(r"\\partial\s+\d+\.*", " ", body)
    body = re.sub(r"\\repeat\s+volta\s+\d+", " ", body)
    body = re.sub(r"\\alternative|\\endBar", " ", body)

    def scan(s: str, scale: Fraction, *, is_grace: bool) -> None:
        i = 0
        ln = len(s)
        while i < ln:
            ch = s[i]
            if ch in " \t\n|{}~":
                i += 1
                continue
            if s.startswith("\\grace", i):
                b1 = s.find("{", i)
                b2 = s.find("}", b1)
                scan(s[b1 + 1:b2], Fraction(1), is_grace=True)
                i = b2 + 1
                continue
            if s.startswith("\\tuplet", i):
                tm = re.match(r"\\tuplet\s+(\d+)/(\d+)\s*\{", s[i:])
                if tm is None:
                    raise ValueError(f"Bad tuplet at {s[i:i + 20]!r}")
                p, q = int(tm.group(1)), int(tm.group(2))
                depth = 1
                j = i + tm.end()
                start_inner = j
                while j < ln and depth > 0:
                    if s[j] == "{":
                        depth += 1
                    elif s[j] == "}":
                        depth -= 1
                    j += 1
                scan(s[start_inner:j - 1], scale * Fraction(q, p), is_grace=is_grace)
                i = j
                continue
            if ch == "<":
                b2 = s.find(">", i + 1)
                inner = s[i + 1:b2]
                dm = re.match(r"(\d+\.{0,2})", s[b2 + 1:])
                if dm is None:
                    raise ValueError("Missing chord duration")
                cdur = None if is_grace else parse_ly_dur_str(dm.group(1)) * scale
                for tok in inner.split():
                    nm = LY_NOTE_RE.fullmatch(tok)
                    if nm is None:
                        raise ValueError(f"Bad chord note {tok!r}")
                    st, al = LY_PITCH_MAP[nm.group(1)]
                    octv = 3 + nm.group(2).count("'") - nm.group(2).count(",")
                    events.append((st, octv, al, cdur))
                i = b2 + 1 + dm.end()
                continue
            if ch == "r" and i + 1 < ln and s[i + 1].isdigit():
                rm = re.match(r"r\d+\.{0,2}", s[i:])
                if rm is None:
                    raise ValueError("Bad rest")
                i += rm.end()
                continue
            nm = LY_NOTE_RE.match(s, i)
            if nm and nm.group(1) in LY_PITCH_MAP and nm.group(3):
                st, al = LY_PITCH_MAP[nm.group(1)]
                octv = 3 + nm.group(2).count("'") - nm.group(2).count(",")
                ndur = None if is_grace else parse_ly_dur_str(nm.group(3)) * scale
                events.append((st, octv, al, ndur))
                i = nm.end()
                continue
            raise ValueError(f"M-audit unexpected token at {s[i:i + 20]!r}")

    scan(body, Fraction(1), is_grace=False)
    return events


# ─── Corpus Index & Title Helpers ────────────────────────────────────────────

TUNE_TYPE_WORDS = {
    "reel", "jig", "hornpipe", "polka", "waltz", "march", "slide", "strathspey",
    "barndance", "mazurka", "slip", "air", "tune", "dance", "song", "set",
    "double", "single", "quickstep", "rant", "fling", "schottische", "lullaby",
    "planxty", "no", "the", "a", "an", "of", "in", "on", "to", "for", "and",
}


def loose_title_key(title: str) -> str:
    tk = title_key(title)
    words = [w.rstrip("s") if len(w) > 3 else w for w in tk.split()]
    core = [w for w in words if w not in TUNE_TYPE_WORDS]
    return " ".join(core) if core else " ".join(words)


def normalize_thesession_title(name: str) -> str:
    s = name.strip().replace('"', "'")
    for art in (", The", ", A", ", An"):
        if s.endswith(art):
            s = art[2:] + " " + s[:-len(art)]
            break
    return re.sub(r"\s+", " ", s).strip()


def title_to_filename(title: str) -> str:
    text = "".join(
        ch for ch in unicodedata.normalize("NFKD", title)
        if not unicodedata.combining(ch)
    )
    text = text.lower().replace("'", "").replace("\u2019", "")
    return re.sub(r"[^a-z0-9]+", "_", text).strip("_")


def extract_ly_intervals_from_file(path: Path) -> tuple[int, ...]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r'\{% if part == "Voice[^"]*" %\}(.*?)\{% endif %\}', text, re.DOTALL)
    if not m:
        return ()
    body = m.group(1)
    is_abs = "\\absolute" in body
    body = re.sub(r"%.*", " ", body)
    body = re.sub(r'"[^"]*"', " ", body)
    body = re.sub(
        r"\\(?:tempo|time|key|clef|partial|set|override|repeat|alternative|tuplet|grace|"
        r"acciaccatura|appoggiatura|myMark|endBar|bar|voiceOne|voiceTwo|relative|absolute)\b[^\n{]*",
        " ",
        body,
    )
    pitches: list[int] = []
    prev_midi = 60
    for tok in re.finditer(r"(?<![a-zA-Z\\])([a-g](?:isis|eses|is|es|ses|s)?)([',]*)(?=\d|\s|~|\||>|\)|$)", body):
        pname, marks = tok.group(1), tok.group(2)
        if pname not in LY_PITCH_MAP:
            continue
        st, al = LY_PITCH_MAP[pname]
        pc = NATURAL_SEMITONES[st] + al
        if is_abs:
            octv = 3 + marks.count("'") - marks.count(",")
            midi = (octv + 1) * 12 + pc
        else:
            base_oct = prev_midi // 12 - 1
            best = min(
                [(base_oct + d + 1) * 12 + pc for d in (-1, 0, 1)],
                key=lambda x: abs(x - prev_midi),
            )
            midi = best + 12 * (marks.count("'") - marks.count(","))
        pitches.append(midi)
        prev_midi = midi
        if len(pitches) >= 48:
            break
    if len(pitches) < 12:
        return ()
    return tuple(pitches[i + 1] - pitches[i] for i in range(len(pitches) - 1))


def intervals_from_pitch_events(events: list[tuple[str, int, int, Fraction | None]]) -> tuple[int, ...]:
    pitches = [
        (octv + 1) * 12 + NATURAL_SEMITONES[st] + al
        for st, octv, al, dur in events
        if dur is not None
    ][:48]
    if len(pitches) < 12:
        return ()
    return tuple(pitches[i + 1] - pitches[i] for i in range(len(pitches) - 1))


# ─── Single-tune LilyPond Compiler ──────────────────────────────────────────

def load_ly_preamble() -> str:
    """Load the repo's rendered single-song LilyPond preamble (up to first \\score)."""
    candidates = [
        REPO / "out/tera/src/folk/a_yowe_came_to_wir_door_yarmin.ly",
        REPO / "out/tera/src/test/demo.ly",
    ]
    for path in candidates:
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            idx = text.index("\\score {")
            return text[:idx]
    raise FileNotFoundError(
        "No rendered .ly preamble found under out/tera/src/. Run `rsconstruct build` once first."
    )


def build_single_song_ly(preamble: str, tera_text: str, *, has_chords: bool) -> str:
    mc = re.search(r'\{% if part == "ChordsTheSession" %\}(.*?)\{% endif %\}', tera_text, re.DOTALL)
    mv = re.search(r'\{% if part == "VoiceTheSession" %\}(.*?)\{% endif %\}', tera_text, re.DOTALL)
    if mc is None or mv is None:
        raise ValueError("Missing ChordsTheSession or VoiceTheSession part")
    chords_part = mc.group(1)
    voice_part = mv.group(1)

    chord_staff = f"\t\t\\new ChordNames {{\n{chords_part}\n\t\t}}\n" if has_chords else ""
    melody_staff = (
        '\t\t\\new Staff="Melody" {\n'
        '\t\t\t\\new Voice="Voice"\n'
        "\t\t\t\\relative c'\n"
        f"{voice_part}\n"
        "\t\t}\n"
    )
    score_pdf = f"\\score {{\n\t<<\n{chord_staff}{melody_staff}\t>>\n\t\\layout {{\n\t}}\n}}\n"
    score_midi = f"\\score {{\n\t\\unfoldRepeats\n\t<<\n{chord_staff}{melody_staff}\t>>\n\t\\midi {{\n\t}}\n}}\n"
    return preamble + "\n" + score_pdf + "\n" + score_midi


def compile_single_tune_lilypond(preamble: str, tera_text: str, *, has_chords: bool, stem: str) -> tuple[bool, str]:
    ly_src = build_single_song_ly(preamble, tera_text, has_chords=has_chords)
    with tempfile.TemporaryDirectory(prefix="ly_import_") as tmp:
        ly_path = Path(tmp) / f"{stem}.ly"
        ly_path.write_text(ly_src, encoding="utf-8")
        out_base = Path(tmp) / stem
        env = os.environ.copy()
        env["PATH"] = f"{REPO}/.rsconstruct/tools/bin:" + env.get("PATH", "")
        res = subprocess.run(
            ["lilypond", "--pdf", "-o", str(out_base), str(ly_path)],
            capture_output=True,
            text=True,
            env=env,
            check=False,
        )
        if res.returncode != 0 or not out_base.with_suffix(".pdf").is_file():
            return False, res.stderr
        bad_lines = [
            ln for ln in res.stderr.splitlines()
            if SHARED_PREAMBLE_WARNING not in ln
            and ("warning:" in ln.lower() or "error:" in ln.lower() or "programming error:" in ln.lower())
        ]
        if bad_lines:
            return False, "\n".join(bad_lines)
        return True, ""


# ─── Data Fetcher & CLI ──────────────────────────────────────────────────────

def ensure_thesession_data(data_dir: Path) -> None:
    data_dir.mkdir(parents=True, exist_ok=True)
    for fname, url in THESESSION_DATA_URLS.items():
        dest = data_dir / fname
        if dest.is_file() and dest.stat().st_size > 1000:
            continue
        print(f"Downloading {fname} from {url}...", flush=True)
        urllib.request.urlretrieve(url, dest)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, default=400, help="Number of tunes to import (default: 400)")
    parser.add_argument("--batch-size", type=int, default=10, help="Serial sub-batch size (default: 10)")
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=Path("/tmp/thesession-data"),
        help="Directory to cache TheSession-data JSON files",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path("/tmp/thesession-data/batch_manifest.json"),
        help="Where to write the JSON manifest of imported tunes",
    )
    parser.add_argument(
        "--start-after-tune-id",
        type=str,
        default=None,
        help="Start scanning tune_popularity.json immediately after this tune_id (auto-detected if omitted)",
    )
    parser.add_argument("--from-top", action="store_true", help="Scan tune_popularity.json from index 0")
    parser.add_argument("--workers", type=int, default=min(8, os.cpu_count() or 4), help="Parallel LilyPond workers per sub-batch")
    parser.add_argument("--dry-run", action="store_true", help="Select and M-audit without writing files or running LilyPond")
    args = parser.parse_args()

    ensure_thesession_data(args.data_dir)

    print("Loading TheSession data...", flush=True)
    pop: list[dict[str, Any]] = json.loads((args.data_dir / "tune_popularity.json").read_text(encoding="utf-8"))
    tunes: list[dict[str, Any]] = json.loads((args.data_dir / "tunes.json").read_text(encoding="utf-8"))
    aliases_raw: list[dict[str, Any]] = json.loads((args.data_dir / "aliases.json").read_text(encoding="utf-8"))

    by_id: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for s in tunes:
        by_id[s["tune_id"]].append(s)

    aliases_by_id: dict[str, list[str]] = defaultdict(list)
    for a in aliases_raw:
        aliases_by_id[a["tune_id"]].append(a["alias"])

    print("Indexing existing repository corpus...", flush=True)
    existing_ts_ids: set[str] = set()
    existing_uuids: set[str] = set()
    existing_folk_files: set[str] = set()
    existing_all_tkeys: set[str] = set()
    existing_all_loose: set[str] = set()
    interval_ngrams: dict[tuple[int, ...], str] = {}
    ngram_len = 16

    for p in sorted((REPO / "src").rglob("*.ly.tera")):
        if "src/include/" in str(p):
            continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        if p.parent.name == "folk":
            existing_folk_files.add(p.name)
        m_id = re.search(r'location = "TheSession:(\d+)"', text)
        if m_id:
            existing_ts_ids.add(m_id.group(1))
        m_u = re.search(r'^uuid\s*=\s*"([^"]*)"', text, re.MULTILINE)
        if m_u:
            existing_uuids.add(m_u.group(1))
        m_t = re.search(r'^title\s*=\s*"(.*)"$', text, re.MULTILINE)
        if m_t:
            t_val = m_t.group(1)
            tk = title_key(t_val)
            lk = loose_title_key(t_val)
            if tk:
                existing_all_tkeys.add(tk)
            if lk:
                existing_all_loose.add(lk)
        m_sub = re.search(r'^subtitle\s*=\s*"(.*)"$', text, re.MULTILINE)
        if m_sub:
            for sub in m_sub.group(1).split("/"):
                tk = title_key(sub)
                lk = loose_title_key(sub)
                if tk:
                    existing_all_tkeys.add(tk)
                if lk:
                    existing_all_loose.add(lk)
        ivs = extract_ly_intervals_from_file(p)
        if len(ivs) >= ngram_len:
            for k in range(min(len(ivs) - ngram_len + 1, 8)):
                interval_ngrams.setdefault(ivs[k:k + ngram_len], p.name)

    for tid in existing_ts_ids:
        for al in aliases_by_id.get(tid, []):
            tk = title_key(normalize_thesession_title(al))
            if tk:
                existing_all_tkeys.add(tk)

    print(
        f"Corpus indexed: {len(existing_ts_ids)} TheSession IDs, "
        f"{len(existing_folk_files)} folk files, {len(existing_all_tkeys)} title keys, "
        f"{len(interval_ngrams)} melody n-grams.",
        flush=True,
    )

    preamble = "" if args.dry_run else load_ly_preamble()

    # Append spillover tunes from tunes.json that aren't in tune_popularity.json (ordered by setting count desc, tune_id asc)
    pop_id_set = {str(e["tune_id"]) for e in pop}
    spillover: list[dict[str, Any]] = [
        {"tune_id": tid, "name": slist[0]["name"], "tunebooks": 0}
        for tid, slist in sorted(
            ((tid, slist) for tid, slist in by_id.items() if tid not in pop_id_set),
            key=lambda kv: (-len(kv[1]), int(kv[0])),
        )
    ]
    full_queue = pop + spillover

    # Determine starting position in full_queue
    start_idx = 0
    if args.from_top:
        start_idx = 0
    elif args.start_after_tune_id is not None:
        for idx, entry in enumerate(full_queue):
            if str(entry["tune_id"]) == args.start_after_tune_id:
                start_idx = idx + 1
                break
    else:
        # Auto-resume immediately after the highest-index already-imported TheSession tune
        last_imported_idx = -1
        for idx, entry in enumerate(full_queue):
            if str(entry["tune_id"]) in existing_ts_ids:
                last_imported_idx = idx
        start_idx = last_imported_idx + 1

    print(
        f"Starting scan of TheSession queue at index {start_idx}/{len(full_queue)} "
        f"(pop={full_queue[start_idx]['tunebooks']}, id={full_queue[start_idx]['tune_id']})",
        flush=True,
    )

    selected: list[dict[str, Any]] = []
    skip_stats: dict[str, int] = defaultdict(int)
    batch_num = 0
    total_pitch_events = 0
    target_count: int = args.count
    sub_batch_size: int = args.batch_size
    pop_iter = iter(full_queue[start_idx:])

    def next_converted_candidate() -> tuple[dict[str, Any], list[dict[str, Any]]] | None:
        for entry in pop_iter:
            tid = str(entry["tune_id"])
            tb = int(entry["tunebooks"])
            if tid in existing_ts_ids or tid in EXCLUDE_TUNE_IDS:
                continue
            settings = by_id.get(tid)
            if not settings:
                continue

            composers_raw = {(s.get("composer") or "").strip() for s in settings}
            non_empty = [c for c in composers_raw if c]
            if any(c not in PD_COMPOSERS for c in non_empty):
                skip_stats["modern_composer"] += 1
                continue
            composer = PD_COMPOSERS[non_empty[0]] if non_empty else "Traditional Irish"

            title = normalize_thesession_title(str(entry["name"]))
            if not title or len(title) < 2:
                skip_stats["bad_title"] += 1
                continue
            if MODERN_TITLE_PATTERNS.search(title):
                skip_stats["modern_title"] += 1
                continue

            tk = title_key(title)
            lk = loose_title_key(title)
            fname = title_to_filename(title) + ".ly.tera"
            if not tk or len(fname) <= len(".ly.tera"):
                skip_stats["bad_filename"] += 1
                continue
            if fname in existing_folk_files or tk in existing_all_tkeys or lk in existing_all_loose:
                skip_stats["dup_title"] += 1
                continue
            cand_alias_keys = [
                title_key(normalize_thesession_title(al))
                for al in aliases_by_id.get(tid, [])
            ]
            if any(ak and ak in existing_all_tkeys for ak in cand_alias_keys):
                skip_stats["dup_alias"] += 1
                continue

            def setting_priority(s: dict[str, Any]) -> tuple[int, int]:
                has_q = 0 if ('"' in str(s.get("abc", ""))) else 1
                return (has_q, int(s["setting_id"]))

            converted_list: list[dict[str, Any]] = []
            dup_mel_hit = False
            for s in sorted(settings, key=setting_priority):
                tune_uuid = str(uuid.uuid5(uuid.NAMESPACE_URL, f"https://thesession.org/tunes/{tid}#setting{s['setting_id']}"))
                if tune_uuid in existing_uuids:
                    continue
                try:
                    tera_text, parsed, assumed_starts = convert_setting_to_tera(s, title, composer, tune_uuid)
                except ValueError:
                    continue

                ivs = intervals_from_pitch_events(parsed.pitch_events)
                if len(ivs) >= ngram_len and any(
                    ivs[k:k + ngram_len] in interval_ngrams for k in range(min(len(ivs) - ngram_len + 1, 8))
                ):
                    skip_stats["dup_melody"] += 1
                    dup_mel_hit = True
                    break

                try:
                    ly_events = audit_ly_voice_pitches(tera_text)
                except ValueError as exc:
                    skip_stats[f"audit_err:{type(exc).__name__}"] += 1
                    continue
                if ly_events != parsed.pitch_events:
                    skip_stats["audit_mismatch"] += 1
                    continue

                converted_list.append({
                    "tune_id": tid,
                    "setting_id": str(s["setting_id"]),
                    "tunebooks": tb,
                    "title": title,
                    "composer": composer,
                    "type": str(s["type"]),
                    "filename": fname,
                    "uuid": tune_uuid,
                    "tera": tera_text,
                    "has_chords": parsed.has_chords,
                    "pitch_count": len(parsed.pitch_events),
                    "assumed_starts": assumed_starts,
                    "ivs": ivs,
                    "tk": tk,
                    "lk": lk,
                    "alias_keys": cand_alias_keys,
                })

            if dup_mel_hit:
                continue
            if not converted_list:
                skip_stats["unconvertible"] += 1
                continue
            return ({"tid": tid, "fname": fname, "tk": tk, "lk": lk}, converted_list)
        return None

    def compile_best_setting(cands: list[dict[str, Any]]) -> dict[str, Any] | None:
        if args.dry_run:
            return cands[0]
        for c in cands:
            ok, _err = compile_single_tune_lilypond(
                preamble, c["tera"], has_chords=c["has_chords"], stem=c["filename"][:-len(".ly.tera")]
            )
            if ok:
                return c
            skip_stats["lilypond_warn_or_err"] += 1
        return None

    total_batches = (target_count + sub_batch_size - 1) // sub_batch_size
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        while len(selected) < target_count:
            need = min(sub_batch_size, target_count - len(selected))
            batch_buf: list[dict[str, Any]] = []
            batch_tks: set[str] = set()
            batch_lks: set[str] = set()
            batch_fnames: set[str] = set()
            while len(batch_buf) < need:
                to_try: list[list[dict[str, Any]]] = []
                while len(to_try) < (need - len(batch_buf)):
                    nxt = next_converted_candidate()
                    if nxt is None:
                        break
                    meta, clist = nxt
                    if meta["fname"] in batch_fnames or meta["tk"] in batch_tks or meta["lk"] in batch_lks:
                        skip_stats["dup_title"] += 1
                        continue
                    batch_fnames.add(meta["fname"])
                    batch_tks.add(meta["tk"])
                    batch_lks.add(meta["lk"])
                    to_try.append(clist)
                if not to_try:
                    break
                futs = [pool.submit(compile_best_setting, clist) for clist in to_try]
                for fut in futs:
                    res = fut.result()
                    if res is None:
                        skip_stats["all_settings_failed_ly"] += 1
                        continue
                    ivs = res["ivs"]
                    if len(ivs) >= ngram_len and any(
                        ivs[k:k + ngram_len] in interval_ngrams for k in range(min(len(ivs) - ngram_len + 1, 8))
                    ):
                        skip_stats["dup_melody"] += 1
                        continue
                    existing_ts_ids.add(res["tune_id"])
                    existing_uuids.add(res["uuid"])
                    existing_folk_files.add(res["filename"])
                    existing_all_tkeys.add(res["tk"])
                    existing_all_loose.add(res["lk"])
                    for ak in res["alias_keys"]:
                        if ak:
                            existing_all_tkeys.add(ak)
                    if len(ivs) >= ngram_len:
                        for k in range(min(len(ivs) - ngram_len + 1, 8)):
                            interval_ngrams.setdefault(ivs[k:k + ngram_len], res["filename"])
                    batch_buf.append(res)

            if not batch_buf:
                break

            batch_num += 1
            if not args.dry_run:
                written_paths: list[str] = []
                for item in batch_buf:
                    out_p = REPO / "src/folk" / item["filename"]
                    out_p.write_text(item["tera"], encoding="utf-8")
                    written_paths.append(str(out_p.relative_to(REPO)))
                chk = subprocess.run(
                    [sys.executable, "-m", "scripts.check_all", "--inputs", *written_paths],
                    cwd=REPO,
                    capture_output=True,
                    text=True,
                    check=False,
                )
                if chk.returncode != 0:
                    print(f"ERROR in check_all on sub-batch {batch_num}:", file=sys.stderr)
                    print(chk.stderr, file=sys.stderr)
                    for wp in written_paths:
                        (REPO / wp).unlink(missing_ok=True)
                    return 1

            b_notes = sum(x["pitch_count"] for x in batch_buf)
            b_chords = sum(1 for x in batch_buf if x["has_chords"])
            total_pitch_events += b_notes
            selected.extend(batch_buf)
            print(
                f"Sub-batch {batch_num:>2}/{total_batches} OK: +{len(batch_buf)} tunes "
                f"(total {len(selected)}/{target_count}, pop {batch_buf[0]['tunebooks']}..{batch_buf[-1]['tunebooks']}, "
                f"chords={b_chords}, notes={b_notes})",
                flush=True,
            )

    print("\n=== SUMMARY ===")
    print(f"Selected: {len(selected)} / {target_count}")
    print(f"Total pitched-note events (M audit): {total_pitch_events:,}")
    print(f"With chords (doChords = true): {sum(1 for x in selected if x['has_chords'])}")
    print(f"Melody-only (doChords = false): {sum(1 for x in selected if not x['has_chords'])}")
    if selected:
        pops = [x["tunebooks"] for x in selected]
        print(f"Popularity range: {max(pops)} down to {min(pops)} tunebooks")
        types_cnt: dict[str, int] = defaultdict(int)
        for x in selected:
            types_cnt[x["type"]] += 1
        print("Forms:", ", ".join(f"{k}:{v}" for k, v in sorted(types_cnt.items(), key=lambda kv: -kv[1])))
    print("Skip stats:", dict(sorted(skip_stats.items())))

    manifest = [
        {k: v for k, v in x.items() if k not in ("tera", "ivs", "alias_keys")}
        for x in selected
    ]
    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    args.manifest.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Manifest saved to {args.manifest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
