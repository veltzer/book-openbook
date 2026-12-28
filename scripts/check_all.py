#!/usr/bin/env python

"""
Source checks for the song sources, migrated from the old `make check_all`
target and the retired scripts/check.py to the tera song tree under src/.

Invoked either with an explicit file list or via the rsconstruct
mass_generator contract (which avoids passing 9,000+ paths on bwrap's
command line):

    python -m scripts.check_all \
        --inputs src/... \
        --output-files out/checks/check_all.stamp

    python -m scripts.check_all \
        --src-dir src \
        --output-files out/checks/check_all.stamp

On success the stamp file is written; on any finding every error is printed
to stderr as file:line: reason and the exit code is 1.

With --json, findings are emitted to stdout as one JSON object per line
(file, line, reason, snippet), so editor plugins can consume them without
parsing the human-oriented "file:line: reason" text.
"""

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import asdict, dataclass
from pathlib import Path

# the tunes of these books get extra conventions checks (was src/openbook
# in make); the rockbook's older songs predate the conventions
JAZZ_PREFIX = (
    "src/openbook/",
    "src/country/",
    "src/pop/",
    "src/folk/",
    "src/gospel/",
    "src/christmas/",
)
# stray legacy attrs, replaced by the [[youtube]] array on 2026-09-27
LEGACY_YOUTUBE = re.compile(r"^\s*(idyoutube\d+|idyoutuberemark\d+)\s*=")
# a \myMark must name a song section
MYMARK_SECTIONS = re.compile(r"[A-L]|Intro|End|Instr")
# multiple authors are comma separated, never "X and Y"
AUTHORS_AND = re.compile(r"(composer|poet)\s*=\s*\".* and .*\"")
# tera part blocks, e.g. {% if part == "VoiceReal" %}
PART_IF = re.compile(r"\{%-?\s*if part == \"(\w+)\"")
PART_END = re.compile(r"\{%-?\s*endif")
# every song has a uuid of its own (front matter line `uuid = "..."`)
UUID_LINE = re.compile(r"^uuid\s*=\s*\"([^\"]*)\"")
# a tune appears once in a book: the front matter title, subtitle and
# composer lines (the first of each in a file; later tables have none)
TITLE_LINE = re.compile(r"^title\s*=\s*\"(.*)\"\s*$")
SUBTITLE_LINE = re.compile(r"^subtitle\s*=\s*\"(.*)\"\s*$")
COMPOSER_LINE = re.compile(r"^composer\s*=\s*\"(.*)\"\s*$")
# leading words that do not tell two titles apart
ARTICLES = ("the", "a", "an")
# composer entries that name nobody
NOBODY = ("traditional", "unknown", "anonymous")


def title_key(title: str) -> str:
    """ a title reduced to what tells tunes apart: "The Moontrane" and
    "Moontrane", "Pfrancing (No Blues)" and "Pfrancing" are one tune """
    text = "".join(
        char for char in unicodedata.normalize("NFKD", title)
        if not unicodedata.combining(char)
    )
    text = re.sub(r"\([^)]*\)", " ", text.lower().replace("&", " and "))
    words = re.sub(r"[^\w ]", "", text.replace("-", " ").replace("_", " ")).split()
    while len(words) > 1 and words[0] in ARTICLES:
        words = words[1:]
    return " ".join(words)


def composer_names(composer: str) -> frozenset[str]:
    """ the surnames of a composer attribute, for telling apart two tunes
    that share a title (Victor Feldman's "Rio" and Roberto Menescal's) """
    names = set()
    for person in composer.split(","):
        words = re.sub(r"[^\w ]", "", person.lower()).split()
        if words and words[-1] not in NOBODY:
            names.add(words[-1])
    return frozenset(names)


def book_of(path: Path) -> str:
    """ the book a song belongs to: its directory under src/ (the rockbook
    nests by artist), or the song's own directory outside the tree """
    parts = path.parts
    if "src" in parts[:-2]:
        return parts[parts.index("src") + 1]
    return str(path.parent)


@dataclass(frozen=True)
class Finding:
    """ one check finding """
    file: str
    line: int
    reason: str
    snippet: str = ""


