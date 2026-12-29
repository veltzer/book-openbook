#!/usr/bin/env python3
"""
Update doc/IMPORT_PROOFREADING.md and PLAN.md after importing a TheSession batch.

Reads the JSON manifest written by `importers.thesession_import` and updates:
  - doc/IMPORT_PROOFREADING.md: scope counts, M-check totals, Additional archive
    batches table, Batch N description paragraph, No chords range, and sorted
    Tune inventory rows.
  - PLAN.md: folk tune count and ABC batch count/summary.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parent.parent

ORDINALS: dict[int, str] = {
    21: "twenty-first", 22: "twenty-second", 23: "twenty-third",
    24: "twenty-fourth", 25: "twenty-fifth", 26: "twenty-sixth",
    27: "twenty-seventh", 28: "twenty-eighth", 29: "twenty-ninth",
    30: "thirtieth", 31: "thirty-first", 32: "thirty-second",
    33: "thirty-third", 34: "thirty-fourth", 35: "thirty-fifth",
    36: "thirty-sixth", 37: "thirty-seventh", 38: "thirty-eighth",
    39: "thirty-ninth", 40: "fortieth", 41: "forty-first",
    42: "forty-second", 43: "forty-third", 44: "forty-fourth",
    45: "forty-fifth", 46: "forty-sixth", 47: "forty-seventh",
    48: "forty-eighth", 49: "forty-ninth", 50: "fiftieth",
}

FORM_PLURALS: dict[str, str] = {
    "reel": "reels",
    "jig": "jigs",
    "waltz": "waltzes",
    "polka": "polkas",
    "hornpipe": "hornpipes",
    "slip jig": "slip jigs",
    "strathspey": "strathspeys",
    "barndance": "barndances",
    "march": "marches",
    "slide": "slides",
    "mazurka": "mazurkas",
    "three-two": "three-twos",
}


def format_flags(item: dict[str, Any]) -> str:
    parts: list[str] = []
    assumed: list[int] = item.get("assumed_starts", [])
    if assumed:
        parts.append("Endings: " + ", ".join(f"forward repeat assumed at {m}" for m in assumed))
    if not item["has_chords"]:
        parts.append("No chords")
    return "; ".join(parts) if parts else "-"


def format_forms_list(items: list[dict[str, Any]]) -> str:
    counts = Counter(str(x["type"]) for x in items)
    ordered = [FORM_PLURALS.get(k, k + "s") for k, _ in counts.most_common()]
    if len(ordered) == 1:
        return ordered[0]
    return ", ".join(ordered[:-1]) + ", and " + ordered[-1]


def update_import_proofreading(batch_num: int, manifest: list[dict[str, Any]]) -> None:
    path = REPO / "doc/IMPORT_PROOFREADING.md"
    text = path.read_text(encoding="utf-8")

    prev_batch = batch_num - 1
    added = len(manifest)
    added_notes = sum(int(x["pitch_count"]) for x in manifest)
    chords_cnt = sum(1 for x in manifest if x["has_chords"])
    melody_only_cnt = added - chords_cnt
    max_pop = max(int(x["tunebooks"]) for x in manifest)
    min_pop = min(int(x["tunebooks"]) for x in manifest)
    num_forms = len({str(x["type"]) for x in manifest})
    forms_str = format_forms_list(manifest)

    # 1. Header prose: update batch list cleanly whether 400 or custom size
    prev_ord = ORDINALS.get(prev_batch, f"{prev_batch}th")
    cur_ord = ORDINALS.get(batch_num, f"{batch_num}th")
    sub_batches = added // 10
    sub_batch_word = {
        10: "ten", 20: "twenty", 40: "forty", 50: "fifty", 100: "one hundred",
    }.get(sub_batches, str(sub_batches))

    if added == 400 and f"twenty-first through {prev_ord} batches" in text:
        text, n = re.subn(
            rf"twenty-first through {re.escape(prev_ord)} batches",
            f"twenty-first through {cur_ord} batches",
            text,
            count=1,
        )
    elif f"a {added}-tune {prev_ord} batch from TheSession.org" in text:
        text, n = re.subn(
            rf"a {added}-tune {re.escape(prev_ord)} batch from TheSession\.org \(in {re.escape(sub_batch_word)} serial batches of ten\)\.",
            f"{added}-tune {prev_ord} through {cur_ord} batches from TheSession.org (each in {sub_batch_word} serial batches of ten).",
            text,
            count=1,
        )
    elif f"{added}-tune " in text and f"through {prev_ord} batches from TheSession.org" in text:
        text, n = re.subn(
            rf"through {re.escape(prev_ord)} batches from TheSession\.org",
            f"through {cur_ord} batches from TheSession.org",
            text,
            count=1,
        )
    else:
        text, n = re.subn(
            r"(from the Nottingham Music Database and TheSession\.org \(ABC notation, [^\)]+\))\.",
            rf"\1, and a {added}-tune {cur_ord} batch from TheSession.org (in {sub_batch_word} serial batches of ten).",
            text,
            count=1,
        )
    if n != 1:
        raise ValueError(f"Could not update header prose for batch {batch_num}")

    # 2. Scope line: **N archive imports** (4902 Wikifonia MusicXML imports and M Nottingham/TheSession ABC imports)
    def bump_scope(m: re.Match[str]) -> str:
        total_imp = int(m.group(1)) + added
        abc_imp = int(m.group(2)) + added
        return (
            f"Scope: the **{total_imp} archive imports** "
            f"(4902 Wikifonia MusicXML imports and {abc_imp} Nottingham/TheSession ABC imports)"
        )

    text, n = re.subn(
        r"Scope: the \*\*(\d+) archive imports\*\* \(4902 Wikifonia MusicXML imports and (\d+) Nottingham/TheSession ABC imports\)",
        bump_scope,
        text,
        count=1,
    )
    if n != 1:
        raise ValueError("Could not update Scope line")

    # 3. M check line: All N tunes matched, totaling X pitched-note events (... and Y in batch prev_batch).
    def bump_m_line(m: re.Match[str]) -> str:
        all_tunes = int(m.group(1)) + added
        total_notes = int(m.group(2).replace(",", "")) + added_notes
        before_and = m.group(3)
        prev_notes = m.group(4)
        return (
            f"All {all_tunes} tunes matched, totaling {total_notes:,} pitched-note events "
            f"({before_and}, {prev_notes} in batch {prev_batch}, and {added_notes:,} in batch {batch_num})."
        )

    text, n = re.subn(
        rf"All (\d+) tunes matched, totaling ([\d,]+) pitched-note events \((.+?), and ([\d,]+) in batch {prev_batch}\)\.",
        bump_m_line,
        text,
        count=1,
    )
    if n != 1:
        raise ValueError("Could not update M-check summary line")

    # 4. E check line: "and all N subsequent imports"
    def bump_e_line(m: re.Match[str]) -> str:
        return f"and all {int(m.group(1)) + added} subsequent imports"

    text, n = re.subn(r"and all (\d+) subsequent imports", bump_e_line, text, count=1)
    if n != 1:
        raise ValueError("Could not update E-check summary line")

    # 5. "all twenty-eight additional batches" -> updated word
    word_map = {
        28: "twenty-eight", 29: "twenty-nine", 30: "thirty",
        31: "thirty-one", 32: "thirty-two", 33: "thirty-three",
        34: "thirty-four", 35: "thirty-five", 36: "thirty-six",
        37: "thirty-seven", 38: "thirty-eight", 39: "thirty-nine",
        40: "forty", 41: "forty-one", 42: "forty-two", 43: "forty-three",
        44: "forty-four", 45: "forty-five", 46: "forty-six",
        47: "forty-seven", 48: "forty-eight", 49: "forty-nine", 50: "fifty",
    }
    if prev_batch in word_map and batch_num in word_map:
        text = text.replace(
            f"all {word_map[prev_batch]} additional batches",
            f"all {word_map[batch_num]} additional batches",
            1,
        )

    # 6. Additional archive batches table row
    prev_row_re = re.compile(rf"^(\| Batch {prev_batch} \(\d+\) \| .+\|)$", re.MULTILINE)
    new_row = f"| Batch {batch_num} ({added}) | {added} | {added_notes:,} | M, S, B, E |"
    text, n = prev_row_re.subn(rf"\1\n{new_row}", text, count=1)
    if n != 1:
        raise ValueError(f"Could not append Batch {batch_num} row to Additional archive batches table")

    # 7. Batches 21 to prev_batch prose references -> 21 to batch_num
    text = text.replace(f"batches 21 to {prev_batch}", f"batches 21 to {batch_num}")
    text = text.replace(f"and 22 to {prev_batch})", f"and 22 to {batch_num})")

    # 8. Insert Batch N narrative paragraph right before "## Tune inventory"
    if min_pop > 0:
        pop_desc = f"popularity range {max_pop} down\nto {min_pop} tunebooks"
    elif max_pop > 0:
        pop_desc = f"popularity range {max_pop} down\nto under 10 tunebooks"
    else:
        pop_desc = "under 10 tunebooks (ordered by setting count)"
    batch_para = (
        f"Batch {batch_num} adds {added} more public-domain traditional folk tunes in `src/folk/`\n"
        f"from TheSession.org (`adactio/TheSession-data`, {pop_desc} across {num_forms} traditional forms: {forms_str}), processed\n"
        f"serially in {sub_batch_word} batches of ten. Settings with chord symbols were preferred\n"
        f"when cleanly convertible, giving {chords_cnt} tunes with chords (`doChords = true`)\n"
        f"and {melody_only_cnt} melody-only (`doChords = false`). Every candidate was checked against\n"
        f"the corpus by title, alternate title, loose spelling variants, and melody\n"
        f"interval sequence; each batch of ten passed the ABC-to-LilyPond note audit\n"
        f"({added_notes:,} pitched-note events), `scripts.check_all`, and individual\n"
        f"LilyPond engraving with no tune-specific warnings.\n\n"
    )
    marker = "## Tune inventory\n"
    if marker not in text:
        raise ValueError("Could not find '## Tune inventory'")
    text = text.replace(marker, batch_para + marker, 1)

    # 9. Merge new rows into the Tune inventory table in sorted (title.lower(), row.lower()) order
    inv_idx = text.index(marker)
    before_inv = text[:inv_idx]
    inv_part = text[inv_idx:]
    inv_lines = inv_part.splitlines()

    table_start = next(i for i, ln in enumerate(inv_lines) if ln.startswith("| ["))
    table_end = table_start
    while table_end < len(inv_lines) and inv_lines[table_end].startswith("| ["):
        table_end += 1

    existing_rows = inv_lines[table_start:table_end]
    new_rows = [
        f"| [{item['title']}](../src/folk/{item['filename']}) | Batch {batch_num} ({added}) | M, S, B, E | {format_flags(item)} |"
        for item in manifest
    ]

    def row_sort_key(row: str) -> tuple[str, str]:
        m = re.match(r"\| \[([^\]]+)\]", row)
        t = m.group(1) if m else row
        return (t.lower(), row.lower())

    merged_rows = sorted(existing_rows + new_rows, key=row_sort_key)
    new_inv_lines = inv_lines[:table_start] + merged_rows + inv_lines[table_end:]
    text = before_inv + "\n".join(new_inv_lines) + "\n"

    path.write_text(text, encoding="utf-8")
    print(f"Updated {path} (+{len(new_rows)} rows, total inventory rows={len(merged_rows)})")


def update_plan_md(batch_num: int, manifest: list[dict[str, Any]]) -> None:
    path = REPO / "PLAN.md"
    text = path.read_text(encoding="utf-8")
    added = len(manifest)
    prev_batch = batch_num - 1

    folk_count = sum(1 for _ in (REPO / "src/folk").rglob("*.ly.tera"))
    text, n = re.subn(r"`src/folk/` \(\d+\)", f"`src/folk/` ({folk_count})", text, count=1)
    if n != 1:
        raise ValueError("Could not update src/folk count in PLAN.md")

    def bump_abc(m: re.Match[str]) -> str:
        return f"- {int(m.group(1)) + added} public-domain traditional ABC tunes"

    text, n = re.subn(r"- (\d+) public-domain traditional ABC tunes", bump_abc, text, count=1)
    if n != 1:
        raise ValueError("Could not update ABC tune count in PLAN.md")

    if added == 400 and f"batches 23 through {prev_batch} with 400 folk tunes each" in text:
        text, n = re.subn(
            rf"batches 23 through {prev_batch} with 400 folk tunes each",
            f"batches 23 through {batch_num} with 400 folk tunes each",
            text,
            count=1,
        )
    elif f"plus batch {prev_batch} with {added} folk tunes" in text:
        sub_batches = added // 10
        sub_word = {10: "ten", 20: "twenty", 40: "forty", 50: "fifty", 100: "one hundred"}.get(sub_batches, str(sub_batches))
        text, n = re.subn(
            rf"plus batch {prev_batch} with {added} folk tunes in {re.escape(sub_word)} batches of 10",
            f"plus batches {prev_batch} through {batch_num} with {added} folk tunes each in {sub_word} batches of 10",
            text,
            count=1,
        )
    elif f"through {prev_batch} with {added} folk tunes each" in text:
        text, n = re.subn(
            rf"through {prev_batch} with {added} folk tunes each",
            f"through {batch_num} with {added} folk tunes each",
            text,
            count=1,
        )
    else:
        sub_batches = added // 10
        sub_word = {10: "ten", 20: "twenty", 40: "forty", 50: "fifty", 100: "one hundred"}.get(sub_batches, str(sub_batches))
        text, n = re.subn(
            r"(from TheSession\.org —\n  each added serially in [^\)]+)\)",
            rf"\1, plus batch {batch_num} with {added} folk tunes in {sub_word} batches of 10)",
            text,
            count=1,
        )
    if n != 1:
        raise ValueError("Could not update batch range in PLAN.md")

    path.write_text(text, encoding="utf-8")
    print(f"Updated {path} (folk={folk_count}, through batch {batch_num})")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", type=int, required=True, help="Batch number (e.g. 29)")
    parser.add_argument("--manifest", type=Path, required=True, help="JSON manifest from thesession_import.py")
    args = parser.parse_args()

    manifest: list[dict[str, Any]] = json.loads(args.manifest.read_text(encoding="utf-8"))
    update_import_proofreading(args.batch, manifest)
    update_plan_md(args.batch, manifest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
