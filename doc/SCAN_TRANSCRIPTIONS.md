# Scan transcriptions

Tunes in `src/openbook` that were transcribed **by eye** from the scanned
Real Book pages in `real_books_archive.gi`, because no machine-readable
version exists. Unlike the MusicXML imports (see
[IMPORT_PROOFREADING.md](IMPORT_PROOFREADING.md)), nothing checks these
mechanically: every one is an unverified transcription until someone
proofreads it against the scan and by ear. Each tune's Doc part lists the
measures whose reading was uncertain.

All of them have `typesetter = "OpenBook contributors (transcribed from
scan)"`, `completion = "2"` and a `location` of `rbk<book>:<printed page>`.
Each was engraved on its own with no LilyPond warnings and compared with
its scan measure by measure.

## Sources

| Book | PDF | PDF page |
| --- | --- | --- |
| rbk1 | `Real Book Vol 1.pdf` (handwritten) | printed page + 8 |
| rbk2 | `realbk2.pdf` (handwritten) | printed page + 7 |
| rbk3 | `The Real Book of Jazz Volume III.pdf` (typeset) | printed page + 5 |

## Pilot (20 tunes tried, 8 kept)

| Tune | Location | Uncertain readings |
| --- | --- | --- |
| [52nd Street Theme](../src/openbook/fifty_second_street_theme.ly.tera) | rbk2:93 | bridge accidentals; measures 9, 14, 16 |
| [Emanon](../src/openbook/emanon.ly.tera) | rbk3:73 | none |
| [Godchild](../src/openbook/godchild.ly.tera) | rbk3:100 | measure 2 rhythm; chord positions in measures |
| [Hackensack](../src/openbook/hackensack.ly.tera) | rbk2:131 | none recorded |
| [Lament](../src/openbook/lament.ly.tera) | rbk1:257 | key signature; measures 3, 6, 14, 16; coda/Fine layout |
| [Little Sunflower](../src/openbook/little_sunflower.ly.tera) | rbk2:216 | measures 1, 4, 5 |
| [Old Folks](../src/openbook/old_folks.ly.tera) | rbk3:218 | chord positions in measures |
| [Seven Steps To Heaven](../src/openbook/seven_steps_to_heaven.ly.tera) | rbk1:379 | intro bars 3-5; measures 9-12, 14 |

Twelve pilot tunes were not kept.

- Unreadable handwriting, so nothing was written: Inner Urge, Pinocchio
  and The Sidewinder.
- Too much of the melody guessed, so the transcriptions were discarded:
  E.S.P., Fall, Forest Flower, Freedom Jazz Dance and I Mean You.
- Incomplete or doubtful: Manteca, whose montuno intro was not read;
  West Coast Blues and Witch Hunt, which were blurred and whose key was
  assumed; and Speak Like A Child, whose second voice was guessed.

The typeset third book reads reliably. The handwritten first and second
books do so only where the hand is clean.