class Checker:
    """ Accumulates findings over the checked files """

    def __init__(self) -> None:
        self.findings: list[Finding] = []
        # uuid -> first file that declared it, for the cross-file check
        self.uuids: dict[str, str] = {}
        # (book, title key) -> the (file, composer surnames, is it the
        # title) of the tunes seen under that name, for the cross-file check
        self.titles: dict[tuple[str, str], list[tuple[str, frozenset[str], bool]]] = {}

    @property
    def errors(self) -> int:
        """ number of findings so far """
        return len(self.findings)

    def error(self, file: str, num: int, reason: str, line: str = "") -> None:
        """ report a single finding """
        self.findings.append(Finding(file=file, line=num, reason=reason, snippet=line))
        print(f"{file}:{num}: {reason} {line}".rstrip(), file=sys.stderr)

    def check_line(self, file: str, num: int, line: str) -> None:
        """ context-free per-line checks (the old grep based targets) """
        if line != line.rstrip():
            self.error(file, num, "trailing whitespace")
        if " \t" in line or "\t " in line:
            self.error(file, num, "line has tabs and spaces mixed")
        if "\\myMark" in line and not MYMARK_SECTIONS.search(line):
            self.error(file, num, "naked myMark", line)
        if AUTHORS_AND.search(line):
            self.error(file, num, "composer/poet with 'and'", line)
        if "%% part" in line and "\"" not in line:
            self.error(file, num, "part without a quoted name", line)
        if "\\alternative" in line and "}" not in line:
            self.error(file, num, "alternative without closing brace", line)
        if "\\tempo " in line and "\"" not in line:
            self.error(file, num, "tempo without a quoted name", line)
        if "\\myEndLine" in line and "%%" in line:
            self.error(file, num, "myEndLine and comment on the same line", line)
        if "relative" in line and not line.endswith("\\relative c' {"):
            self.error(file, num, "relative which is not standard", line)
        if re.search(r"copyright\s*=\s*\"\"", line):
            self.error(file, num, "empty copyright")
        if "\\bar" in line or "\\include" in line or "\\break" in line:
            self.error(file, num, "use of illegal lilypond symbol", line)
        if LEGACY_YOUTUBE.match(line):
            self.error(file, num, "legacy idyoutube* attr; use [[youtube]]", line)

    def check_uuid(self, file: str, num: int, uuid: str) -> None:
        """ a uuid may appear in one song only """
        first = self.uuids.setdefault(uuid, file)
        if first != file:
            self.error(file, num, f"duplicate uuid (also in {first})", uuid)

    def check_title(
        self, path: Path, num: int, title: str, subtitle: str, composer: str,
    ) -> None:
        """ a tune may appear once in a book, under its title or under an
        alternate title that another tune carries as its subtitle
        ("The Peanut Vendor", subtitle "El Manisero"). Two tunes may share
        a name only when their composers show that they are different
        tunes; two subtitles may be equal (songs of one show) """
        names = composer_names(composer)
        book = book_of(path)
        aliases = [(title_key(title), True)]
        aliases += [(title_key(part), False) for part in subtitle.split("/")]
        reported = False
        for key, is_title in aliases:
            if not key:
                continue
            seen = self.titles.setdefault((book, key), [])
            for first, first_names, first_is_title in seen:
                if reported or first == str(path) or not (is_title or first_is_title):
                    continue
                if not names or not first_names or names & first_names:
                    self.error(str(path), num, f"duplicate tune (also in {first})", title)
                    reported = True
            seen.append((str(path), names, is_title))

    def check_jazz_line(self, file: str, num: int, line: str) -> None:
        """ per-line checks that only apply to the jazz tunes """
        if "\\key" in line and "major" not in line and "minor" not in line:
            self.error(file, num, "key is neither major nor minor", line)

    def check_tempo_time_key(self, file: str, num: int, line: str, state: int) -> int:
        """ enforce the \\tempo, \\time, \\key declaration order """
        if state == 2:
            if "\\key" not in line:
                self.error(file, num, "key after tempo", line)
            return 0
        if state == 1:
            if "\\time" not in line:
                self.error(file, num, "time after key", line)
            return 2
        if "\\tempo" in line:
            return 1
        return 0

    def check_file(self, path: Path) -> None:
        """ check a single source file """
        file = str(path)
        jazz = file.startswith(JAZZ_PREFIX)
        text = path.read_text(encoding="utf-8")
        lines = text.split("\n")
        part: str | None = None
        prev = None
        prevprev = None
        tempo_time_key = 0
        title: tuple[int, str] | None = None
        subtitle = ""
        composer = ""
        for num, line in enumerate(lines, start=1):
            if match := PART_IF.search(line):
                part = match.group(1)
            elif PART_END.search(line):
                part = None
            self.check_line(file, num, line)
            if match := UUID_LINE.match(line):
                self.check_uuid(file, num, match.group(1))
            if title is None and (match := TITLE_LINE.match(line)):
                title = (num, match.group(1))
            if not subtitle and (match := SUBTITLE_LINE.match(line)):
                subtitle = match.group(1)
            if not composer and (match := COMPOSER_LINE.match(line)):
                composer = match.group(1)
            if jazz:
                self.check_jazz_line(file, num, line)
            if part is not None and part.startswith("Voice") and "\\myEndLine" in line:
                self.error(file, num, "myEndLine inside a voice part", line)
            if part is not None and part.startswith("Chords") and "\\myMark" in line and prev != "":
                self.error(file, num, "myMark with no empty line before it", line)
            if "%% part" in line and prev != "":
                self.error(file, num, "part with no empty line before it", line)
            if "%% part" in line and prev == "" and prevprev == "":
                self.error(file, num, "part with two empty lines before it", line)
            tempo_time_key = self.check_tempo_time_key(
                file, num, line, tempo_time_key)
            prevprev = prev
            prev = line
        if title is not None:
            self.check_title(path, title[0], title[1], subtitle, composer)
        if jazz:
            if "\\myMark" not in text:
                self.error(file, 0, "no myMark in jazz tune")
            if "alternative" in text and "myEndLineVolta" not in text:
                self.error(file, 0, "alternative without myEndLineVolta")


