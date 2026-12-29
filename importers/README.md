# Tune Importers

Reusable scripts for importing public-domain traditional tunes from
[TheSession-data](https://github.com/adactio/TheSession-data) into `src/folk/`
and updating `doc/IMPORT_PROOFREADING.md` and `PLAN.md`.

## Scripts

- `thesession_import.py` — Fetches (or reuses cached) `tunes.json`,
  `tune_popularity.json`, and `aliases.json` from `adactio/TheSession-data`,
  filters to public-domain traditional / pre-1928 repertoire, deduplicates
  against the entire repository by title, subtitle, loose spelling variants,
  TheSession aliases, and 16-interval melody n-grams, converts ABC notation to
  `.ly.tera` files, verifies every tune with an independent written-order
  pitched-note audit (M check), individual LilyPond PDF + unfolded MIDI
  engraving with zero tune-specific warnings (E check), and `scripts.check_all`
  (S check) in serial sub-batches of 10.
- `update_register.py` — Updates `doc/IMPORT_PROOFREADING.md` and `PLAN.md`
  from the JSON manifest written by `thesession_import.py`.

## Usage

Import another 400 tunes (continuing automatically after the last imported
TheSession tune in popularity order):

```bash
uv run python -m importers.thesession_import \
    --count 400 \
    --data-dir /tmp/thesession-data \
    --manifest /tmp/thesession-data/batch_manifest.json
```

Preview candidate selection without writing any files or invoking LilyPond:

```bash
uv run python -m importers.thesession_import \
    --count 400 \
    --data-dir /tmp/thesession-data \
    --manifest /tmp/thesession-data/batch_dryrun.json \
    --dry-run
```

Update `doc/IMPORT_PROOFREADING.md` and `PLAN.md` for batch N:

```bash
uv run python -m importers.update_register \
    --batch 29 \
    --manifest /tmp/thesession-data/batch_manifest.json
```

Then run the repository checks and build:

```bash
uv run python -m scripts.check_all --src-dir src
uv run pytest
rsconstruct build
```