def main() -> int:
    """ main entry point """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", nargs="+", required=False, default=[])
    parser.add_argument(
        "--src-dir", required=False, default=None,
        help="scan this directory for *.ly.tera files instead of passing --inputs",
    )
    parser.add_argument(
        "--output-files", nargs="+", required=False, default=[], dest="output_files",
    )
    parser.add_argument(
        "--predict", action="store_true",
        help="print the JSON manifest of output files for rsconstruct mass_generator",
    )
    parser.add_argument(
        "--json", action="store_true",
        help="emit findings as one JSON object per line on stdout",
    )
    args = parser.parse_args()
    if not args.inputs and args.src_dir is None:
        parser.error("one of --inputs or --src-dir is required")
    paths: list[Path] = [Path(name) for name in args.inputs]
    if args.src_dir is not None:
        paths.extend(sorted(Path(args.src_dir).rglob("*.ly.tera")))
    song_paths = [
        path for path in paths
        if str(path).endswith(".ly.tera") and "src/include/" not in str(path)
    ]
    if args.predict:
        sources = [str(path) for path in song_paths]
        outputs = [{"path": name, "sources": sources} for name in args.output_files]
        sys.stdout.write(json.dumps({"version": 1, "outputs": outputs}) + "\n")
        return 0
    checker = Checker()
    for path in song_paths:
        # inputs may carry this script itself (declared for dependency
        # tracking); the shared include is a template fragment, not a song
        checker.check_file(path)
    if args.json:
        for finding in checker.findings:
            sys.stdout.write(json.dumps(asdict(finding), ensure_ascii=False) + "\n")
        sys.stdout.flush()
    if checker.errors > 0:
        print(f"check_all: {checker.errors} error(s)", file=sys.stderr)
        return 1
    for output in args.output_files:
        stamp = Path(output)
        stamp.parent.mkdir(parents=True, exist_ok=True)
        stamp.write_text("", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
