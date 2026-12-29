# Imported Tune Proofreading Register

Status recorded on **2026-11-03**. The initial 328 imports were reviewed at
source snapshot `412ab688`; two additional 200-tune archive batches and a
100-tune third batch were added on the same day. A 100-tune fourth batch
and a 100-tune fifth batch were added on 2026-12-08, and a 200-tune
sixth batch on the same day. A 34-tune eighth batch was added on
2026-12-20, and on 2026-12-22 a
200-tune ninth batch, a 504-tune tenth and a 200-tune eleventh batch,
most of them for the genre books, a 300-tune twelfth batch of
public-domain tunes, and on 2026-12-28 a 100-tune thirteenth batch (in ten
serial batches of ten), 200-tune fourteenth, fifteenth and sixteenth
batches (each in twenty serial batches of ten), and 400-tune
seventeenth, eighteenth, nineteenth and twentieth batches (each in forty serial batches of ten), plus 400-tune twenty-first through twenty-sixth batches of public-domain traditional tunes from the Nottingham Music Database and TheSession.org (ABC notation, each in forty serial batches of ten).
Scope: the **7302 archive imports** (4902 Wikifonia MusicXML imports and 2400 Nottingham/TheSession ABC imports) in `src/openbook` and the genre books
(`src/country`, `src/pop`, `src/folk`, `src/gospel`, `src/christmas`,
`src/classical` and `src/rockbook`), not the rest of the books. On 2026-12-22, 13 imports were
removed from `src/openbook` because the tune was already there under another
file (a spelling variant or an alternate title); their rows are gone, and the
per-batch and per-flag counts below still describe the batches as imported.
No tune in this register has completed full musical proofreading.

This is a historical record of checks actually performed, not a claim that the
archived music or its copyright statements are authoritative. Recheck an entry
after changing its music. Keep the tune's own `Doc` TODOs until the corresponding
musical review is complete.

## Completed check methods

| Code | Check performed | Limits |
| --- | --- | --- |
| M | Compared the LilyPond melody's written-order pitched-note sequence with that tune's archived MusicXML: note count, note names, octaves, alterations, and metered durations as exact fractions. All 7315 tunes matched, totaling 980,104 pitched-note events (36,961 initial, 26,006 in batch 1, 25,441 in batch 2, 12,617 in batch 3, 11,857 in batch 4, 12,541 in batch 5, 24,928 in batch 6, 21,571 in batch 7, 5,362 in batch 8, 23,765 in batch 9, 69,302 in batch 10, 31,159 in batch 11, 32,292 in batch 12, 19,077 in batch 13, 34,911 in batch 14, 34,868 in batch 15, 34,002 in batch 16, 61,897 in batch 17, 54,001 in batch 18, 76,548 in batch 19, 64,736 in batch 20, 41,344 in batch 21, 44,322 in batch 22, 47,375 in batch 23, 44,598 in batch 24, 44,152 in batch 25, and 44,471 in batch 26). | Grace-note pitches were included, but their unmetered performance durations were not compared. This did not compare rests, ties, articulation, note onset positions, or the unfolded performance order. Agreement with an import source does not prove that source is musically correct. |
| S | Ran `uv run python -m scripts.check_all --inputs src/openbook/*.ly.tera`. | Source conventions and UUID consistency, not musical correctness. |
| B | Regenerated the integrated book PDF, its index, and embedded bookmarks. | Successful engraving, not a manual inspection of every page or a playback review. |
| A | Checked the corrected altered-dominant chords against the archived `7alt` symbols, verified their actual LilyPond pitch-class sets, and confirmed altered-chord labels in rendered output. | Only the four corrected chords detailed below; other harmonies remain unreviewed. |
| V | Restored the specified repeat endings from the archived MusicXML and checked the unfolded lengths of both melody and chord streams. | Only the corrected volta structures, not D.C./D.S./coda/Fine playback routing. |
| E | Compiled the individual tune's PDF with `scripts.wrapper_lilypond_song`, directly or through rsconstruct. | The five initially corrected tunes and all 6987 subsequent imports; compilation is not full visual proofreading. |
| P | Visually inspected the corrected ending brackets in the individual PDF; also inspected the integrated book page for September in the Rain. | Only the affected ending notation, not every symbol on the page. |
| I | Matched Bouncin' with Bud's source-page reference and printed copyright notice to the scanned page. | Transcription of the notice, not permission to redistribute or a legal determination. |

The full-cohort M comparison used a one-off MusicXML/LilyPond audit, not a
committed regression test. It read each source member identified in the tune's
`Doc` block from the local `real_books_archive.gi/Wikifonia.tar.xz`, extracted
LilyPond `NoteEvent` pitches and durations, and compared the written sequences.
The local archive is not required merely to read this register.

## Corrections and additional checks

| Tune | Correction and evidence |
| --- | --- |
| [Bouncin' with Bud](../src/openbook/b/bouncin_with_bud.ly.tera) | Restored F7alt at source measure 32 using the book's altered-dominant notation. Corrected the reference to `New Real Book 1.pdf`, PDF page 45 / printed page 37, and transcribed that page's 1947 Embassy Music copyright notice instead of the notice from the previously referenced, unrelated page. |
| [Detour Ahead](../src/openbook/d/detour_ahead.ly.tera) | Restored B7alt at source measures 11 and 15; verified both altered-dominant pitch-class sets and rendered labels. |
| [Lonnie's Lament](../src/openbook/l/lonnies_lament.ly.tera) | Restored G7alt at source measure 13; verified the altered-dominant pitch-class set. The archived MusicXML and reference scan use differing chord treatments, so this preserves the imported version rather than claiming the editions agree. |
| [I Wanna Be Loved by You](../src/openbook/i/i_wanna_be_loved_by_you.ly.tera) | Restored the first ending and the shared second/third ending. Melody and chords each unfold to 24 whole-note units before applying the printed D.C. al Fine instruction. Visually inspected the ending brackets. |
| [September in the Rain](../src/openbook/s/september_in_the_rain.ly.tera) | Restored the three-pass AABA form with separate first, second, and third endings, instead of two independent repeats. Melody and chords each unfold to 32 whole-note measures plus the quarter-note pickup (`129/4` whole-note units). Visually inspected the ending brackets. |

Measure references here and in the inventory are **one-based written MusicXML
measure positions, including any pickup**, not unfolded performance bar numbers.

## Checks still open for every listed tune

- [ ] Compare the complete melody with an independent historic/authoritative
      edition and check it by ear; the source itself can contain errors.
- [ ] Review all chord roots, qualities, alterations, slash basses, changes,
      durations, and placement. A does not sign off the rest of a tune's chords.
- [ ] Review rests and note onsets, ties/slurs, tuplets, grace-note placement,
      pickups, bar lengths, key signatures, and meter changes in context.
- [ ] Trace the complete performance form, including repeats, endings,
      D.C./D.S., segno, coda, and Fine; check actual playback where applicable.
- [ ] Verify tempo and stylistic instructions against an appropriate reference.
- [ ] Inspect the entire individual score and book page for readability,
      accidental placement, collisions, line breaks, and page turns.
- [ ] Review source attribution, copyright notices, edition differences, and
      applicable reuse terms. I verifies one printed notice, not reuse rights.

These pending checks apply to **every inventory row**, including the five
initially corrected tunes and all twenty-six additional batches. A, V, P, and I
record narrowly scoped work; they do not close a whole-tune review item.

## Additional archive batches

| Batch | Added tunes | Source pitched-note events | Completed checks |
| --- | --- | --- | --- |
| Batch 1 (200) | 200 | 26,006 | M, S, B, E |
| Batch 2 (200) | 200 | 25,441 | M, S, B, E |
| Batch 3 (100) | 100 | 12,617 | M, S, B, E |
| Batch 4 (100) | 100 | 11,857 | M, S, B, E |
| Batch 5 (100) | 100 | 12,541 | M, S, B, E |
| Batch 6 (200) | 200 | 24,928 | M, S, B, E |
| Batch 7 (149) | 149 | 21,571 | M, S, B, E |
| Batch 8 (34) | 34 | 5,362 | M, S, B, E |
| Batch 9 (200) | 200 | 23,765 | M, S, B, E |
| Batch 10 (504) | 504 | 69,302 | M, S, B, E |
| Batch 11 (200) | 200 | 31,159 | M, S, B, E |
| Batch 12 (300) | 300 | 32,292 | M, S, B, E |
| Batch 13 (100) | 100 | 19,077 | M, S, B, E |
| Batch 14 (200) | 200 | 34,911 | M, S, B, E |
| Batch 15 (200) | 200 | 34,868 | M, S, B, E |
| Batch 16 (200) | 200 | 34,002 | M, S, B, E |
| Batch 17 (400) | 400 | 61,897 | M, S, B, E |
| Batch 18 (400) | 400 | 54,001 | M, S, B, E |
| Batch 19 (400) | 400 | 76,548 | M, S, B, E |
| Batch 20 (400) | 400 | 64,736 | M, S, B, E |
| Batch 21 (400) | 400 | 41,344 | M, S, B, E |
| Batch 22 (400) | 400 | 44,322 | M, S, B, E |
| Batch 23 (400) | 400 | 47,375 | M, S, B, E |
| Batch 24 (400) | 400 | 44,598 | M, S, B, E |
| Batch 25 (400) | 400 | 44,152 | M, S, B, E |
| Batch 26 (400) | 400 | 44,471 | M, S, B, E |

Batches 1 to 20 use notation from the local Wikifonia archive; batches 21 to 26 use public-domain ABC notation from the Nottingham Music Database and TheSession.org. Batches 1
to 5 and 7 take their references from the local real/fake-book PDF indexes;
batches 6 and 8 to 20 have none, but for two batch 9 tunes (see below). Batch 2 additionally uses the
searchable contents of `Hal Leonard Real Jazz Book.pdf` and an OCR reading
of the contents of `The Ultimate Broadway Fakebook.pdf`; its Jazz Fakebook
index mapping was checked against a scanned tune page. These index checks
identify repertoire, not a complete comparison of the music or its editions.
Batches 1 to 11 and 13 to 20 are not restricted to public-domain
compositions; batches 12 and 21 to 26 are (see below). Source rights
notices are retained, lyrics are omitted, and no redistribution permission
is asserted. Book-index page numbers are not claimed to be verified PDF
page numbers. Full musical proofreading remains open for all entries.

Batch 3 was converted with a strict converter that rejects, rather than
approximates, any MusicXML it cannot represent exactly: multiple voices or
parts, chord notes, grace notes, transposed or non-treble parts, unsupported
chord kinds, two chord symbols at one offset, irregular measures other than
a pickup or a short final bar, and repeat endings other than a plain
numbered 1, 2, ... sequence. Its references come only from the
`real_books_archive.gi/index` CSV files. Candidates whose title is already
in the book under another name were excluded by hand (e.g. Stardust, Over
the Rainbow, Corcovado, No More Blues, What a Difference a Day Makes).
Every batch 3 tune was compiled individually with LilyPond and produced no
tune-specific warnings.

Batch 4 was converted with a converter just as strict. It also rejects
navigation (segno, coda, D.C., D.S., Fine, in symbols or words), key and
meter changes, and ties that do not join two notes of the same pitch, so no
batch 4 tune carries a Spacing, Route, Endings or Ties flag. Two source
quirks were normalized: a hyphen after a tune's last lyric syllable was
dropped, and the short final bar of Five Long Years carries no bar check.
Lyrics keep the first verse of the archived MusicXML only. Candidates came
from the jazz, standards, blues, Django and Ultimate fake-book indexes;
besides titles already in the book (e.g. Green Dolphin Street, Slow Boat to
China, Corcovado), 20 converted pop and rock songs were left out by hand to
keep the batch to standards. Every batch 4 tune was compiled individually
with LilyPond and produced no tune-specific warnings.

Batch 5 drew on the candidates batch 4 could not take, so its converter
represents more of the archive, with the same flags the earlier batches
use for review: symbols stacked at one offset share the span evenly
(Spacing); segno and coda signs and D.C./D.S./Fine/coda words are printed
in written order (Route); a tie to a different pitch, or to nothing, is
dropped (Ties); and a first-ending bracket that stops before its repeat
sign is extended to the sign (Endings). It also accepts key and meter
changes, the 7sus4 and 9sus4 chords, and the shorthand chord kinds some
exports write (min, maj7, 7, a blank kind for a major triad, ...). Every
version of a title in the archive was tried, not only the first. Besides
titles already in the book (e.g. Over the Rainbow, Sunny Side of the
Street, Do Nothing Till You Hear From Me, Rock-a-Bye Your Baby), pop, rock
and country songs and a few novelty and patriotic numbers were left out by
hand. "(Transcribed)" was dropped from three archive titles, and Love
Letters in the Sand was taken out of capitals. Every batch 5 tune was
compiled individually with LilyPond and produced no tune-specific warnings.

Batch 6 goes past the book indexes, which batches 4 and 5 had used up:
the converter was run over the whole archive, and the 200 were chosen by
hand from tunes whose title is not in the book, by Great American Songbook,
jazz and Latin composers (Warren, Van Heusen, Berlin, Rodgers, Porter,
Gershwin, Arlen, Loesser, McHugh, Styne, Mancini, Legrand, Bacharach,
Strayhorn, Monk, Brubeck, Jobim, Baden Powell, Lecuona and others). Their
`location` is `Wikifonia`, as for the earlier archive-only imports, and
each tune's Doc part says it has no index entry. The converter and flags
are those of batch 5. Titles already in the book under a variant (From
This Moment On, Mack the Knife, Take Five, Watermelon Man, The Surrey with
the Fringe on Top, Manoir de mes reves, Jeannine, Struttin' with Some
Barbecue) were left out, as were novelty, children's and other numbers
less used as standards; the Pink Panther theme was dropped for two bar
check warnings. "(Transcribed)" was dropped from three archive titles.
Every batch 6 tune was compiled individually with LilyPond and produced no
tune-specific warnings.

Batch 7 returns to the book indexes, to take what is left of them: every
indexed title of the real books, the jazz and standards fake books, the
Parker Omnibooks, the Metheny songbook, the Django and blues fake books and
The Ultimate Fake Book that is not yet in the book and has a Wikifonia
version. Its `location` is the index reference again. The converter of
batch 5 was extended, still exactly: grace notes are kept as grace notes
(the M check matches them by pitch, without duration); a MusicXML forward
becomes a spacer rest; a bass-clef passage keeps its clef change; a part
marked to sound an octave below its written pitch keeps the written pitch
(transposing parts are still rejected); a part without a key signature is
set without one; numbered endings that cover several passes ("1, 2",
"1.2.") become one alternative of a longer volta; a direction with an
offset is placed at its offset; a removed chord degree is written with
`^`; and a seventh chord with a raised fifth takes further degrees. A tie
into a note that carries its own lyric syllable is dropped and flagged
under Ties. Each Doc part says which of these applied. Titles already in
the book under a variant (Over the Rainbow, On Green Dolphin Street, Slow
Boat to China, Sunny Side of the Street, Do Nothing Till You Hear From Me,
No More Blues, What a Difference a Day Makes, Corcovado, Autumn Leaves as
Les Feuilles Mortes, Beyond the Sea as La Mer, Under Paris Skies, Country
Roads) were left out, as were Subconscious-Lee, whose archived versions
disagree with each other, a Bb transposed part, and a few archive files
that set a different tune than the indexed title. Unlike batches 4 and 5,
the pop, rock and country songs of The Ultimate Fake Book were kept, since
they are what remains of that fake book. Capitalized and lower-case
archive titles were re-cased, and "(Transcribed)" was dropped from two.
About 140 indexed titles still have no exact conversion (a second voice,
chord notes, an unsupported chord or ending layout), and most of the
real books' jazz instrumentals have no Wikifonia version at all. Every
batch 7 tune was compiled individually with LilyPond and produced no
tune-specific warnings.

Batch 8 returns to the whole Wikifonia archive for 34 standards and jazz
tunes not yet in the book, by Strayhorn, Brubeck, Ellington, Gardel, Lara,
Gershwin, Porter, Berlin, Arlen, Van Heusen, Legrand, Rodgers, Carmichael,
Styne and others. As in batch 6 their `location` is `Wikifonia` and each
Doc part says the tune has no index entry. The converter of the earlier
batches was never committed, so it was written again, with the strict rules
of batches 5 and 7: it refuses a second voice or part, chord notes, grace
notes, transposing parts, non-treble clefs, unsupported chord kinds, tuplets
other than 3:2, irregular measures other than a pickup or short final bar,
and any ending layout other than a plain 1 then 2. Navigation, stacked
symbols, extended first endings and dropped ties keep the Route, Spacing,
Endings and Ties flags; a tie into a note with its own lyric syllable is
dropped and flagged as in batch 7. One addition is new: a backward repeat
with no forward sign is accepted only at the start of the piece, where the
start is assumed and flagged under Endings (Ole Buttermilk Sky). Forty were
converted; six were then dropped as titles already in the book under a
variant (A Flower Is a Lovesome Thing, Line for Lions, Polka Dots and
Moonbeams, There's a Boat Dat's Leavin' Soon for New York, The Hands of
Time as Brian's Song, and Out of Nowhere as You Came Along), alongside the
variants excluded before conversion (Ipanema, Over the Rainbow, Slow Boat
to China, Take Five and others). The Bergman lyricist credits were written
out in full. Every batch 8 tune was compiled individually with LilyPond,
lyrics included, and produced no tune-specific warnings.

Batch 9 takes 200 more from the whole Wikifonia archive with the converter
and rules of batch 8: songs by Berlin, Van Heusen, McHugh, Warren, Woods,
Coward, Romberg, Herbert, Loesser, Lombardo, Legrand, Rodgers and others,
and jazz and Latin tunes by Sonny Clark, Blue Mitchell, Grant Green, Mal
Waldron, Pete Rugulo, Tyree Glenn, Duarte, Portillo de la Luz and others.
Their `location` is `Wikifonia`, except Boum and Count Your Blessings,
which a book index lists. New in this batch: every candidate's melody was
compared with every melody in the book by its interval sequence, in any
key, which found 15 tunes already here under another title (e.g. The
Loveliest Night of the Year as Over the Waves, Moon Over Naples as Spanish
Eyes, Quiereme Mucho as Yours, Aquellos Ojos Verdes as Green Eyes); they
were left out. So were tunes whose archive file has no chord symbols. My
Reverie is kept beside the Debussy Reverie it is based on. Garbled or
abbreviated titles and credits were tidied by hand and each such Doc part
says so; a poet is named only where the archive names a lyricist. Lyrics are
kept only for songs published by 1930, with typos and missing hyphens fixed
by hand, and omitted for the rest; Wait Till the Sun Shines, Nellie has
none because its archived lyric line is garbled. Every batch 9 tune was
compiled individually with LilyPond, lyrics included, and produced no
tune-specific warnings.

Batch 10 starts the genre books: country, pop, folk, gospel and Christmas,
each a directory under `src/`, and more songs for the rock book. The 504
tunes come from the whole Wikifonia archive with the converter and rules of
batch 8, and their `location` is `Wikifonia`; their titles were not looked
up in the book indexes. The melody comparison of batch 9 was run again,
between the candidates too. Lyrics are kept for 30 songs published by 1930
whose archived line is clean, and omitted for the rest, including about 70
public-domain hymns, carols and folk songs whose lyric lines need their
hyphens and typos repaired first. Feliz Navidad was dropped for bar-check
warnings. Every batch 10 tune was compiled individually with LilyPond and
produced no tune-specific warnings. On the same day 156 songs of the
openbook that are not jazz moved to these books and to `src/israeli`; their
rows below link to the new place.

Batch 11 adds 200 tunes with the converter and rules of batch 10: 72 pop,
45 country, 28 folk, 20 gospel, 15 rock, 11 Christmas and 9 for the
openbook (show and film songs). Titles, composers and lyricists were written
by hand from general knowledge, not from a printed edition, because the
archive's credits are often garbled or repeat a name. Lyrics are kept for
seven songs published by 1930, and omitted for the rest. Of 244 candidates
that passed every check, the 200 with the fewest doubtful spots were kept.

Batch 12 adds 300 tunes with the converter of batch 10, and is the first
batch chosen for being in the public domain: traditional tunes, classical
pieces, hymns and carols, and songs published by 1930 (public domain in the
US since 2026-01-01). The choice was made by hand from general knowledge of
each tune's age, not from a printed edition, and each Doc part says so; the
archive's label was trusted for the songs it calls Hungarian folk songs.
117 tunes go to the openbook (music hall, operetta and Tin Pan Alley songs),
101 to the folk book, 51 to the classical book, 17 to the gospel book and
14 to the Christmas book. Lyrics are omitted for all of them, although
most are free to print, because the archived lyric lines need their hyphens
and typos repaired first. The quality bar is lower than in batch 11: tunes
of 8 bars or 20 notes are accepted, and so are 29 tunes whose archive file
has no chord symbols (`doChords = false`, flag **No chords**). The melody
comparison of batch 9 was run again; it dropped Deutschlandlied (the tune of
Praise The Lord, Ye Heavens Adore Him), On Top Of Old Smoky (already in the
folk book) and Good Morning To All (the tune of Happy Birthday To You). A
Little Bit Of Heaven was dropped for bar-check warnings. Every batch 12 tune
was compiled individually with LilyPond and produced no warnings. The
archived rights notice is retained as in the other batches, so many of these
public-domain tunes still carry the archive's "All Rights Reserved".

Batch 13 adds 100 tunes from the Wikifonia archive, processed serially in
ten batches of ten with the same strict conversion rules (single part and
voice, treble clef, no chord notes or grace notes, standard chord symbols
and plain repeats/endings; all 100 carry chord symbols and zero conversion
flags): 30 for the openbook (jazz, Latin, Broadway and classic film songs),
30 pop (including screen themes), 20 rock, 7 country, 4 gospel, 4 Christmas,
3 folk and 2 classical. Titles, composers and lyricists were written by hand
from general knowledge, not from a printed edition, and lyrics are omitted.
Every candidate was checked against the corpus by title, alternate title and
melody interval sequence; each batch of ten passed the MusicXML-to-LilyPond
note audit, `scripts.check_all`, and individual LilyPond engraving with no
tune-specific warnings.

Batch 14 adds 200 more tunes from the Wikifonia archive, processed serially
in twenty batches of ten with the same converter and checks: 70 pop
(including film and TV themes), 60 for the openbook (Broadway, jazz, Latin
and classic songbook standards), 20 rock, 20 country, 10 folk, 10 gospel,
5 Christmas and 5 classical. All 200 carry chord symbols; titles, composers
and lyricists were written by hand from general knowledge, and lyrics are
omitted. Every candidate was checked against the corpus by title, alternate
title and melody interval sequence; each batch of ten passed the
MusicXML-to-LilyPond note audit (34,911 pitched-note events),
`scripts.check_all`, and individual LilyPond engraving with no
tune-specific warnings.

Batch 15 adds 200 more tunes from the Wikifonia archive, processed serially
in twenty batches of ten with the same converter and checks: 60 pop
(including soul, Motown, modern pop and screen themes), 50 for the openbook
(jazz, swing, Latin, Broadway and Tin Pan Alley standards), 30 rock,
20 country, 20 folk, 10 gospel, 6 classical and 4 Christmas. All 200 carry
chord symbols; titles, composers and lyricists were written by hand from
general knowledge, and lyrics are omitted. Every candidate was checked
against the corpus by title, alternate title and melody interval sequence;
each batch of ten passed the MusicXML-to-LilyPond note audit (34,868
pitched-note events), `scripts.check_all`, and individual LilyPond engraving
with no tune-specific warnings.

Batch 16 adds 200 more tunes from the Wikifonia archive, processed serially
in twenty batches of ten with the same converter and checks: 100 pop
(modern pop, European pop, oldies, doo-wop and film themes), 30 for the
openbook (vintage American and Continental standards), 20 rock, 20 folk,
15 gospel, 10 country, 3 Christmas and 2 classical. All 200 carry chord
symbols; titles, composers and lyricists were written by hand from general
knowledge, and lyrics are omitted. Every candidate was checked against the
corpus by title, alternate title and melody interval sequence; each batch of
ten passed the MusicXML-to-LilyPond note audit (34,002 pitched-note
events), `scripts.check_all`, and individual LilyPond engraving with no
tune-specific warnings.

Batch 17 adds 400 more tunes from the Wikifonia archive, processed serially
in forty batches of ten with the same strict converter extended for
standard MusicXML chord-kind aliases (`dominant-seventh`, `sus47`,
`minor-major`, `augmented-ninth`, `maj69`, `min6`, `minMaj7`, `pedal`) and
redundant continuation ending markers: 111 for the openbook (jazz, swing,
film and classic songbook standards), 110 pop (modern, classic, oldies and
European pop), 70 folk (world, Celtic, chanson, Hawaiian, Maori and
European folk), 57 gospel, 23 country, 20 rock, 7 classical and 2
Christmas. All 400 carry chord symbols; titles, composers and lyricists
were written by hand from general knowledge, and lyrics are omitted. Every
candidate was checked against the corpus by title, alternate title and
melody interval sequence; each batch of ten passed the
MusicXML-to-LilyPond note audit (61,897 pitched-note events),
`scripts.check_all`, and individual LilyPond engraving with no
tune-specific warnings.

Batch 18 adds 400 more tunes from the Wikifonia archive, processed serially
in forty batches of ten after extending the strict converter with exact
Batch 7/12 capabilities: archived grace notes kept as `\grace` (pitches
matched in written order by M), MusicXML `<forward>` converted to spacer
rests, single-melody `<backup>` honored for chord placement, multi-pass
repeat endings (`1, 2` then `3`, or 3+ endings) kept with LilyPond
`\volta` syntax, tunes of 8 bars or 20 notes accepted, and 99 melody-only
files without chord symbols imported with `doChords = false` (flag
**No chords**). The 400 comprise 115 folk, 100 pop, 67 gospel, 50 for the
openbook, 39 rock, 14 country, 9 Christmas and 6 classical (301 with chord
symbols and 99 melody-only). Titles, composers and lyricists were written
by hand from general knowledge, and lyrics are omitted. Every candidate
was checked against the corpus by title, alternate title, loose spelling
variants and melody interval sequence; each batch of ten passed the
MusicXML-to-LilyPond note audit (54,001 pitched-note events),
`scripts.check_all`, and individual LilyPond engraving with no
tune-specific warnings.

Batch 19 adds 400 more tunes from the Wikifonia archive, processed serially
in forty batches of ten after further extending the strict converter
losslessly: simultaneous melody chord notes kept as LilyPond `<...>`
chords, non-treble clefs (`\clef bass`, `alto`, `tenor`) preserved,
irregular written measure lengths preserved via `Timing.measureLength`,
and incomplete repeat/ending barlines (unbracketed final endings, missing
closing repeat signs, or implied section repeat starts) normalized and
flagged under **Endings**. The 400 comprise 111 pop, 89 folk, 72 for the
openbook, 72 rock, 28 gospel, 12 country, 9 classical and 7 Christmas
(359 with chord symbols and 41 melody-only with `doChords = false`).
Titles, composers and lyricists were written by hand from general
knowledge, and lyrics are omitted. Every candidate was checked against the
corpus by title, alternate title, loose spelling variants and melody
interval sequence; each batch of ten passed the MusicXML-to-LilyPond note
audit (76,548 pitched-note events), `scripts.check_all`, and individual
LilyPond engraving with no tune-specific warnings.

Batch 20 adds 400 more tunes from the Wikifonia archive, processed serially
in forty batches of ten after extending the converter for per-voice
`<backup>` polyphony (up to four voices via `\voiceOne`..`\voiceFour`),
exact concert-pitch transposition of transposing parts (key, melody, and
chord symbols), general tuplet ratios, cue notes, irregular pickups,
empty-measure rests, staff-1/part-1 melody extraction on two-staff or
multi-part lead sheets, and written-order flattening of genuinely malformed
repeat/ending markup (flagged under **Endings**). The 400 comprise 133 pop,
91 folk, 70 for the openbook, 58 rock, 17 classical, 15 gospel, 10 country
and 6 Christmas (294 with chord symbols and 106 melody-only with
`doChords = false`). Titles, composers and lyricists were written by hand
from general knowledge, and lyrics are omitted. Every candidate was checked
against the corpus by title, alternate title, loose spelling variants and
melody interval sequence; each batch of ten passed the MusicXML-to-LilyPond
note audit (64,736 pitched-note events), `scripts.check_all`, and individual
LilyPond engraving with no tune-specific warnings.

Batch 21 adds 400 public-domain traditional tunes from the Nottingham Music
Database (`ABC_cleaned/`), processed serially in forty batches of ten using
a strict ABC-to-LilyPond converter that preserves written melody, full chord
changes (`doChords = true` on all 400 tunes), key and meter changes,
pickups, repeats, numbered endings, tuplets, chord notes, and section part
letters (omitting slurs). Modern 20th-century compositions were excluded by
source credit so all 400 entries are traditional or pre-1928 public-domain
repertoire (397 folk across reels, jigs, hornpipes, waltzes, slip jigs,
Playford, Ashover, and Morris collections, plus 3 traditional Christmas
carols). Every candidate was checked against the corpus by title, alternate
title, loose spelling variants, and melody interval sequence; each batch of
ten passed the ABC-to-LilyPond note audit (41,344 pitched-note events),
`scripts.check_all`, and individual LilyPond engraving with no tune-specific
warnings.

Batch 22 adds 400 more public-domain traditional folk tunes in `src/folk/`,
processed serially in forty batches of ten: 162 remaining chorded tunes from
the Nottingham Music Database (`ABC_cleaned/`) plus 238 top-popular
traditional and pre-1928 public-domain tunes from TheSession.org
(`adactio/TheSession-data`), after extending the ABC converter for all 21
modal keys (notated using their equivalent major/minor key signatures),
broken rhythms (`>`/`<`), grace notes, and omitted Irish roll ornaments
(`~`). In total 190 carry chord symbols (`doChords = true`) and 210 are
melody-only (`doChords = false`). Every candidate was checked against the
corpus by title, alternate title, loose spelling variants, and melody
interval sequence; each batch of ten passed the ABC-to-LilyPond note audit
(44,322 pitched-note events), `scripts.check_all`, and individual LilyPond
engraving with no tune-specific warnings.

Batch 23 adds 400 more top-popular public-domain traditional folk tunes in
`src/folk/` from TheSession.org (`adactio/TheSession-data`, popularity
range 1,509 down to 225 tunebooks across 11 traditional forms: reels, jigs,
hornpipes, polkas, waltzes, slip jigs, marches, slides, strathspeys,
barndances, and mazurkas), processed serially in forty batches of ten.
Settings with chord symbols were preferred when cleanly convertible, giving
108 tunes with chords (`doChords = true`) and 292 melody-only (`doChords =
false`). Every candidate was checked against the corpus by title, alternate
title, loose spelling variants, and melody interval sequence; each batch of
ten passed the ABC-to-LilyPond note audit (47,375 pitched-note events),
`scripts.check_all`, and individual LilyPond engraving with no tune-specific
warnings.

Batch 24 adds 400 more public-domain traditional folk tunes in `src/folk/`
from TheSession.org (`adactio/TheSession-data`, popularity range 223 down
to 114 tunebooks across 12 traditional forms: reels, jigs, polkas,
hornpipes, waltzes, slip jigs, slides, strathspeys, barndances, marches,
three-twos, and mazurkas), processed serially in forty batches of ten.
Settings with chord symbols were preferred when cleanly convertible, giving
59 tunes with chords (`doChords = true`) and 341 melody-only (`doChords =
false`). Every candidate was checked against the corpus by title, alternate
title, loose spelling variants, and melody interval sequence; each batch of
ten passed the ABC-to-LilyPond note audit (44,598 pitched-note events),
`scripts.check_all`, and individual LilyPond engraving with no tune-specific
warnings.

Batch 25 adds 400 more public-domain traditional folk tunes in `src/folk/`
from TheSession.org (`adactio/TheSession-data`, popularity range 120 down
to 69 tunebooks across 12 traditional forms: reels, jigs, waltzes, polkas,
hornpipes, slip jigs, slides, strathspeys, marches, barndances, three-twos,
and mazurkas), processed serially in forty batches of ten. Settings with
chord symbols were preferred when cleanly convertible, giving 65 tunes with
chords (`doChords = true`) and 335 melody-only (`doChords = false`). Every
candidate was checked against the corpus by title, alternate title, loose
spelling variants, and melody interval sequence; each batch of ten passed
the ABC-to-LilyPond note audit (44,152 pitched-note events),
`scripts.check_all`, and individual LilyPond engraving with no tune-specific
warnings.

Batch 26 adds 400 more public-domain traditional folk tunes in `src/folk/`
from TheSession.org (`adactio/TheSession-data`, popularity range 69 down
to 47 tunebooks across 12 traditional forms: reels, jigs, waltzes, polkas, strathspeys, hornpipes, slides, barndances, marches, slip jigs, three-twos, and mazurkas), processed
serially in forty batches of ten. Settings with chord symbols were preferred
when cleanly convertible, giving 56 tunes with chords (`doChords = true`)
and 344 melody-only (`doChords = false`). Every candidate was checked against
the corpus by title, alternate title, loose spelling variants, and melody
interval sequence; each batch of ten passed the ABC-to-LilyPond note audit
(44,471 pitched-note events), `scripts.check_all`, and individual
LilyPond engraving with no tune-specific warnings.

## Tune inventory

Every tune below has completed M, S, and B. Extra codes identify additional
completed work. A dash in the last column means no *additional* specific
flag was recorded; it does not mean the tune is approved or has no outstanding checks.

Additional pending-review labels:

- **Spacing**: successive source chord symbols share an offset, so their
  editorial spacing must be checked at the listed source measures.
  There are 841 tunes with this flag.
- **Notice**: compare the per-tune notice with the referenced scan. Initial
  imports lack a recovered readable notice; additional batches retain the
  MusicXML notice without a scan comparison.
  There are 4717 tunes with this flag.
- **Page**: locate the tune in the exact local PDF edition; only its index
  reference is recorded. All 700 imports of batches 1 to 5 had this flag; The
  Burgundy Street Blues has since been located (699 remain). All 149
  batch 7 tunes and two batch 9 tunes have it too.
- **Route**: source navigation markers warrant a complete performance-order
  review. These are review prompts, not confirmed defects.
- **Endings**: unusual/unlabeled source ending markers need comparison with
  a scan, including confirmation of normalization already made during import
  (batches 8 to 20: normalized repeat/ending boundaries or flattened malformed repeat/ending markup).
- **Ties**: the source MusicXML ties a note to a different pitch, or to
  nothing, or (batches 7 to 12) a tied-to note carries its own lyric syllable;
  the tie was dropped at the listed source measures and the
  intended notation (tie, slur, or neither) must be checked.
- **Index**: the tune has no entry in the local book indexes; find it in
  a printed edition to compare against. All 200 batch 6 tunes, all 34 batch 8
  tunes and 198 batch 9 tunes have this flag. The batch 10 to 20
  tunes have it too, though they were not looked up in the indexes.
- **No chords**: the archive file has no chord symbols; the tune has a
  melody only and needs chords (batches 12, 18, 19, 20, and 22 to 26).

<!-- tune-inventory -->

| Tune | Batch | Completed checks | Additional pending review |
| --- | --- | --- | --- |
| ['A' You're Adorable](../src/openbook/a/a_youre_adorable.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| ['k Ga Naar Volendam](../src/folk/k_ga_naar_volendam.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| ['Neath Fijian Skies](../src/pop/neath_fijian_skies.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| ['S Iomadh Rud A Chunnaic Mi](../src/folk/s_iomadh_rud_a_chunnaic_mi.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| ['s Nachts Na Tweeën](../src/folk/s_nachts_na_tweeen.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 5, coda at 31, segno at 32, coda at 33 |
| ['S Wonderful](../src/openbook/s/s_wonderful.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 20, 28 |
| ['Tis Irish I Am](../src/folk/tis_irish_i_am.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 5, 7, 11, 12, 13, 14, 17, 18; Notice; Index |
| ['Tis Midnight, And On Olive's Brow](../src/gospel/tis_midnight_and_on_olives_brow.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [(213) Cha Cha](../src/openbook/2/213_cha_cha.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [(Everything I Do) I Do It for You](../src/rockbook/bryan_adams/everything_i_do_i_do_it_for_you.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [(I Don't Know Why) But I Do](../src/pop/i_dont_know_why_but_i_do.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [(Je suis) Seul ce soir](../src/openbook/j/je_suis_seul_ce_soir.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [(Remember Me) I'm The One Who Loves You](../src/country/remember_me_im_the_one_who_loves_you.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [(Sittin' On) The Dock of the Bay](../src/openbook/s/sittin_on_the_dock_of_the_bay.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: to coda at 14, D.C. at 26, coda at 27 |
| [(The Gang That Sang) Heart Of My Heart](../src/openbook/t/the_gang_that_sang_heart_of_my_heart.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [(There'll Be) Peace in the Valley (For Me)](../src/gospel/therell_be_peace_in_the_valley_for_me.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [(There's) Always Something There To Remind Me](../src/openbook/t/theres_always_something_there_to_remind_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [(You've Got) Personality](../src/pop/youve_got_personality.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [10,000 Reasons (Bless The Lord)](../src/gospel/10_000_reasons_bless_the_lord.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 9, "D.C. al Fine" at 20 |
| [21 Guns](../src/rockbook/green_day/21_guns.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [21st Century Schizoid Man](../src/rockbook/king_crimson/21st_century_schizoid_man.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [3 Wrong Notes](../src/openbook/3/3_wrong_notes.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 9, 25; Endings: forward repeat assumed at 1 |
| [50 Ways To Leave Your Lover](../src/rockbook/paul_simon/50_ways_to_leave_your_lover.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 2, 10; Notice; Index; Route: "D.C al Coda (with repeats)" at 39, "Coda" at 40 |
| [500 Miles](../src/folk/500_miles.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "Fine" at 8, "D.C. al Fine" at 16 |
| [502 Blues](../src/openbook/5/502_blues.ly.tera) | Initial 328 | M, S, B | Notice |
| [8, 9 And 10](../src/openbook/8/8_9_and_10.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [9 Crimes](../src/rockbook/damien_rice/9_crimes.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [A and A's Waltz](../src/folk/a_and_as_waltz.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [A and D](../src/folk/a_and_d.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 11 |
| [A Baby Just Like You](../src/christmas/a_baby_just_like_you.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: "ToCoda" at 16, "D.C.alCoda" at 24 |
| [A Bachelor Gay](../src/openbook/a/a_bachelor_gay.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [A Barátok, A Barátok](../src/folk/a_baratok_a_baratok.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1 |
| [A Beautiful Lady In Blue](../src/openbook/a/a_beautiful_lady_in_blue.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [A Bhriogais Uallach](../src/folk/a_bhriogais_uallach.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [A Big Hunk O' Love](../src/rockbook/elvis_presley/a_big_hunk_o_love.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [A Bird In A Gilded Cage](../src/openbook/a/a_bird_in_a_gilded_cage.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 2 |
| [A Blossom Fell](../src/openbook/a/a_blossom_fell.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [A Broken Doll](../src/openbook/a/a_broken_doll.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [A Bundanak Nincs Gallerja](../src/folk/a_bundanak_nincs_gallerja.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [A Bushel And A Peck](../src/openbook/a/a_bushel_and_a_peck.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 11; Notice; Index; Endings: forward repeat assumed at 1 |
| [A Béke Napja](../src/gospel/a_beke_napja.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [A Carol For Christmas Eve](../src/christmas/a_carol_for_christmas_eve.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [A Certain Smile](../src/openbook/a/a_certain_smile.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 16, 24; Notice; Page; Endings: 32 |
| [A Child This Day Is Born](../src/christmas/a_child_this_day_is_born.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [A Christmas Love Song](../src/christmas/a_christmas_love_song.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [A Chur Nan Gobhar Às A' Chreig](../src/folk/a_chur_nan_gobhar_as_a_chreig.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [A Cigányok Sátora](../src/folk/a_ciganyok_satora.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 3, "Fine" at 4, "D.S. al Fine" at 12 |
| [A Costa De Galicia](../src/folk/a_costa_de_galicia.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [A Csitari Hegyek Alatt](../src/folk/a_csitari_hegyek_alatt.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Ties: 6 |
| [A Daisy A Day](../src/country/a_daisy_a_day.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [A Daisy In December](../src/folk/a_daisy_in_december.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [A Day And An Age](../src/folk/a_day_and_an_age.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [A Day Of Joy And Feasting](../src/christmas/a_day_of_joy_and_feasting.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [A Diófa Árnyékában](../src/folk/a_diofa_arnyekaban.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [A Dream Is A Wish Your Heart Makes](../src/openbook/a/a_dream_is_a_wish_your_heart_makes.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 12, 27; Notice; Index |
| [A Dreamer's Holiday](../src/openbook/a/a_dreamers_holiday.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 24; Notice; Index |
| [A Dédapám](../src/rockbook/skorpio/a_dedapam.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [A Faluban Nincs Több Kislány](../src/folk/a_faluban_nincs_tobb_kislany.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1 |
| [A Fella With An Umbrella](../src/openbook/a/a_fella_with_an_umbrella.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [A Fenyes Nap Immar Lenyugodott](../src/folk/a_fenyes_nap_immar_lenyugodott.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [A Few Little Fishes](../src/pop/a_few_little_fishes.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [A Fig For A Kiss](../src/folk/a_fig_for_a_kiss.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [A Fisherman's Song For Attracting Seals](../src/folk/a_fishermans_song_for_attracting_seals.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [A Fistful of Dollars](../src/pop/a_fistful_of_dollars.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [A Fool Such As I](../src/country/a_fool_such_as_i.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 32 |
| [A földvári utca térdig sáros](../src/folk/a_foldvari_utca_terdig_saros.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [A Füredi Annabálon](../src/folk/a_furedi_annabalon.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [A Gal In Calico](../src/openbook/a/a_gal_in_calico.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 51 |
| [A Game Of Poker](../src/openbook/a/a_game_of_poker.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [A Garden In The Rain](../src/openbook/a/a_garden_in_the_rain.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [A Girl Like You](../src/pop/a_girl_like_you.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [A Gordon For Me](../src/folk/a_gordon_for_me.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 48 |
| [A Guid New Year](../src/christmas/a_guid_new_year.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [A Gyimesi Halasto](../src/folk/a_gyimesi_halasto.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [A Handful Of Stars](../src/openbook/a/a_handful_of_stars.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [A Hard Day's Night](../src/rockbook/beatles/a_hard_days_night.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [A Holly Jolly Christmas](../src/christmas/a_holly_jolly_christmas.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 36; Notice; Index; Endings: 32 |
| [A Horgosi Csarda Ki Van Festve](../src/folk/a_horgosi_csarda_ki_van_festve.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [A House Is Not A Home](../src/openbook/a/a_house_is_not_a_home.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 34; Notice; Page |
| [A Hundred Pounds of Clay](../src/pop/a_hundred_pounds_of_clay.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [A Hundred Years From Today](../src/openbook/a/a_hundred_years_from_today.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 24; Notice; Page; Route: segno at 9, to coda at 15, D.S. at 24, coda at 25 |
| [A Jo Lovas Katonanak](../src/folk/a_jo_lovas_katonanak.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [A Juhasznak Jol Van Dolga](../src/folk/a_juhasznak_jol_van_dolga.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [A kapuba a szekér](../src/folk/a_kapuba_a_szeker.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [A Karádi Faluvégen](../src/folk/a_karadi_faluvegen.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [A Kiss In The Dark](../src/openbook/a/a_kiss_in_the_dark.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [A Kiss To Build A Dream On](../src/openbook/a/a_kiss_to_build_a_dream_on.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 4, 8, 12, 24, 28; Notice; Index |
| [A Little Bit Independent](../src/openbook/a/a_little_bit_independent.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [A Little Bit More](../src/pop/a_little_bit_more.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Endings: 42 |
| [A Little Bit Of Heaven](../src/folk/a_little_bit_of_heaven.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [A Little Bitty Tear](../src/country/a_little_bitty_tear.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [A Little Love, A Little Kiss](../src/openbook/a/a_little_love_a_little_kiss.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [A Little Night Music](../src/openbook/a/a_little_night_music.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [A Little On The Lonely Side](../src/openbook/a/a_little_on_the_lonely_side.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [A Little Street Where Old Friends Meet](../src/openbook/a/a_little_street_where_old_friends_meet.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [A Love Until The End Of Time](../src/pop/a_love_until_the_end_of_time.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: repeat end assumed at 42 |
| [A Lovely Way To Spend An Evening](../src/openbook/a/a_lovely_way_to_spend_an_evening.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [A Madár Fütyüli Már Az Ágon](../src/folk/a_madar_futyuli_mar_az_agon.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [A Man Alone](../src/pop/a_man_alone.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [A Man and a Woman](../src/pop/a_man_and_a_woman.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [A Man Called Peter](../src/openbook/a/a_man_called_peter.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 7 |
| [A Man Without Love](../src/pop/a_man_without_love.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [A Man's A Man](../src/folk/a_mans_a_man.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [A Mansion On The Hill](../src/country/a_mansion_on_the_hill.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [A Marshmallow World](../src/christmas/a_marshmallow_world.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [A Media Luz](../src/openbook/a/a_media_luz.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [A Mess Of Blues](../src/openbook/a/a_mess_of_blues.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [A Mighty Fortress Is Our God](../src/gospel/a_mighty_fortress_is_our_god.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [A Million Dreams Ago](../src/openbook/a/a_million_dreams_ago.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [A Million To One](../src/pop/a_million_to_one.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [A Month Of Sundays](../src/openbook/a/a_month_of_sundays.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [A Mother As Lovely As You](../src/pop/a_mother_as_lovely_as_you.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [A Natural Woman](../src/pop/a_natural_woman.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 8, 40, 91; Notice; Index; Route: segno at 24, "To Coda" at 32, "D.S. al Coda" at 55, coda at 56 |
| [A Nice Cup of Tea](../src/openbook/a/a_nice_cup_of_tea.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [A Night At The Fair](../src/folk/a_night_at_the_fair.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [A Night Like This](../src/pop/a_night_like_this.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [A Night On The Gin](../src/folk/a_night_on_the_gin.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9, forward repeat assumed at 17 |
| [A Night To Remember](../src/pop/a_night_to_remember.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [A passing glance](../src/pop/a_passing_glance.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 30; Endings: malformed repeat/ending markup flattened |
| [A Penny A Kiss, A Penny A Hug](../src/openbook/a/a_penny_a_kiss_a_penny_a_hug.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [A Petal from a Faded Rose](../src/country/a_petal_from_a_faded_rose.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [A Place In The Sun](../src/pop/a_place_in_the_sun.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [A Portrait of Jennie](../src/openbook/a/a_portrait_of_jennie.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [A Portrait Of My Love](../src/pop/a_portrait_of_my_love.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 39 |
| [A Pozsonyi Sétatéren](../src/folk/a_pozsonyi_setateren.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [A Precious Little Thing Called Love](../src/openbook/a/a_precious_little_thing_called_love.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Endings: 32 |
| [A Pretty Girl Is Like a Melody](../src/openbook/a/a_pretty_girl_is_like_a_melody.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [A Pub With No Beer](../src/country/a_pub_with_no_beer.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [A Quiet Girl](../src/openbook/a/a_quiet_girl.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [A quoi ca sert l'amour?](../src/pop/a_quoi_ca_sert_lamour.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 17; Notice; Index; Endings: malformed repeat/ending markup flattened |
| [A Scottish Soldier](../src/folk/a_scottish_soldier.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [A Second Chance](../src/openbook/a/a_second_chance.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [A Shine On Your Shoes](../src/openbook/a/a_shine_on_your_shoes.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [A Ship Without A Sail](../src/openbook/a/a_ship_without_a_sail.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [A Sinner Kissed An Angel](../src/openbook/a/a_sinner_kissed_an_angel.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 15; Notice; Index |
| [A Sleepin' Bee](../src/openbook/a/a_sleepin_bee.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 32; Notice; Page |
| [A Song For You](../src/openbook/a/a_song_for_you.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [A Spoonful of Sugar](../src/pop/a_spoonful_of_sugar.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [A Stor Mo Chroi](../src/folk/a_stor_mo_chroi.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [A Summer Place](../src/openbook/a/a_summer_place.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [A Sweet Old Fashioned Girl](../src/pop/a_sweet_old_fashioned_girl.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [A Swingin' Safari](../src/pop/a_swingin_safari.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 59 |
| [A Szegedi Csikós](../src/folk/a_szegedi_csikos.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 8, "D.C. al Fine" at 16; Endings: forward repeat assumed at 1 |
| [A Szeretet Mindenkié](../src/gospel/a_szeretet_mindenkie.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [A Tailor I Am](../src/folk/a_tailor_i_am.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [A Teardrop On A Rose](../src/country/a_teardrop_on_a_rose.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [A Teenager in Love](../src/pop/a_teenager_in_love.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 7 |
| [A Thousand Stars](../src/pop/a_thousand_stars.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 17, 18, 22, 29, 33, 34, 38; Notice; Index |
| [A Time For Love](../src/openbook/a/a_time_for_love.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 16, 24 |
| [A Time For Us](../src/pop/a_time_for_us.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [A Tree In The Meadow](../src/openbook/a/a_tree_in_the_meadow.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 8 |
| [A Trip To The Cottage](../src/folk/a_trip_to_the_cottage.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [A Very Precious Love](../src/openbook/a/a_very_precious_love.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 11, 32, 33; Notice; Index |
| [A Vessel Of Honor For God](../src/gospel/a_vessel_of_honor_for_god.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 4, 8, 11 |
| [A Villa Negra Románca](../src/folk/a_villa_negra_romanca.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [A Visit To Ireland](../src/folk/a_visit_to_ireland.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [A Walk In The Black Forest](../src/pop/a_walk_in_the_black_forest.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [A Waltz Dream](../src/openbook/a/a_waltz_dream.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [A Weaver of Dreams](../src/openbook/a/a_weaver_of_dreams.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [A White Sport Coat](../src/country/a_white_sport_coat.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [A Whiter Shade Of Pale](../src/rockbook/procol_harum/a_whiter_shade_of_pale.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [A Whole New World](../src/openbook/a/a_whole_new_world.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [A Woman In Love](../src/openbook/a/a_woman_in_love.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [A Woman Is A Sometime Thing](../src/openbook/a/a_woman_is_a_sometime_thing.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [A Wonderful Guy](../src/openbook/a/a_wonderful_guy.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [A World Of Our Own](../src/pop/a_world_of_our_own.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [A World Without Love](../src/rockbook/beatles/a_world_without_love.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 11 |
| [A' Dèanadh Ìm](../src/folk/a_deanadh_im.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [A' Mhisg A Chuir An Nollaig Oirnn](../src/folk/a_mhisg_a_chuir_an_nollaig_oirnn.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [A-Razz-A-Ma-Tazz](../src/openbook/a/a_razz_a_ma_tazz.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 32 |
| [A-Tisket, A-Tasket](../src/openbook/a/a_tisket_a_tasket.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 8, 16, 20 |
| [A.A. Cameron's](../src/folk/a_a_camerons.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Aan De Amsterdamse Grachten](../src/folk/aan_de_amsterdamse_grachten.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Aan de voet van die mooie Wester](../src/folk/aan_de_voet_van_die_mooie_wester.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 36, 8, 24; Route: segno at 5, segno at 53, "Fine" at 53 |
| [Aandowin' At Da Bow](../src/folk/aandowin_at_da_bow.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Aba Daba Honeymoon](../src/openbook/a/aba_daba_honeymoon.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Abba, Father](../src/gospel/abba_father.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Abbotts Bromley Horn Dance](../src/folk/abbotts_bromley_horn_dance.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Aber Dich Gibt's Nur Einmal](../src/folk/aber_dich_gibts_nur_einmal.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Abide With Me](../src/gospel/abide_with_me.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Abie My Boy](../src/openbook/a/abie_my_boy.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Abilene](../src/country/abilene.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Ablakomba Besutott A Holdvilag](../src/folk/ablakomba_besutott_a_holdvilag.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Ablakomba, ablakomba](../src/folk/ablakomba_ablakomba.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 6, "D.C. al Fine" at 14; Endings: forward repeat assumed at 1; No chords |
| [About a Quarter to Nine](../src/openbook/a/about_a_quarter_to_nine.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Abram Circle](../src/folk/abram_circle.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Acaba Logo Com Esse Choro](../src/openbook/a/acaba_logo_com_esse_choro.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 32, 36, 51, 53; Route: segno at 12, coda at 22, "D.S. al Coda" at 43, coda at 45 |
| [Acapulco 1922](../src/pop/acapulco_1922.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 2, "Fine" at 15, "D.S. al Fine" at 23; Endings: forward repeat assumed at 1, 12 |
| [Accentuate The Positive](../src/openbook/a/accentuate_the_positive.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Ach Vaderlief](../src/pop/ach_vaderlief.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 93; Route: segno at 4, coda at 27, segno at 64, coda at 65; Endings: repeat end assumed at 94 |
| [Ach, Du Lieber Augustin](../src/folk/ach_du_lieber_augustin.ly.tera) | Initial 328 | M, S, B | - |
| [Achy Breaky Heart](../src/country/achy_breaky_heart.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: segno at 17, "to Coda" at 23, "D.S. al Coda" at 26, coda at 27 |
| [Acqua Dalla Luna](../src/pop/acqua_dalla_luna.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 56 |
| [Act Naturally](../src/country/act_naturally.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "Coda" at 34; Ties: 34 |
| [Action Is My Middle Name](../src/rockbook/morrissey/action_is_my_middle_name.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Adagio (Secret Garden)](../src/pop/adagio_secret_garden.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "To Coda" at 4, "D.C." at 12; Endings: empty final ending after 5, empty final ending after 10, empty final ending after 17; No chords |
| [Adagio In G Minor](../src/classical/adagio_in_g_minor.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Add A Kezed](../src/gospel/add_a_kezed.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Add Ide A Didit](../src/folk/add_ide_a_didit.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 7, "D.C. al Fine" at 16; Endings: forward repeat assumed at 1 |
| [Addio A Cheyenne](../src/pop/addio_a_cheyenne.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Adi-Adios Amigo](../src/pop/adi_adios_amigo.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Adieu, Mein Kleiner Gardeoffizier](../src/openbook/a/adieu_mein_kleiner_gardeoffizier.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Adios](../src/openbook/a/adios.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 2, 6, 12, 14, 25, 27, 31, 39; Notice; Page |
| [Adios Amigo](../src/folk/adios_amigo.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Adios Juventud](../src/openbook/a/adios_juventud.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Adj Helyet Magad Mellett](../src/rockbook/bikini/adj_helyet_magad_mellett.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Advent](../src/christmas/advent.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Adventures In Paradise](../src/openbook/a/adventures_in_paradise.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [After All These Years](../src/pop/after_all_these_years.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [After My Laughter Came Tears](../src/openbook/a/after_my_laughter_came_tears.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 7 |
| [After the Ball](../src/openbook/a/after_the_ball.ly.tera) | Initial 328 | M, S, B | - |
| [After The Battle Of Aughrim](../src/folk/after_the_battle_of_aughrim.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [After The Lovin'](../src/openbook/a/after_the_lovin.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 17, 21; Notice; Page |
| [Afterdark](../src/pop/afterdark.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 2, 6, 15, 19, 21, 23 |
| [Afton Water](../src/folk/afton_water.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Again](../src/openbook/a/again.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 17, 32, 34, 35; Notice; Page |
| [Agnus Dei](../src/gospel/agnus_dei.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Ah Surely](../src/folk/ah_surely.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Ah! Sweet Mystery of Life](../src/openbook/a/ah_sweet_mystery_of_life.ly.tera) | Initial 328 | M, S, B | - |
| [Ai Se Eu Te Pego](../src/pop/ai_se_eu_te_pego.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Aiken Drum](../src/folk/aiken_drum.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Aimer A Perdre La Raison](../src/pop/aimer_a_perdre_la_raison.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 8; Notice; Index; Route: segno at 5, "To Coda" at 15, "D.S. al Coda" at 25, coda at 26 |
| [Ain't No Mountain High Enough](../src/pop/aint_no_mountain_high_enough.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Ain't No Sunshine (All Of Me)](../src/openbook/a/aint_no_sunshine_all_of_me.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Ain't She Sweet](../src/openbook/a/aint_she_sweet.ly.tera) | Initial 328 | M, S, B | - |
| [Ain't That A Kick In The Head](../src/openbook/a/aint_that_a_kick_in_the_head.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Ain't That A Shame](../src/rockbook/fats_domino/aint_that_a_shame.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 27 |
| [Ain't We Got Fun?](../src/openbook/a/aint_we_got_fun.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 10, 14, 16, 17, 18, 19; Notice; Index; Route: "To Coda" at 9, "D.C. al Coda" at 16, "CODA" at 17; Endings: repeat end assumed at 23 |
| [Ainda Bem](../src/pop/ainda_bem.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "D.C. al Fine" at 25; Endings: forward repeat assumed at 1 |
| [Air](../src/classical/air.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Air For A Whistle](../src/folk/air_for_a_whistle.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Air From Orchestral Suite No. 3](../src/classical/air_from_orchestral_suite_no_3.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Aires De Pontevedra](../src/folk/aires_de_pontevedra.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Aisling Gheal](../src/folk/aisling_gheal.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Aki Dudas Akar Lenni](../src/folk/aki_dudas_akar_lenni.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Akkor Szep Az Erdo](../src/folk/akkor_szep_az_erdo.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [AL DI LA](../src/openbook/a/al_di_la.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 32; Notice; Page |
| [Al Die Willen Te Kap'ren Varen](../src/folk/al_die_willen_te_kapren_varen.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Alabama  Jubilee](../src/openbook/a/alabama_jubilee.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Alabama Waltz](../src/country/alabama_waltz.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Alabamy Bound](../src/openbook/a/alabamy_bound.ly.tera) | Initial 328 | M, S, B | - |
| [Alejandro](../src/pop/alejandro.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Alexander's](../src/folk/alexanders.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Alexander's Ragtime Band](../src/openbook/a/alexanders_ragtime_band.ly.tera) | Initial 328 | M, S, B | - |
| [ALF Theme](../src/pop/alf_theme.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Alfie](../src/openbook/a/alfie.ly.tera) | Initial 328 | M, S, B | Notice; Endings: 40, 41 |
| [Alguien Le Dice Al Tango](../src/openbook/a/alguien_le_dice_al_tango.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Alibaba](../src/pop/alibaba.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Alice Blue Gown](../src/openbook/a/alice_blue_gown.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Alig Várom Este Legyen](../src/folk/alig_varom_este_legyen.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Aline](../src/pop/aline.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Alison](../src/rockbook/elvis_costello/alison.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 5, 8, 17, 21, 26, 28 |
| [Alison Gross](../src/folk/alison_gross.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Alister McAlister](../src/folk/alister_mcalister.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [All Alone](../src/openbook/a/all_alone.ly.tera) | Initial 328 | M, S, B | Spacing: 32 |
| [All Alone AM I](../src/pop/all_alone_am_i.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [All Around Aunt Ruby's Garden](../src/folk/all_around_aunt_rubys_garden.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [All At Once You Love Her](../src/openbook/a/all_at_once_you_love_her.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 40; Notice; Page; Endings: 39 |
| [All By Myself](../src/openbook/a/all_by_myself.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [All Creatures of Our God and King](../src/gospel/all_creatures_of_our_god_and_king.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [All Dressed Up With A Broken Heart](../src/openbook/a/all_dressed_up_with_a_broken_heart.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [All for Your Glory](../src/gospel/all_for_your_glory.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 11, "D.S." at 32, "D.C." at 33; Endings: malformed repeat/ending markup flattened |
| [All God's Children Got Shoes](../src/gospel/all_gods_children_got_shoes.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [All Good Things (Come To An End)](../src/pop/all_good_things_come_to_an_end.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 17, "To Coda" at 31, "Dal Segno alla Coda" at 49, coda at 50; Endings: forward repeat assumed at 1 |
| [All Hail the Power of Jesus' Name](../src/gospel/all_hail_the_power_of_jesus_name.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [All I Ask of You](../src/pop/all_i_ask_of_you.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [All I Do Is Dream Of You](../src/openbook/a/all_i_do_is_dream_of_you.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [All I Ever Need Is You](../src/country/all_i_ever_need_is_you.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [All I Have To Do Is Dream](../src/rockbook/everly_brothers/all_i_have_to_do_is_dream.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [All I Have To Offer You Is Me](../src/country/all_i_have_to_offer_you_is_me.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [All I Want For Christmas Is My Two Front Teeth](../src/christmas/all_i_want_for_christmas_is_my_two_front_teeth.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [All I Want For Christmas Is You](../src/christmas/all_i_want_for_christmas_is_you.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 9, "To Coda" at 23, "D.S. al Coda" at 46, coda at 47; Ties: 3 |
| [All Kinds Of Everything](../src/pop/all_kinds_of_everything.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: segno at 18, "D.S. al Fine" at 41, "Fine" at 42; Endings: forward repeat assumed at 1 |
| [All My Love (Solo Tu)](../src/pop/all_my_love_solo_tu.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [All My Loving](../src/openbook/a/all_my_loving.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: to coda at 25, coda at 27 |
| [All My Trials](../src/folk/all_my_trials.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [All Of My Life](../src/openbook/a/all_of_my_life.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 12, 24, 28; Notice; Index |
| [All Round The Room](../src/folk/all_round_the_room.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [All Shook Up](../src/rockbook/elvis_presley/all_shook_up.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [All That I Ask Of You Is Love](../src/openbook/a/all_that_i_ask_of_you_is_love.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [All That Thrills My Soul Is Jesus](../src/gospel/all_that_thrills_my_soul_is_jesus.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [All The Way](../src/openbook/a/all_the_way.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 8, 12, 16, 24, 28, 31, 32; Notice; Page |
| [All The Way To Galway](../src/folk/all_the_way_to_galway.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [All Things Bright And Beautiful](../src/gospel/all_things_bright_and_beautiful.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "D.C." at 17 |
| [All Through The Night](../src/openbook/a/all_through_the_night.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [All Time High](../src/pop/all_time_high.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [All to Jesus I Surrender](../src/gospel/all_to_jesus_i_surrender.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [All You Need Is Love](../src/rockbook/beatles/all_you_need_is_love.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Alle Jahre wieder](../src/christmas/alle_jahre_wieder.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Alle Meine Entchen](../src/folk/alle_meine_entchen.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Allegheny Moon](../src/openbook/a/allegheny_moon.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Alles kan een mens gelukkig maken](../src/pop/alles_kan_een_mens_gelukkig_maken.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 1, segno at 16 |
| [Alley Cat Song](../src/openbook/a/alley_cat_song.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 7 |
| [Alley Oop](../src/pop/alley_oop.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 36 |
| [Allez Viens](../src/pop/allez_viens.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Allistrum's March](../src/folk/allistrums_march.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Allons Aux Vendanges](../src/pop/allons_aux_vendanges.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Allô Maman Bobo](../src/pop/allo_maman_bobo.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Alma En Pena](../src/openbook/a/alma_en_pena.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Almost 13](../src/openbook/a/almost_13.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Almost Blue](../src/openbook/a/almost_blue.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 5, 23, 31, 35 |
| [Almost In Your Arms](../src/openbook/a/almost_in_your_arms.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Almost Like Being in Love](../src/openbook/a/almost_like_being_in_love.ly.tera) | Initial 328 | M, S, B | Spacing: 37 |
| [Almost Persuaded](../src/gospel/almost_persuaded.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Alnwick Castle](../src/folk/alnwick_castle.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 14, 15, 30, 31; Endings: forward repeat assumed at 2 |
| [Aloha Oe](../src/folk/aloha_oe.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Alone](../src/openbook/a/alone.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Alone Again (Naturally)](../src/pop/alone_again_naturally.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 16, "D.S. al Coda" at 24, coda at 25, "Coda" at 25 |
| [Alone At Last](../src/openbook/a/alone_at_last.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Alone Too Long](../src/openbook/a/alone_too_long.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 16, 32; Notice; Page |
| [Along The Navajo Trail](../src/openbook/a/along_the_navajo_trail.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Along The Road To Gundagai](../src/folk/along_the_road_to_gundagai.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Alouette](../src/folk/alouette.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Alouette, Alouette](../src/pop/alouette_alouette.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Alpenmädchen](../src/folk/alpenmadchen.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 9, coda at 35, coda at 110; Endings: malformed repeat/ending markup flattened |
| [Als De Morgen Is Gekomen](../src/folk/als_de_morgen_is_gekomen.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 6, coda at 23, segno at 26, coda at 27 |
| [Als De Nacht Verdwijnt](../src/pop/als_de_nacht_verdwijnt.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Als Het Gras Twee Kontjes Hoog Is](../src/folk/als_het_gras_twee_kontjes_hoog_is.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 6, coda at 21, segno at 23 |
| [Als Ik Jou Kus](../src/folk/als_ik_jou_kus.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: coda at 37, coda at 67 |
| [Als Ik Met Jou Op De Wolken Zweef](../src/pop/als_ik_met_jou_op_de_wolken_zweef.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Als Sterren Aan De Hemel Staan](../src/pop/als_sterren_aan_de_hemel_staan.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 5 |
| [Als Sterren Flonk'rend Aan De Hemel Staan](../src/folk/als_sterren_flonkrend_aan_de_hemel_staan.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Alumíniumedény](../src/folk/aluminiumedeny.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 6, "D.C. al Fine" at 10; Endings: forward repeat assumed at 1; No chords |
| [Always And Forever](../src/openbook/a/always_and_forever.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: segno at 9, to coda at 16, D.S. at 27, coda at 28 |
| [Always in my Heart](../src/openbook/a/always_in_my_heart.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Always Look On The Bright Side Of Life](../src/pop/always_look_on_the_bright_side_of_life.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Always On My Mind](../src/country/always_on_my_mind.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: coda at 15, coda at 26, "D.C. al Coda" at 31; Endings: forward repeat assumed at 1 |
| [Always True to You in my Fashion](../src/openbook/a/always_true_to_you_in_my_fashion.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Am I Blue?](../src/openbook/a/am_i_blue.ly.tera) | Initial 328 | M, S, B | Spacing: 16 |
| [Am I In Love?](../src/openbook/a/am_i_in_love.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 32; Notice; Index |
| [Am I Losing You](../src/country/am_i_losing_you.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Am I That Easy To Forget](../src/country/am_i_that_easy_to_forget.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 20; Notice; Index |
| [Am Sonntag Will Mein Süßer Mit Mir Segeln Gehn](../src/folk/am_sonntag_will_mein_su_er_mit_mir_segeln_gehn.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Am Weihnachtsbaum Die Lichter Brennen](../src/christmas/am_weihnachtsbaum_die_lichter_brennen.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Amado Mio](../src/openbook/a/amado_mio.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 36; Notice; Index; Route: segno at 2, "To Coda" at 13, "D.S. al Coda" at 33, coda at 34 |
| [Amarcord](../src/pop/amarcord.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [America](../src/openbook/a/america.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [America The Beautiful](../src/folk/america_the_beautiful.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [American Funk](../src/openbook/a/american_funk.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [American Honey](../src/country/american_honey.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 6, 15, 33 |
| [American Patrol](../src/openbook/a/american_patrol.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [American Pie](../src/rockbook/don_mclean/american_pie.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 20, "To Coda" at 25, coda at 26, "D.S. al Coda" at 93, coda at 95 |
| [Amhran Na Bhfiann](../src/folk/amhran_na_bhfiann.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 8; Notice; Index |
| [Amigos Para Siempre](../src/openbook/a/amigos_para_siempre.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [AMOR](../src/openbook/a/amor.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Amsterdam](../src/folk/amsterdam.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "To Coda" at 25, coda at 35 |
| [Amy's](../src/folk/amys.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [An Affair To Remember](../src/openbook/a/an_affair_to_remember.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [An Apple for the Teacher](../src/openbook/a/an_apple_for_the_teacher.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [An Buachaillin Dreoite](../src/folk/an_buachaillin_dreoite.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [An Buachaillín Buí](../src/folk/an_buachaillin_bui.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [An Coileach Ag Fógairt An Lae](../src/folk/an_coileach_ag_fogairt_an_lae.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [An die Musik](../src/classical/an_die_musik.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [An Dro](../src/folk/an_dro.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [An Dro D'Elven](../src/folk/an_dro_delven.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [An Dro Des Petits Bateaux](../src/folk/an_dro_des_petits_bateaux.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 18; No chords |
| [An Dro Pharao](../src/folk/an_dro_pharao.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [An Drochaid Chliùiteach](../src/folk/an_drochaid_chliuiteach.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [An Emigrant's Daughter](../src/folk/an_emigrants_daughter.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [An Fathach Éireanach](../src/folk/an_fathach_eireanach.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [An Gabhrán](../src/folk/an_gabhran.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [An Irish Lullaby](../src/folk/an_irish_lullaby.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [An Mhaighdean Mhara](../src/folk/an_mhaighdean_mhara.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [An Ocean Of Feeling](../src/openbook/a/an_ocean_of_feeling.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [An Páistín Fionn](../src/folk/an_paistin_fionn.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [An Raibh Tú Ag An gCarraig?](../src/folk/an_raibh_tu_ag_an_gcarraig.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [An Seanchaí Muimhneach](../src/folk/an_seanchai_muimhneach.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 9, forward repeat assumed at 17; No chords |
| [An Seanduine Dóite](../src/folk/an_seanduine_doite.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [An Sioda](../src/folk/an_sioda.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [An Súisin Bán](../src/folk/an_suisin_ban.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [An Tri Is A Rian](../src/folk/an_tri_is_a_rian.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [An tSeanbhean Bhocht](../src/folk/an_tseanbhean_bhocht.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 10, forward repeat assumed at 19; No chords |
| [An Ugly Customer](../src/folk/an_ugly_customer.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [An Unexpected Song](../src/openbook/a/an_unexpected_song.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Anastasia](../src/openbook/a/anastasia.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 30, 34; Notice; Index; Endings: empty final ending after 9 |
| [Anatola](../src/pop/anatola.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: repeat end assumed at 52 |
| [Anchors Aweigh](../src/folk/anchors_aweigh.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 45; Notice; Index |
| [And God Is Able](../src/gospel/and_god_is_able.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [And Her Mother Came Too](../src/openbook/a/and_her_mother_came_too.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 3, 7, 9, 11, 13, 15, 17, 19, 23, 29, 37, 39, 45, 51; Notice; Index; Endings: 42 |
| [And I Love Her](../src/openbook/a/and_i_love_her.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [And I Love You So](../src/pop/and_i_love_you_so.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [And Love Goes On](../src/pop/and_love_goes_on.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 9; Route: "To coda" at 8, "Dal segno" at 46, "Fine" at 69; No chords |
| [And So To Sleep Again](../src/openbook/a/and_so_to_sleep_again.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 32, 33, 34; Notice; Index |
| [And The Angels Sing](../src/openbook/a/and_the_angels_sing.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 16, 32, 44, 48, 50; Notice; Page |
| [And The Band Played Waltzing Matilda](../src/folk/and_the_band_played_waltzing_matilda.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: repeat end assumed at 26 |
| [Andante maestoso per pianoforte](../src/classical/andante_maestoso_per_pianoforte.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 13, 7, 12; Endings: forward repeat assumed at 1; No chords |
| [Anderson's](../src/folk/andersons.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Andrew Carr](../src/folk/andrew_carr.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Andy McGann's](../src/folk/andy_mcganns.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [Anema e Core](../src/openbook/a/anema_e_core.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8; Notice; Page |
| [Angel](../src/pop/angel.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: segno at 9, "To Coda" at 72, "D.S. al Coda" at 80, coda at 81 |
| [Angel Baby](../src/pop/angel_baby.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Angel Flying Too Close to the Ground](../src/country/angel_flying_too_close_to_the_ground.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Angel Of Music](../src/openbook/a/angel_of_music.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Angeline The Baker](../src/folk/angeline_the_baker.ly.tera) | Batch 24 (400) | M, S, B, E | Ties: 17; No chords |
| [Angels](../src/pop/angels.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 19, coda at 29, segno at 43, coda at 43; Endings: malformed repeat/ending markup flattened |
| [Angels From The Realms Of Glory](../src/christmas/angels_from_the_realms_of_glory.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Angels We Have Heard on High](../src/christmas/angels_we_have_heard_on_high.ly.tera) | Initial 328 | M, S, B | - |
| [Angie](../src/rockbook/rolling_stones/angie.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 4, 16, 20, 32, 68, 72; Notice; Index; Ties: 33, 38 |
| [Angry](../src/openbook/a/angry.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Anna](../src/pop/anna.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 17, 57, 64, 65; Notice; Index |
| [Anna Var I Anders Kær](../src/folk/anna_var_i_anders_k_r.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Annie Laurie](../src/folk/annie_laurie.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Annie's Favourite](../src/folk/annies_favourite.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Annie's Song](../src/country/annies_song.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Another Brick in the Wall, Part II](../src/rockbook/pink_floyd/another_brick_in_the_wall_part_ii.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Another Jig Will Do](../src/folk/another_jig_will_do.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Another Op'nin', Another Show](../src/openbook/a/another_opnin_another_show.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 71, 72, 73; Notice; Page |
| [Another Somebody Done Somebody Wrong Song](../src/country/another_somebody_done_somebody_wrong_song.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 10, "Fine" at 23, "D.S. al Fine" at 39 |
| [Another Time, Another Place](../src/openbook/a/another_time_another_place.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Another Town, Another Train](../src/pop/another_town_another_train.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: "D.S.alCoda" at 20, "ToCoda" at 20, "Coda" at 22; Endings: forward repeat assumed at 1, 6 |
| [Anouman](../src/openbook/a/anouman.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 20, 21; Notice; Page |
| [Answer Me](../src/openbook/a/answer_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Anthony Frawley's](../src/folk/anthony_frawleys.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Anvil Polka (Amboss-Polka)](../src/classical/anvil_polka_amboss_polka.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 18, coda at 33, segno at 93, coda at 94; Endings: malformed repeat/ending markup flattened |
| [Any Broken Hearts To Mend?](../src/openbook/a/any_broken_hearts_to_mend.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 8, 24; Notice; Index |
| [Any Dream Will Do](../src/openbook/a/any_dream_will_do.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Any Place I Hang My Hat Is Home](../src/openbook/a/any_place_i_hang_my_hat_is_home.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Any Time](../src/openbook/a/any_time.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Anything For John Joe](../src/folk/anything_for_john_joe.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Anything Goes](../src/openbook/a/anything_goes.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 6, 8, 14, 30, 32; Notice; Page |
| [Anywhere I Wander](../src/openbook/a/anywhere_i_wander.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Anywhere The Heart Goes](../src/openbook/a/anywhere_the_heart_goes.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 8; Notice; Index |
| [Ap Shenkin](../src/folk/ap_shenkin.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Apache](../src/rockbook/shadows/apache.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Apologize](../src/pop/apologize.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Approaching Lavender](../src/country/approaching_lavender.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [April In Portugal](../src/openbook/a/april_in_portugal.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [April Love](../src/openbook/a/april_love.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [April Showers](../src/openbook/a/april_showers.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 47; Notice; Page |
| [Aprè La Pli](../src/pop/apre_la_pli.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 37 |
| [Aquarius](../src/openbook/a/aquarius.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Ar Éirinn Ní Neosfainn Cé Hí](../src/folk/ar_eirinn_ni_neosfainn_ce_hi.ly.tera) | Batch 23 (400) | M, S, B, E | Spacing: 15 |
| [Aragon Et Castille](../src/folk/aragon_et_castille.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Archibald McDonald Of Keppoch](../src/folk/archibald_mcdonald_of_keppoch.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Are You Havin' Any Fun](../src/openbook/a/are_you_havin_any_fun.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 2, 8, 10, 16, 26; Notice; Page |
| [Are You Lonesome To-night?](../src/openbook/a/are_you_lonesome_to_night.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Are You Sincere](../src/country/are_you_sincere.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 8, 18, 24, 27, 37 |
| [Are You Willing?](../src/folk/are_you_willing.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Arkansas Traveler](../src/folk/arkansas_traveler.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Arms Of Mary](../src/pop/arms_of_mary.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Armstrongs](../src/folk/armstrongs.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Around The Corner](../src/folk/around_the_corner.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 10, backward repeat assumed at 8 |
| [Around The World](../src/openbook/a/around_the_world.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Around The World For Sport](../src/folk/around_the_world_for_sport.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Arrane Ghelby](../src/folk/arrane_ghelby.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Arrivederci,  Roma (Goodbye To Rome)](../src/openbook/a/arrivederci_roma_goodbye_to_rome.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Art O'Keeffe's](../src/folk/art_okeeffes.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Art Wooten's Quadrille](../src/folk/art_wootens_quadrille.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Arthur McBride](../src/folk/arthur_mcbride.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Artillerie Lourde](../src/openbook/a/artillerie_lourde.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Artistry In Rhythm](../src/openbook/a/artistry_in_rhythm.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Arvalanyhaj Lengedez A Hegyteton](../src/folk/arvalanyhaj_lengedez_a_hegyteton.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [As I Have Done For You](../src/gospel/as_i_have_done_for_you.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "D.S." at 16 |
| [As I Roved Out](../src/folk/as_i_roved_out.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [As I Went Out Upon The Ice](../src/folk/as_i_went_out_upon_the_ice.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [As Long As He Needs Me](../src/openbook/a/as_long_as_he_needs_me.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [As Long As I Have You](../src/openbook/a/as_long_as_i_have_you.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [As Long As There's Music](../src/openbook/a/as_long_as_theres_music.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 3, 6, 7, 11, 15, 18, 19, 27; Notice; Index |
| [As Luck Will Have It](../src/folk/as_luck_will_have_it.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [As Tears Go By](../src/rockbook/rolling_stones/as_tears_go_by.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 23, coda at 29, "To Coda" at 29, "D.S. al Coda" at 38, coda at 39, "Coda" at 39; Endings: forward repeat assumed at 1 |
| [As The Deer](../src/gospel/as_the_deer.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 10, 19, 27, 35, 43, 52 |
| [As The Sun Was Setting](../src/folk/as_the_sun_was_setting.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Ashokan Farewell](../src/folk/ashokan_farewell.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Ask Me Now](../src/openbook/a/ask_me_now.ly.tera) | Initial 328 | M, S, B | Notice |
| [Ask My Father](../src/folk/ask_my_father.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 11; No chords |
| [Asleep](../src/rockbook/smiths/asleep.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 61, 62, 65, 67, 69, 70, 94 |
| [Astley's Ride](../src/folk/astleys_ride.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 15, 16; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [At A Georgia Camp Meeting](../src/openbook/a/at_a_georgia_camp_meeting.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: segno at 22, Fine at 38, D.S. at 55 |
| [At Last](../src/openbook/a/at_last.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 18, 20, 24, 26, 28, 32, 42, 44, 48; Route: segno at 18, Fine at 48, D.S. at 49 |
| [At Least](../src/openbook/a/at_least.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 8 |
| [At Long Last Love](../src/openbook/a/at_long_last_love.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 16; Notice; Page |
| [At Sundown](../src/openbook/a/at_sundown.ly.tera) | Initial 328 | M, S, B | Spacing: 9, 25 |
| [At The Balalaika](../src/openbook/a/at_the_balalaika.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Endings: 44 |
| [At The Cross](../src/gospel/at_the_cross.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [At The End Of A Rainbow](../src/pop/at_the_end_of_a_rainbow.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [At The End Of The Day](../src/pop/at_the_end_of_the_day.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 28, 35, 36; Notice; Index; Route: segno at 2, "To Coda" at 15, "D.S. al Coda" at 33, "D.S. al Coda" at 34, "CODA" at 35 |
| [At The Hop](../src/rockbook/danny_and_the_juniors/at_the_hop.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 37 |
| [Athole Flowers of Edinburgh](../src/folk/athole_flowers_of_edinburgh.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Atholl Highlanders](../src/folk/atholl_highlanders.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Atyám, Tied Vagyok](../src/gospel/atyam_tied_vagyok.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 13, 23, 31 |
| [Auf Wiedersehen My Dear](../src/openbook/a/auf_wiedersehen_my_dear.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Auf Wiedersehen, Sweetheart](../src/pop/auf_wiedersehen_sweetheart.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 35; Notice; Index |
| [Aujourd'hui Peut-Être](../src/openbook/a/aujourdhui_peut_etre.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 12; Notice; Index; Endings: forward repeat assumed at 1 |
| [Auld Lang Syne](../src/folk/auld_lang_syne.ly.tera) | Initial 328 | M, S, B | - |
| [Aunt Hessie's White Horse](../src/folk/aunt_hessies_white_horse.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Aunt Mary's Canadian Jig](../src/folk/aunt_marys_canadian_jig.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Auntie Alice](../src/pop/auntie_alice.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Auprès De Ma Blonde](../src/folk/aupres_de_ma_blonde.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 8 |
| [Australian Waters](../src/folk/australian_waters.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Autograph](../src/country/autograph.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "To Coda" at 22, "D.S. al Coda" at 24, coda at 25; Endings: forward repeat assumed at 1 |
| [Autumn Concerto](../src/openbook/a/autumn_concerto.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Autumn in Rome](../src/openbook/a/autumn_in_rome.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Autumn Nocturne](../src/openbook/a/autumn_nocturne.ly.tera) | Initial 328 | M, S, B | Notice |
| [Autumn Of My Life](../src/country/autumn_of_my_life.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Avalon](../src/openbook/a/avalon.ly.tera) | Initial 328 | M, S, B | - |
| [Ave Maria No Morro](../src/gospel/ave_maria_no_morro.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 2, 3, 4, 5, 11, 14, 20, 23, 25, 26, 27; Notice; Index; Endings: forward repeat assumed at 1 |
| [Ave Verum Corpus](../src/classical/ave_verum_corpus.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Avenue Q Theme](../src/openbook/a/avenue_q_theme.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Ties: 6, 8 |
| [Avocet](../src/openbook/a/avocet.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Avoir Un Bon Copain](../src/openbook/a/avoir_un_bon_copain.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Awake](../src/pop/awake.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 22, 23, 24, 66, 68, 74, 76; Notice; Index |
| [Away In A Manger](../src/christmas/away_in_a_manger.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Awesome In This Place](../src/gospel/awesome_in_this_place.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 31, 38 |
| [Az A Rendes Iparos](../src/folk/az_a_rendes_iparos.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 12 |
| [Az A Szép](../src/folk/az_a_szep.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1 |
| [Az Bajom Van Véled](../src/folk/az_bajom_van_veled.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Az én zubbonyomra](../src/folk/az_en_zubbonyomra.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 5, "D.C. al Fine" at 14; No chords |
| [Az Ördög Útja](../src/folk/az_ordog_utja.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, forward repeat assumed at 5 |
| [Az Ősi Jóslat](../src/pop/az_osi_joslat.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Azabache](../src/openbook/a/azabache.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Azt Gondoltad, Azt Gondoltad](../src/folk/azt_gondoltad_azt_gondoltad.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Azt Hallottam, Picike Babám](../src/folk/azt_hallottam_picike_babam.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Azt mondják, ideje féjhezmenni](../src/folk/azt_mondjak_ideje_fejhezmenni.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Ba-Lue Bolivar Ba-Lues Are](../src/openbook/b/ba_lue_bolivar_ba_lues_are.ly.tera) | Initial 328 | M, S, B | Notice |
| [Babes In The Wood](../src/folk/babes_in_the_wood.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Baby Blue](../src/pop/baby_blue.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Baby Doll](../src/openbook/b/baby_doll.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Baby Elephant Walk](../src/openbook/b/baby_elephant_walk.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Baby Face](../src/openbook/b/baby_face.ly.tera) | Initial 328 | M, S, B | Spacing: 31 |
| [Baby I'm-A Want You](../src/pop/baby_im_a_want_you.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Baby It's Cold Outside](../src/openbook/b/baby_its_cold_outside.ly.tera) | Initial 328 | M, S, B | - |
| [Baby Love](../src/pop/baby_love.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, backward repeat assumed at 25 |
| [Baby, Make My Day](../src/pop/baby_make_my_day.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: empty final ending after 25, 24 |
| [Bachelors III](../src/openbook/b/bachelors_iii.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Back Door Man](../src/openbook/b/back_door_man.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Back Home Again](../src/country/back_home_again.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Back Home In Tennessee](../src/openbook/b/back_home_in_tennessee.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 37 |
| [Back In The Old Routine](../src/openbook/b/back_in_the_old_routine.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Back In The Saddle Again](../src/country/back_in_the_saddle_again.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 14; Ties: 36 |
| [Back In Your Own Backyard](../src/openbook/b/back_in_your_own_backyard.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Back To Black](../src/pop/back_to_black.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Backstairs Jig](../src/folk/backstairs_jig.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Bad Moon Rising](../src/rockbook/creedence_clearwater_revival/bad_moon_rising.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Bagpipers](../src/folk/bagpipers.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Baila Esta Cumbia](../src/pop/baila_esta_cumbia.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 25; Route: "D.S. al Coda" at 60 |
| [Bajo Un Cielo De Estrellas](../src/openbook/b/bajo_un_cielo_de_estrellas.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Baker Street](../src/rockbook/gerry_rafferty/baker_street.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 18, "To Coda" at 49, "D.S. al Coda" at 51, coda at 52; Endings: forward repeat assumed at 1, backward repeat assumed at 8, 40 |
| [Balatoni legények, Ica te, Sári te](../src/folk/balatoni_legenyek_ica_te_sari_te.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Bali Ha'i](../src/openbook/b/bali_hai.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Ballad for Trane](../src/openbook/b/ballad_for_trane.ly.tera) | Initial 328 | M, S, B | Notice |
| [Ballad of the Sad Young Men](../src/openbook/b/ballad_of_the_sad_young_men.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 10, 12, 26, 28, 47, 52; Notice; Page |
| [Ballade Pour Adeline](../src/pop/ballade_pour_adeline.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Ballantynes](../src/folk/ballantynes.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 5, 6; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Ballerina](../src/openbook/b/ballerina.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 27, 38; Notice; Page |
| [Ballinafad](../src/folk/ballinafad.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Ballinasloe Fair](../src/folk/ballinasloe_fair.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Ballyhoura Mountains](../src/folk/ballyhoura_mountains.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Ballykett Courthouse](../src/folk/ballykett_courthouse.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Baltimore Oriole](../src/openbook/b/baltimore_oriole.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Bananenlied](../src/folk/bananenlied.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Band Of Brothers Theme](../src/pop/band_of_brothers_theme.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Bandersnatch](../src/folk/bandersnatch.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Bandiera Rossa](../src/folk/bandiera_rossa.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Bang-A-Boomerang](../src/pop/bang_a_boomerang.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Banish Misfortune](../src/folk/banish_misfortune.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Banjo Breakdown](../src/folk/banjo_breakdown.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Banks of the Ohio](../src/folk/banks_of_the_ohio.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Bantry Bay](../src/folk/bantry_bay.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Bar Room Polka](../src/country/bar_room_polka.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Barbara Allen](../src/folk/barbara_allen.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Barbara Needham's](../src/folk/barbara_needhams.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Barbara Polka](../src/folk/barbara_polka.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Barbary Bell](../src/folk/barbary_bell.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Barcarolle](../src/classical/barcarolle.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Barcelona](../src/folk/barcelona.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 10, coda at 50, segno at 67, coda at 68 |
| [Barefoot Days](../src/openbook/b/barefoot_days.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Barham Down](../src/folk/barham_down.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Barlow Knife](../src/folk/barlow_knife.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Barney Brannigan](../src/folk/barney_brannigan.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Barrack Hill](../src/folk/barrack_hill.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Barrack Street](../src/folk/barrack_street.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Barren Rocks of Aden](../src/folk/barren_rocks_of_aden.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Barry's Favourite](../src/folk/barrys_favourite.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Battle Cry Of Freedom](../src/folk/battle_cry_of_freedom.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Battle hymn of the republic](../src/folk/battle_hymn_of_the_republic.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Baubles, Bangles and Beads](../src/openbook/b/baubles_bangles_and_beads.ly.tera) | Initial 328 | M, S, B | Notice |
| [Bawlmer's Own](../src/openbook/b/bawlmers_own.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Bay Of Fundy](../src/folk/bay_of_fundy.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Be A Clown](../src/openbook/b/be_a_clown.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Be Anything (but be mine)](../src/openbook/b/be_anything_but_be_mine.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Be Careful, It's My Heart](../src/openbook/b/be_careful_its_my_heart.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 4, 8, 13, 20, 32, 34; Notice; Index; Endings: 32 |
| [Be Like The Kettle And Sing](../src/openbook/b/be_like_the_kettle_and_sing.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Be My Little Baby Bumble Bee](../src/openbook/b/be_my_little_baby_bumble_bee.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Be My Love](../src/openbook/b/be_my_love.ly.tera) | Initial 328 | M, S, B | Notice |
| [Be Not Afraid](../src/gospel/be_not_afraid.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Be Still My Soul](../src/gospel/be_still_my_soul.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Be Thou My Vision](../src/gospel/be_thou_my_vision.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Bean An Tí Ar Lár](../src/folk/bean_an_ti_ar_lar.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Bean Pháidín](../src/folk/bean_phaidin.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Bean Setting (North Skelton)](../src/folk/bean_setting_north_skelton.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Beat It](../src/pop/beat_it.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Beaumont Rag](../src/folk/beaumont_rag.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Beautiful Brown Eyes](../src/folk/beautiful_brown_eyes.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 15, 17; Notice; Index; Endings: backward repeat assumed at 15, empty final ending after 16 |
| [Beautiful Dreamer](../src/folk/beautiful_dreamer.ly.tera) | Initial 328 | M, S, B | Route: D.C. at 27, coda at 28 |
| [Beautiful Girls](../src/pop/beautiful_girls.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Beautiful Isle Of Somewhere](../src/gospel/beautiful_isle_of_somewhere.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Beautiful Lady](../src/country/beautiful_lady.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Beautiful Noise](../src/pop/beautiful_noise.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Beautiful Ohio](../src/openbook/b/beautiful_ohio.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Beautiful Sunday](../src/pop/beautiful_sunday.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Beautiful That Way](../src/pop/beautiful_that_way.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 5, 20, 45, 60, 81; Notice; Index |
| [Because](../src/openbook/b/because.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Because He Was A Bonny Lad](../src/folk/because_he_was_a_bonny_lad.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Because Him Is a Baby](../src/pop/because_him_is_a_baby.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Because It's Christmas](../src/christmas/because_its_christmas.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 31; Notice; Index |
| [Because Of You (There's A Song In My Heart)](../src/openbook/b/because_of_you_theres_a_song_in_my_heart.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 24; Notice; Page |
| [Because We're Kids](../src/openbook/b/because_were_kids.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: 45 |
| [Because You're Mine](../src/openbook/b/because_youre_mine.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Bedford Cross](../src/folk/bedford_cross.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Beer Barrel Polka](../src/openbook/b/beer_barrel_polka.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Before I Gaze At You Again](../src/openbook/b/before_i_gaze_at_you_again.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 51 |
| [Before The Next Teardrop Falls](../src/country/before_the_next_teardrop_falls.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 10, "To Coda" at 15, "D.S. al Coda" at 27, coda at 28 |
| [Beg Your Pardon](../src/openbook/b/beg_your_pardon.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Begin The Beguine](../src/openbook/b/begin_the_beguine.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Begin To Love](../src/pop/begin_to_love.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Behave Yourself](../src/openbook/b/behave_yourself.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Behind Closed Doors](../src/openbook/b/behind_closed_doors.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Behind The Bush In The Garden](../src/folk/behind_the_bush_in_the_garden.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Behind The Ditch In Pairc Anna](../src/folk/behind_the_ditch_in_pairc_anna.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Behind The Haystack](../src/folk/behind_the_haystack.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [Bei Dir War Es Immer So Schon](../src/openbook/b/bei_dir_war_es_immer_so_schon.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Bei Mir Bist Du Schon](../src/openbook/b/bei_mir_bist_du_schon.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Beim Kronenwirt](../src/folk/beim_kronenwirt.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Being Good Isn't Good Enough](../src/openbook/b/being_good_isnt_good_enough.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Belfast Almanac](../src/folk/belfast_almanac.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Believe](../src/openbook/b/believe.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 1, to coda at 29, D.S. at 31, coda at 32 |
| [Believe In Me](../src/pop/believe_in_me.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Believe Me, If All Those Endearing Young Charms](../src/folk/believe_me_if_all_those_endearing_young_charms.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Bell Bottom Blues](../src/openbook/b/bell_bottom_blues.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Bell Bottom Trousers](../src/openbook/b/bell_bottom_trousers.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Bella ciao](../src/folk/bella_ciao.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Bella Notte](../src/openbook/b/bella_notte.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Belle Of The Ball](../src/openbook/b/belle_of_the_ball.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Belleville](../src/openbook/b/belleville.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Bemsha Swing](../src/openbook/b/bemsha_swing.ly.tera) | Initial 328 | M, S, B | Notice |
| [Ben](../src/pop/ben.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Bendemeer's Stream](../src/folk/bendemeers_stream.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Beneath The Cross Of Jesus](../src/gospel/beneath_the_cross_of_jesus.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Bennachie Sunrise](../src/folk/bennachie_sunrise.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Bennie And The Jets](../src/rockbook/elton_john/bennie_and_the_jets.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "D.C. al Coda" at 22 |
| [Bereslegeny, Jol Megrakd A Szekeret](../src/folk/bereslegeny_jol_megrakd_a_szekeret.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Bermuda](../src/pop/bermuda.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 55 |
| [Berwick Billy](../src/folk/berwick_billy.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Beside Thy Cradle Here I Stand](../src/classical/beside_thy_cradle_here_i_stand.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Best That You Can Do (Arthur's Theme)](../src/openbook/b/best_that_you_can_do_arthurs_theme.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Betcha By Golly, Wow](../src/pop/betcha_by_golly_wow.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 16, 17, 21, 40, 47, 54; Notice; Index |
| [Bethlehem, Galilee, Gethsemane](../src/gospel/bethlehem_galilee_gethsemane.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Betlehem, Betlehem](../src/christmas/betlehem_betlehem.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Between The Devil And The Deep Blue Sea](../src/openbook/b/between_the_devil_and_the_deep_blue_sea.ly.tera) | Initial 328 | M, S, B | Spacing: 16, 24; Notice |
| [Beyond The Blue Horizon](../src/openbook/b/beyond_the_blue_horizon.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 31, 34; Notice; Page; Endings: 32 |
| [Beyond The Reef](../src/openbook/b/beyond_the_reef.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 8, 16, 32, 48; Notice; Index |
| [Beyond the Sea](../src/openbook/b/beyond_the_sea.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Bibbidi-Bobbidi-Boo](../src/openbook/b/bibbidi_bobbidi_boo.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Biddy From Muckross](../src/folk/biddy_from_muckross.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Biddy From Sligo](../src/folk/biddy_from_sligo.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Biddy Martin's](../src/folk/biddy_martins.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Biddy The Bowl Wife](../src/folk/biddy_the_bowl_wife.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Bidh Eoin](../src/folk/bidh_eoin.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Bidin' My Time](../src/openbook/b/bidin_my_time.ly.tera) | Initial 328 | M, S, B | - |
| [Bienvenue Dans Ma Vie](../src/pop/bienvenue_dans_ma_vie.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 21 |
| [Big Corral](../src/folk/big_corral.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Big Girls Don't Cry](../src/pop/big_girls_dont_cry.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Big Head](../src/openbook/b/big_head.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 25; Notice; Index |
| [Big John's](../src/folk/big_johns.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Big Sciote](../src/folk/big_sciote.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Big Spender](../src/openbook/b/big_spender.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: coda at 18, "Coda" at 18, "D.S.al Coda" at 32, coda at 33, "Coda" at 33 |
| [Bij Ons Staat Op De Keukendeur](../src/folk/bij_ons_staat_op_de_keukendeur.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 3, coda at 33, segno at 59, coda at 60 |
| [Bill](../src/openbook/b/bill.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Bill Cheetham](../src/folk/bill_cheetham.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Bill Harte's](../src/folk/bill_hartes.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Bill Malley's](../src/folk/bill_malleys.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Bill The Weaver's](../src/folk/bill_the_weavers.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Billets Doux](../src/openbook/b/billets_doux.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Billy Brocker's](../src/folk/billy_brockers.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Billy In The Lowground](../src/folk/billy_in_the_lowground.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Billy McCormack's](../src/folk/billy_mccormacks.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Bim Bom](../src/openbook/b/bim_bom.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 21 |
| [Bimbo](../src/country/bimbo.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Bimbombey](../src/openbook/b/bimbombey.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Bimíd Ag Ól](../src/folk/bimid_ag_ol.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Bird Food](../src/openbook/b/bird_food.ly.tera) | Initial 328 | M, S, B | Route: to coda at 32, coda at 35 |
| [Birk's Works](../src/openbook/b/birks_works.ly.tera) | Initial 328 | M, S, B | Notice |
| [Birthday](../src/rockbook/beatles/birthday.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Biscaya](../src/pop/biscaya.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Bist Du Bei Mir](../src/classical/bist_du_bei_mir.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "rit. al fine" at 44; Endings: forward repeat assumed at 1; No chords |
| [Black and Blue](../src/openbook/b/black_and_blue.ly.tera) | Initial 328 | M, S, B | - |
| [Black And Tan Fantasy](../src/openbook/b/black_and_tan_fantasy.ly.tera) | Initial 328 | M, S, B | Notice |
| [Black Boy](../src/folk/black_boy.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Black Coffee](../src/openbook/b/black_coffee.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 9, 12, 20, 24, 40, 44; Notice |
| [Black Denim Trousers And Motorcycle Boots](../src/pop/black_denim_trousers_and_motorcycle_boots.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 51; Notice; Index; Endings: 53 |
| [Black Is The Colour](../src/folk/black_is_the_colour.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Black Joak](../src/folk/black_joak.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Black Magic Woman](../src/rockbook/santana/black_magic_woman.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Black Mountain Reel](../src/folk/black_mountain_reel.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Black Tulip Hornpipe](../src/folk/black_tulip_hornpipe.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 10 |
| [Black Velvet](../src/rockbook/alannah_myles/black_velvet.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Blackberry Quadrille](../src/folk/blackberry_quadrille.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Blackthorne Stick](../src/folk/blackthorne_stick.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Blair Athol](../src/folk/blair_athol.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Blame It On My Youth](../src/openbook/b/blame_it_on_my_youth.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 8, 12, 20, 24, 28, 32 |
| [Blame It On The Bossa Nova](../src/pop/blame_it_on_the_bossa_nova.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 39; Notice; Index |
| [Blanche En Zijn Peird](../src/folk/blanche_en_zijn_peird.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Blanket On The Ground](../src/country/blanket_on_the_ground.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Blauwe Korenbloemen](../src/folk/blauwe_korenbloemen.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: coda at 19, coda at 38 |
| [Blaydon Races](../src/folk/blaydon_races.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Bleeding Love](../src/pop/bleeding_love.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 25, coda at 41, segno at 59, coda at 59 |
| [Bless 'Em All](../src/folk/bless_em_all.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Bless The Beasts And Children](../src/pop/bless_the_beasts_and_children.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: "Coda" at 26 |
| [Bless This House](../src/gospel/bless_this_house.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Bless Your Beautiful Hide](../src/openbook/b/bless_your_beautiful_hide.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Blessed Assurance](../src/gospel/blessed_assurance.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "toCoda" at 25, "D.S.alCoda" at 31, "Coda" at 32; Endings: forward repeat assumed at 1, 7, 9 |
| [Blessed Be The Name Of The Lord](../src/gospel/blessed_be_the_name_of_the_lord.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 20, 52, 85 |
| [Blind Mary](../src/folk/blind_mary.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Blister In The Sun](../src/rockbook/violent_femmes/blister_in_the_sun.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Blodau'r Drain](../src/folk/blodaur_drain.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Blood Count](../src/openbook/b/blood_count.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Blow Me (One Last Kiss)](../src/pop/blow_me_one_last_kiss.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Blow the Wind Southerly](../src/folk/blow_the_wind_southerly.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Blowin' In The Wind](../src/rockbook/bob_dylan/blowin_in_the_wind.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 15; Endings: forward repeat assumed at 1 |
| [Blue](../src/openbook/b/blue.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Blue Bayou](../src/pop/blue_bayou.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 8 |
| [Blue Bonnets Over The Border](../src/folk/blue_bonnets_over_the_border.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Blue Christmas](../src/christmas/blue_christmas.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Blue Drag](../src/openbook/b/blue_drag.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Blue Eyed Stranger](../src/folk/blue_eyed_stranger.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Blue Eyes](../src/rockbook/elton_john/blue_eyes.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 17, "To Coda" at 22, coda at 23, "D.S. al Coda" at 27, coda at 28, "coda" at 28; Endings: 23 |
| [Blue Eyes Crying In The Rain](../src/country/blue_eyes_crying_in_the_rain.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Blue Gardenia](../src/openbook/b/blue_gardenia.ly.tera) | Initial 328 | M, S, B | Notice |
| [Blue Grass Waltz](../src/country/blue_grass_waltz.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Blue Hawaii](../src/openbook/b/blue_hawaii.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Blue Minor](../src/openbook/b/blue_minor.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 2, 4, 20, 22; Notice; Index |
| [Blue Moon](../src/openbook/b/blue_moon.ly.tera) | Initial 328 | M, S, B | - |
| [Blue Moon Of Kentucky](../src/country/blue_moon_of_kentucky.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 35; Notice; Index |
| [Blue Night](../src/pop/blue_night.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Blue on blue](../src/pop/blue_on_blue.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Blue Prelude](../src/openbook/b/blue_prelude.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Blue Side Of Lonesome](../src/country/blue_side_of_lonesome.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 3, 5, 8, 16, 20, 24, 25, 26, 29, 31, 35, 38, 46, 50, 53, 61, 65, 68, 70, 74, 75, 76, 77, 78, 80, 83, 91, 94, 100, 101; Notice; Index |
| [Blue Sky](../src/rockbook/allman_brothers/blue_sky.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Blue Smoke](../src/folk/blue_smoke.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Blue Star (The "Medic" Theme)](../src/openbook/b/blue_star_the_medic_theme.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Blue Suede Shoes](../src/rockbook/carl_perkins/blue_suede_shoes.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Blue Tail Fly](../src/folk/blue_tail_fly.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Blue Tango](../src/openbook/b/blue_tango.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Blue Velvet](../src/openbook/b/blue_velvet.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 36; Notice; Page; Endings: 36 |
| [Blue Waltz](../src/openbook/b/blue_waltz.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 1, coda at 24, "To Coda" at 24, segno at 40, "D.S." at 40, coda at 41, "Coda" at 41; Endings: forward repeat assumed at 1, forward repeat assumed at 25 |
| [Bluebells Of Scotland](../src/folk/bluebells_of_scotland.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Bluebird](../src/openbook/b/bluebird.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Bluebird Of Happiness](../src/openbook/b/bluebird_of_happiness.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Blues](../src/openbook/b/blues.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 1, 2, 3, 4, 5, 6, 7, 8, 11, 17, 19, 20, 21, 23, 24, 27; Notice; Index |
| [Blues By Five](../src/openbook/b/blues_by_five.ly.tera) | Initial 328 | M, S, B | Notice |
| [Blues for Barry](../src/openbook/b/blues_for_barry.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: coda at 12, coda at 13 |
| [Blues for Paynter](../src/openbook/b/blues_for_paynter.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Blues For Vanessa](../src/openbook/b/blues_for_vanessa.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 11, 12; Notice; Index |
| [Blues My Naughty Sweetie Gives to Me](../src/openbook/b/blues_my_naughty_sweetie_gives_to_me.ly.tera) | Initial 328 | M, S, B | - |
| [Blues Sideways](../src/openbook/b/blues_sideways.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 9, 32, 38, 43, 44; Notice; Index |
| [Blues Stay Away From Me](../src/openbook/b/blues_stay_away_from_me.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 23; Notice; Page |
| [Boatie Rows](../src/folk/boatie_rows.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Bob-omb Battlefield](../src/pop/bob_omb_battlefield.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Bobbin Mill Reel](../src/folk/bobbin_mill_reel.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 10 |
| [Bobby's Girl](../src/pop/bobbys_girl.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Boedo](../src/openbook/b/boedo.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Boeren Polka](../src/folk/boeren_polka.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 6, coda at 21, segno at 40, coda at 41 |
| [Bogyiszlói kertek alatt](../src/folk/bogyiszloi_kertek_alatt.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1; No chords |
| [Bohemia After Dark](../src/openbook/b/bohemia_after_dark.ly.tera) | Initial 328 | M, S, B | Spacing: 17; Notice; Route: D.C. at 21, Fine at 22 |
| [Bohemian Rhapsody](../src/rockbook/queen/bohemian_rhapsody.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Boil 'Em Cabbage Down](../src/folk/boil_em_cabbage_down.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Boil The Breakfast Early](../src/folk/boil_the_breakfast_early.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Bold Doherty](../src/folk/bold_doherty.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Bolero](../src/classical/bolero.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 1, coda at 30, coda at 37 |
| [Bonança](../src/openbook/b/bonanca.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, forward repeat assumed at 5 |
| [Bonaparte Crossing The Alps](../src/folk/bonaparte_crossing_the_alps.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Bonaparte Crossing The Rhine](../src/folk/bonaparte_crossing_the_rhine.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Bonaparte's Retreat](../src/country/bonapartes_retreat.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 32 |
| [Bonchidai Menyecskék](../src/folk/bonchidai_menyecskek.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Bone Vamp](../src/openbook/b/bone_vamp.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 29, 2, 4, 22, 24; Endings: 6 |
| [Bongo Dancing](../src/pop/bongo_dancing.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Bonnets So Blue](../src/folk/bonnets_so_blue.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Bonnie Dundee](../src/folk/bonnie_dundee.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Bonnie Kate](../src/folk/bonnie_kate.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Bonnie Mary of Argyle](../src/folk/bonnie_mary_of_argyle.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 7 |
| [Bonny Anne](../src/folk/bonny_anne.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Bonny At Morn](../src/folk/bonny_at_morn.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Bonny Breast Knot (Devon)](../src/folk/bonny_breast_knot_devon.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Bonny Green Garters](../src/folk/bonny_green_garters.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10, forward repeat assumed at 19 |
| [Bonny Laddie](../src/folk/bonny_laddie.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Bons vents](../src/openbook/b/bons_vents.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Boo-Hoo](../src/openbook/b/boo_hoo.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 3, 15, 28, 32, 35; Notice; Index |
| [Boogie Blues](../src/openbook/b/boogie_blues.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Boogie Wonderland](../src/pop/boogie_wonderland.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: coda at 12, "D.C. al coda" at 24, coda at 25 |
| [Boogie woogie bugle boy](../src/openbook/b/boogie_woogie_bugle_boy.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Boogie Woogie Santa Claus](../src/christmas/boogie_woogie_santa_claus.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 10 |
| [Boolavogue](../src/folk/boolavogue.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Boom Boom Bailando](../src/pop/boom_boom_bailando.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 4, coda at 32, segno at 70, coda at 71 |
| [Born Again](../src/gospel/born_again.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Born Free](../src/openbook/b/born_free.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Born To Be My Baby](../src/rockbook/bon_jovi/born_to_be_my_baby.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Born To Be Wild](../src/rockbook/steppenwolf/born_to_be_wild.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Born To Lose](../src/openbook/b/born_to_lose.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 4, 8, 16, 20, 24, 32, 34; Notice; Page |
| [Born Too Late](../src/pop/born_too_late.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 1, 2, 21, 24, 33, 48; Notice; Index |
| [Botany Bay](../src/folk/botany_bay.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Both Sides The Tweed](../src/folk/both_sides_the_tweed.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Both Sides, Now](../src/rockbook/joni_mitchell/both_sides_now.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 24, 26, 27, 28, 29, 30, 31; Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Bottom of the Punch Bowl](../src/folk/bottom_of_the_punch_bowl.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Boulevard of Broken Dreams](../src/openbook/b/boulevard_of_broken_dreams.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 26, 27, 28; Notice; Index; Route: segno at 1, "To Coda" at 7, "D.S. al Coda" at 9, coda at 10; Endings: malformed repeat/ending markup flattened |
| [Boum](../src/openbook/b/boum.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 10, 12, 15, 27, 29, 33; Notice; Page; Route: segno at 1, segno at 33 |
| [Bouncin' with Bud](../src/openbook/b/bouncin_with_bud.ly.tera) | Initial 328 | M, S, B, A, E, I | - |
| [Bouquet de pensees](../src/folk/bouquet_de_pensees.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "D.C." at 48; No chords |
| [Bouquet of Roses](../src/country/bouquet_of_roses.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Bourbon Street Parade](../src/openbook/b/bourbon_street_parade.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Bourree](../src/folk/bourree.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Bourree In E Minor](../src/classical/bourree_in_e_minor.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Bovaglie's Plaid](../src/folk/bovaglies_plaid.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Bowna](../src/folk/bowna.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Boxers](../src/rockbook/morrissey/boxers.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 9, 13 |
| [Boy On A Dolphin](../src/openbook/b/boy_on_a_dolphin.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Brabant](../src/pop/brabant.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Brandend Zand](../src/folk/brandend_zand.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 51, coda at 52 |
| [Branle des pierres](../src/folk/branle_des_pierres.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: 8, 18; No chords |
| [Brass On Ivory](../src/openbook/b/brass_on_ivory.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: repeat end assumed at 39 |
| [Brazil](../src/openbook/b/brazil.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 2, 3, 6, 7, 10, 11, 14, 48, 50, 52, 54, 56, 57, 58, 60; Notice; Page |
| [Breakdown (A Long Way From Home)](../src/country/breakdown_a_long_way_from_home.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: 46; No chords |
| [Breakfast at Tiffany's](../src/openbook/b/breakfast_at_tiffanys.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Breaking Up Is Hard to Do](../src/pop/breaking_up_is_hard_to_do.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 8, 9, 11, 27, 28, 37; Notice; Index |
| [Breathless](../src/pop/breathless.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 33, 35, 54, 66, 68; Notice; Index; Endings: forward repeat assumed at 1, empty final ending after 69, 36 |
| [Breezin' Along With The Breeze](../src/openbook/b/breezin_along_with_the_breeze.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Breton](../src/folk/breton.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 7; No chords |
| [Brian Boru's March](../src/folk/brian_borus_march.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Brian O'Lynn](../src/folk/brian_olynn.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 11; No chords |
| [Bridal Chorus (From Lohengrin)](../src/classical/bridal_chorus_from_lohengrin.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 1, "Fine" at 17, "D.S. al Fine" at 25; Endings: forward repeat assumed at 1, backward repeat assumed at 16 |
| [Bridal Jig](../src/folk/bridal_jig.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Bridal March From Unst](../src/folk/bridal_march_from_unst.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Bridge Over Troubled Water](../src/pop/bridge_over_troubled_water.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 22 |
| [Bridget Cruise](../src/folk/bridget_cruise.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Bright Brown](../src/openbook/b/bright_brown.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Bright Eyes](../src/pop/bright_eyes.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 10, forward repeat assumed at 1 |
| [Brighton Camp](../src/folk/brighton_camp.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Brilliant Corners](../src/openbook/b/brilliant_corners.ly.tera) | Initial 328 | M, S, B | Notice |
| [Bring Back The Child](../src/folk/bring_back_the_child.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Bring Him Home](../src/openbook/b/bring_him_home.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 2, 4, 10, 12, 18, 34, 36, 54, 56, 58, 60, 61; Notice; Index |
| [Bring Me Sunshine](../src/pop/bring_me_sunshine.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 16 |
| [Brise Pied](../src/folk/brise_pied.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [British Grenadiers' March](../src/folk/british_grenadiers_march.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Broadway](../src/openbook/b/broadway.ly.tera) | Initial 328 | M, S, B | Notice |
| [Broadway Melody](../src/openbook/b/broadway_melody.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Broken Hearted Melody](../src/pop/broken_hearted_melody.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 1, 14, 28, 40, 54; Notice; Index |
| [Broken Promises](../src/openbook/b/broken_promises.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 18, 34, 50; Notice; Index |
| [Brooklyn](../src/pop/brooklyn.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 10, "D.S. al Fine" at 45; No chords |
| [Brother, Can You Spare a Dime?](../src/openbook/b/brother_can_you_spare_a_dime.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 4, 12, 20, 24, 28, 32; Notice; Page; Ties: 18 |
| [Brothers in Arms](../src/rockbook/mark_knopfler/brothers_in_arms.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 5, 6, 7, 9, 10, 11, 15, 17, 18, 19, 23, 27, 29, 30, 31, 35, 42, 43, 44, 46, 47; Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Brown Eyed Girl](../src/rockbook/van_morisson/brown_eyed_girl.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 41; Route: segno at 9, "D.S. al Fine" at 51 |
| [Brown Girl In The Ring](../src/pop/brown_girl_in_the_ring.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 8 |
| [Bruach Na Carraige Baine](../src/folk/bruach_na_carraige_baine.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Brush Those Tears From Your Eyes](../src/country/brush_those_tears_from_your_eyes.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Buachaill ón Éirne](../src/folk/buachaill_on_eirne.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Bubbly](../src/pop/bubbly.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Buckley's Fancy](../src/folk/buckleys_fancy.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Bucsut int a tuz](../src/classical/bucsut_int_a_tuz.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Budakeszin Tűz Ütött Ki](../src/folk/budakeszin_tuz_utott_ki.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Budapesten Hagytam Én A Szívem](../src/folk/budapesten_hagytam_en_a_szivem.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Buddy Bolden Blues](../src/openbook/b/buddy_bolden_blues.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Buffalo Gals](../src/folk/buffalo_gals.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Buggy Ride Jig](../src/folk/buggy_ride_jig.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Build My Mansion](../src/gospel/build_my_mansion.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Bummel Petrus](../src/folk/bummel_petrus.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 1, coda at 7, segno at 40, coda at 41 |
| [Bumper Squire Jones](../src/folk/bumper_squire_jones.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [Bundle And Go](../src/folk/bundle_and_go.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Bunker Hill](../src/folk/bunker_hill.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Bunratty Boys](../src/folk/bunratty_boys.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Buon Natale](../src/christmas/buon_natale.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 1, "To Coda" at 28, "D.S. al Coda" at 64, coda at 65 |
| [Buona Sera](../src/openbook/b/buona_sera.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Busker Brag](../src/folk/busker_brag.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Buster Rides Again](../src/openbook/b/buster_rides_again.ly.tera) | Initial 328 | M, S, B | Notice |
| [Busy Doing Nothing](../src/openbook/b/busy_doing_nothing.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Buttered Peas](../src/folk/buttered_peas.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 10 |
| [Butterflies](../src/pop/butterflies.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Butterfly's Entrance](../src/classical/butterflys_entrance.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Buttermilk Mary](../src/folk/buttermilk_mary.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Buttons And Bows](../src/openbook/b/buttons_and_bows.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 56; Notice; Page |
| [By Golly](../src/folk/by_golly.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [By Love Possessed](../src/openbook/b/by_love_possessed.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 36; Notice; Index; Endings: 44 |
| [By Myself](../src/openbook/b/by_myself.ly.tera) | Initial 328 | M, S, B | Notice |
| [By Strauss](../src/openbook/b/by_strauss.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [By The Light Of The Silvery Moon](../src/openbook/b/by_the_light_of_the_silvery_moon.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 8, 27, 31; Notice; Index; Endings: 33 |
| [By The River Of The Roses](../src/openbook/b/by_the_river_of_the_roses.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [By The Time I Get To Phoenix](../src/pop/by_the_time_i_get_to_phoenix.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 6 |
| [Bye Bye](../src/openbook/b/bye_bye.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: 37 |
| [Bye Bye Baby](../src/openbook/b/bye_bye_baby.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 10, 15, 24, 26, 34; Notice |
| [Bye Bye Love](../src/rockbook/everly_brothers/bye_bye_love.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Bye Bye, Baby, Goodbye](../src/pop/bye_bye_baby_goodbye.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Bye Bye, Birdie](../src/openbook/b/bye_bye_birdie.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Byrne's](../src/folk/byrnes.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Báidín Fheilimí](../src/folk/baidin_fheilimi.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Bíró Marcsa Bő Szoknyája](../src/folk/biro_marcsa_bo_szoknyaja.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Bó Mhín Na Toitean](../src/folk/bo_mhin_na_toitean.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [C'est Magnifique](../src/openbook/c/cest_magnifique.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [C-H-R-I-S-T-M-A-S](../src/christmas/c_h_r_i_s_t_m_a_s.ly.tera) | Batch 11 (200) | M, S, B, E | Spacing: 32, 48; Notice; Index |
| [C-Jam Blues](../src/openbook/c/c_jam_blues.ly.tera) | Initial 328 | M, S, B | Notice |
| [Ca' The Ewes](../src/folk/ca_the_ewes.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Cab Driver](../src/pop/cab_driver.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 2, backward repeat assumed at 33 |
| [Cabaret](../src/pop/cabaret.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "toCoda" at 37, "Coda" at 42; Endings: malformed repeat/ending markup flattened |
| [Caber Feigh](../src/folk/caber_feigh.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Cad E Sin Don Te Sin](../src/folk/cad_e_sin_don_te_sin.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Caddum Woods](../src/folk/caddum_woods.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Cadeau's Jig](../src/folk/cadeaus_jig.ly.tera) | Batch 22 (400) | M, S, B, E | Ties: 1, 2, 3, 7, 8, 9, 10, 11, 12, 15, 16, 17, 18, 20, 25, 26, 28, 32 |
| [Cafetin De Buenos Aires](../src/openbook/c/cafetin_de_buenos_aires.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Cahan O'Hara](../src/folk/cahan_ohara.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Caher Rua](../src/folk/caher_rua.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Cal Callaghan's](../src/folk/cal_callaghans.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Calcutta](../src/pop/calcutta.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Caledonia](../src/folk/caledonia.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [California Blues](../src/country/california_blues.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [California Dreamin'](../src/rockbook/mamas_and_the_papas/california_dreamin.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 8, 24; Notice; Index; Route: segno at 2, "To Coda" at 14, "D.S. al Coda" at 33, coda at 34 |
| [California Here I Come](../src/openbook/c/california_here_i_come.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 4, 20, 24, 32; Notice; Page |
| [Call Me](../src/openbook/c/call_me.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Call Me Darling](../src/openbook/c/call_me_darling.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Call Me Irresponsible](../src/openbook/c/call_me_irresponsible.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 12, 35; Notice; Page; Ties: 30 |
| [Call Me Maybe](../src/pop/call_me_maybe.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Call Your Name](../src/rockbook/daughtry/call_your_name.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Calon Lân](../src/folk/calon_lan.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: repeat end assumed at 17 |
| [Calum Breugach](../src/folk/calum_breugach.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Calum Sgaire](../src/folk/calum_sgaire.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Calypso](../src/country/calypso.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Calypso Carol](../src/christmas/calypso_carol.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Cam Ye O'er Frae France](../src/folk/cam_ye_oer_frae_france.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Cambalache](../src/openbook/c/cambalache.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 7, 10, 14, 16; Notice; Index |
| [Cameron's Got His Wife Again](../src/folk/camerons_got_his_wife_again.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Caminito](../src/openbook/c/caminito.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Campbell's Farewell To Red Gap](../src/folk/campbells_farewell_to_red_gap.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Campo Afuera](../src/openbook/c/campo_afuera.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Camptown Races](../src/folk/camptown_races.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Can I Forget You, Or Will My Heart Remind Me?](../src/openbook/c/can_i_forget_you_or_will_my_heart_remind_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Can I Trust You](../src/pop/can_i_trust_you.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Can You Feel The Love Tonight](../src/pop/can_you_feel_the_love_tonight.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Can You Read My Mind](../src/pop/can_you_read_my_mind.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Can't Buy Me Love](../src/rockbook/beatles/cant_buy_me_love.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 2, 3, 4, 5, 6, 7, 8, 19, 24, 32, 33, 34, 35, 36, 37, 38, 39; Notice; Index; Route: segno at 9, "To Coda" at 31, "D.S." at 31, coda at 32 |
| [Can't Get Out Of This Mood](../src/openbook/c/cant_get_out_of_this_mood.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 7, 8, 10, 14, 21, 26, 30, 40, 43, 47, 57, 58; Notice; Index |
| [Can't Get Used To Losing You](../src/pop/cant_get_used_to_losing_you.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 17 |
| [Can't Help Falling in Love](../src/pop/cant_help_falling_in_love.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Can't Pretend](../src/pop/cant_pretend.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Can't Smile Without You](../src/openbook/c/cant_smile_without_you.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Can't Stop The Music](../src/pop/cant_stop_the_music.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Can't Take My Eyes Off Of You](../src/pop/cant_take_my_eyes_off_of_you.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 28, "D.S. al Coda" at 44, coda at 45 |
| [Can't We Be Friends?](../src/openbook/c/cant_we_be_friends.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 16, 23, 24, 32, 33; Notice |
| [Can't We Talk It Over](../src/openbook/c/cant_we_talk_it_over.ly.tera) | Initial 328 | M, S, B | Notice |
| [Can-Can](../src/classical/can_can.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Canadian Sunset](../src/openbook/c/canadian_sunset.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: "D.C." at 50 |
| [Canaro en Paris](../src/openbook/c/canaro_en_paris.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Candle In The Wind](../src/rockbook/elton_john/candle_in_the_wind.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 52; Notice; Index; Route: "Coda" at 33, "Coda" at 49, "D.S." at 50, "Coda" at 50, "Coda" at 52; Endings: forward repeat assumed at 1 |
| [Candy Kisses](../src/country/candy_kisses.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Canon In D](../src/classical/canon_in_d.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Cantina Band](../src/pop/cantina_band.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Cape Breton](../src/folk/cape_breton.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Cape Clear](../src/folk/cape_clear.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Cape Clip So](../src/openbook/c/cape_clip_so.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Captain Bing](../src/folk/captain_bing.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Captain Campbell](../src/folk/captain_campbell.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Captain Keeler](../src/folk/captain_keeler.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Captain Kelly](../src/folk/captain_kelly.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Captain Maguire](../src/folk/captain_maguire.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Captain O'Kane](../src/folk/captain_okane.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Captain White](../src/folk/captain_white.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Cara Mia](../src/pop/cara_mia.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Cara Sucia](../src/openbook/c/cara_sucia.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 17, "D.C. al Fine" at 33 |
| [Careless](../src/openbook/c/careless.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Careless Love](../src/openbook/c/careless_love.ly.tera) | Initial 328 | M, S, B | - |
| [Careless Whisper](../src/pop/careless_whisper.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 9, "To Coda" at 16, "D.S. al Coda" at 28, coda at 29; Endings: forward repeat assumed at 1 |
| [Caresse Sur L'Océan](../src/pop/caresse_sur_locean.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Caribbean](../src/country/caribbean.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: segno at 18, "Fine" at 24, "D.S. al Fine" at 65 |
| [Carinhoso](../src/openbook/c/carinhoso.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Carmen de Bolivar](../src/openbook/c/carmen_de_bolivar.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 2, coda at 41, "D.S. al Coda" at 43, coda at 44; Endings: malformed repeat/ending markup flattened |
| [Carmen's Boogie](../src/openbook/c/carmens_boogie.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Carnaval De Paris](../src/pop/carnaval_de_paris.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Carnie's Canter](../src/folk/carnies_canter.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Carnival Of Venice](../src/classical/carnival_of_venice.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Carol](../src/rockbook/chuck_berry/carol.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 2, "Fine" at 11, "D.S. al Fine" at 34; Endings: forward repeat assumed at 1, backward repeat assumed at 9 |
| [Carolan's Concerto](../src/folk/carolans_concerto.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Carolan's Cup](../src/folk/carolans_cup.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Carolan's Draught](../src/folk/carolans_draught.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Carolan's Farewell To Music](../src/folk/carolans_farewell_to_music.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Carolan's Favourite](../src/folk/carolans_favourite.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Carolan's Quarrel With The Landlady](../src/folk/carolans_quarrel_with_the_landlady.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Carolan's Receipt](../src/folk/carolans_receipt.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Carolan's Welcome](../src/folk/carolans_welcome.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Carolina in the Morning](../src/openbook/c/carolina_in_the_morning.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 14, 16; Notice; Page |
| [Caroling, Caroling](../src/christmas/caroling_caroling.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Carrickfergus](../src/folk/carrickfergus.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Carry Me Back To Old Virginny](../src/folk/carry_me_back_to_old_virginny.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Caruso](../src/pop/caruso.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: coda at 28, "To Coda" at 28, segno at 34, coda at 34, "D.S. al Coda" at 34 |
| [Caseron de Tejas](../src/openbook/c/caseron_de_tejas.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 64 |
| [Casey's Pig](../src/folk/caseys_pig.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 1; No chords |
| [Cast Your Fate To The Wind](../src/openbook/c/cast_your_fate_to_the_wind.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 39 |
| [Castle Kelly](../src/folk/castle_kelly.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Castle On A Cloud](../src/openbook/c/castle_on_a_cloud.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Castles in the Air](../src/folk/castles_in_the_air.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Catch A Falling Star](../src/pop/catch_a_falling_star.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: 24 |
| [Catch My Breath](../src/pop/catch_my_breath.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Caterina](../src/pop/caterina.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Cathleen Hehir's](../src/folk/cathleen_hehirs.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Cathy's Clown](../src/pop/cathys_clown.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 17, 29; Notice; Index; Route: "To Coda" at 24, "D.S. al Coda" at 41, coda at 42 |
| [Cavan Buck](../src/folk/cavan_buck.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 5, 6; Endings: forward repeat assumed at 1 |
| [Cavaquinho](../src/openbook/c/cavaquinho.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 5, coda at 20, segno at 39, "D.S. al Coda" at 57, coda at 58 |
| [Cavatina](../src/pop/cavatina.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Caymann Reel](../src/folk/caymann_reel.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Cecilia (does your mother know you're out)](../src/openbook/c/cecilia_does_your_mother_know_youre_out.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Celestin](../src/openbook/c/celestin.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Cello Suite No. 1 (Prelude)](../src/classical/cello_suite_no_1_prelude.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Cement Mixer](../src/openbook/c/cement_mixer.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Cemeteries Of London](../src/rockbook/coldplay/cemeteries_of_london.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Cemetry Gates](../src/rockbook/smiths/cemetry_gates.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 35 |
| [Centerpiece](../src/openbook/c/centerpiece.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Ceo Sa Cnoc](../src/folk/ceo_sa_cnoc.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Cette annee-la](../src/pop/cette_annee_la.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Chain Of Fools](../src/openbook/c/chain_of_fools.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Chameleon](../src/openbook/c/chameleon.ly.tera) | Initial 328 | M, S, B | Notice |
| [Champion Jig](../src/folk/champion_jig.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Champion Of Love](../src/gospel/champion_of_love.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Chan Chan](../src/openbook/c/chan_chan.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 12; Route: segno at 18, "D.S. al Coda" at 41, coda at 42, "Coda" at 42; Endings: malformed repeat/ending markup flattened |
| [Chances Are](../src/openbook/c/chances_are.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 9, 36; Notice; Page |
| [Change My Heart Oh God](../src/gospel/change_my_heart_oh_god.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 85, 101 |
| [Change Partners](../src/openbook/c/change_partners.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 32, 36; Notice; Page |
| [Changing Partners](../src/pop/changing_partners.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Chanson D'Amour](../src/pop/chanson_damour.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 17; Notice; Page |
| [Chanter's Tune](../src/folk/chanters_tune.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [Chantilly Lace](../src/rockbook/big_bopper/chantilly_lace.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 32 |
| [Charade](../src/openbook/c/charade.ly.tera) | Initial 328 | M, S, B | - |
| [Chariots Of Fire](../src/pop/chariots_of_fire.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: 27 |
| [Charlbytown Two-Step](../src/folk/charlbytown_two_step.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Charles O'Connor](../src/folk/charles_oconnor.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Charlie Brown](../src/rockbook/coasters/charlie_brown.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "3 To Coda" at 11, "D.C. al Coda" at 21, coda at 22, "Fine" at 26 |
| [Charlie Hardie](../src/folk/charlie_hardie.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Charlie Harris's](../src/folk/charlie_harriss.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Charlie McKerron's](../src/folk/charlie_mckerrons.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Charlie Mulvihill's](../src/folk/charlie_mulvihills.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Charlie O'Neill's](../src/folk/charlie_oneills.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Charming Lovely Nancy](../src/folk/charming_lovely_nancy.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Chasing Cars](../src/rockbook/snow_patrol/chasing_cars.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Chasing Pavements](../src/pop/chasing_pavements.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 7, 15, 18, 25, 26 |
| [Chattanooga Choo-Choo](../src/openbook/c/chattanooga_choo_choo.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Chattanoogie Shoe Shine Boy](../src/country/chattanoogie_shoe_shine_boy.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 2 |
| [Che Bandoneon](../src/openbook/c/che_bandoneon.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Che Sara](../src/pop/che_sara.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Cheer Up Old Hag](../src/folk/cheer_up_old_hag.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Chelmsford Races](../src/folk/chelmsford_races.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Cherish The Ladies](../src/folk/cherish_the_ladies.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Cherokee Shuffle](../src/folk/cherokee_shuffle.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Cherry Pie](../src/pop/cherry_pie.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 15, "D.C. al Fine" at 32 |
| [Cherry Pink And Apple Blossom White](../src/openbook/c/cherry_pink_and_apple_blossom_white.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: segno at 2, "To Coda" at 7, "D.S. al Coda" at 24, coda at 25 |
| [Cheryl Moana Marie](../src/pop/cheryl_moana_marie.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 17; Notice; Index |
| [Chestnut Reel](../src/folk/chestnut_reel.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Cheviners Jig](../src/folk/cheviners_jig.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Chi Mai](../src/pop/chi_mai.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 10, "D.S. al Fine" at 27, "Fine" at 36 |
| [Chi-baba chi-baba](../src/openbook/c/chi_baba_chi_baba.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Chicago](../src/openbook/c/chicago.ly.tera) | Initial 328 | M, S, B | - |
| [Chicken On The Fence Post](../src/folk/chicken_on_the_fence_post.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Chief O'Neill's Favourite](../src/folk/chief_oneills_favourite.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Child Of My Heart](../src/folk/child_of_my_heart.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Childgrove](../src/folk/childgrove.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Children](../src/pop/children.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Children Of The Revolution](../src/rockbook/t_rex/children_of_the_revolution.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Chilly Winds](../src/folk/chilly_winds.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Chilou](../src/pop/chilou.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Chim Chim Cher-ee](../src/openbook/c/chim_chim_cher_ee.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [China Boy](../src/openbook/c/china_boy.ly.tera) | Initial 328 | M, S, B | - |
| [China Doll](../src/folk/china_doll.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Chinatown, My Chinatown](../src/openbook/c/chinatown_my_chinatown.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Chinese](../src/pop/chinese.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Chinese Breakdown](../src/folk/chinese_breakdown.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Chique](../src/openbook/c/chique.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Chiquilín De Bachín](../src/openbook/c/chiquilin_de_bachin.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Chiquitita](../src/pop/chiquitita.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 36, coda at 37, "D.S. al Coda" at 38, "Coda" at 39 |
| [Chitarra Romana](../src/pop/chitarra_romana.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "D.C. al Fine" at 42, "Fine" at 43; Endings: forward repeat assumed at 1 |
| [Chloe](../src/openbook/c/chloe.ly.tera) | Initial 328 | M, S, B | Spacing: 10 |
| [Chorales](../src/classical/chorales.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Chorus Jig](../src/folk/chorus_jig.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Choucoune](../src/openbook/c/choucoune.ly.tera) | Initial 328 | M, S, B | - |
| [Chovendo Na Roseira](../src/openbook/c/chovendo_na_roseira.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 5, "To Coda" at 14, "D.S. al Coda" at 56, coda at 57 |
| [Christ Arose](../src/gospel/christ_arose.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Christ The Lord Is Risen Today](../src/gospel/christ_the_lord_is_risen_today.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Christians, Awake, Salute The Happy Morn](../src/christmas/christians_awake_salute_the_happy_morn.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Christmas Alphabet](../src/christmas/christmas_alphabet.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 20, forward repeat assumed at 1 |
| [Christmas Comes But Once A Year](../src/christmas/christmas_comes_but_once_a_year.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 20; Notice; Index |
| [Christmas Day in da Morning](../src/folk/christmas_day_in_da_morning.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Christmas Dreaming (A Little Early This Year)](../src/christmas/christmas_dreaming_a_little_early_this_year.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 34; Notice; Index |
| [Christmas Eve In My Home Town](../src/christmas/christmas_eve_in_my_home_town.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 13, 29; Notice; Index |
| [Christmas In Killarney](../src/christmas/christmas_in_killarney.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 17; Notice; Index |
| [Christmas In Kinsale](../src/folk/christmas_in_kinsale.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Christmas Is For Children](../src/christmas/christmas_is_for_children.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Christmas Island](../src/christmas/christmas_island.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 8, 20; Notice; Index |
| [Christmas Mem'ries](../src/christmas/christmas_memries.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 5, 13, 29, 34, 35; Notice; Index |
| [Christmas Time Is Here](../src/openbook/c/christmas_time_is_here.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Christmas Time's A-Comin'](../src/christmas/christmas_times_a_comin.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Christmas Walk](../src/christmas/christmas_walk.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Chromatic And Chorale](../src/classical/chromatic_and_chorale.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Chuir I Glùn Air A' Bhodach](../src/folk/chuir_i_glun_air_a_bhodach.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Chumha Eoghain Rua Ui Neill](../src/folk/chumha_eoghain_rua_ui_neill.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Ciao Baby](../src/openbook/c/ciao_baby.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 8, 17; Endings: forward repeat assumed at 1, forward repeat assumed at 18 |
| [Ciao, ciao, bambino](../src/openbook/c/ciao_ciao_bambino.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Cielito Lindo](../src/openbook/c/cielito_lindo.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Cigareetes, Whusky, and Wild, Wild Women](../src/country/cigareetes_whusky_and_wild_wild_women.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Cill Chais](../src/folk/cill_chais.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Cillian's Midnight Dip](../src/folk/cillians_midnight_dip.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Cinderella, Stay In My Arms](../src/openbook/c/cinderella_stay_in_my_arms.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Cindy, Oh Cindy](../src/folk/cindy_oh_cindy.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "D.C." at 28; Endings: forward repeat assumed at 1, backward repeat assumed at 8 |
| [Cinema Paradiso](../src/pop/cinema_paradiso.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 5, 14; Notice; Index |
| [Cinnamon Girl](../src/rockbook/neil_young/cinnamon_girl.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Circle In The Sand](../src/pop/circle_in_the_sand.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 2, 6, 7, 10, 18, 20, 24, 27, 29 |
| [Circle Of Life](../src/openbook/c/circle_of_life.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 30, coda at 35 |
| [Ciribiribin](../src/openbook/c/ciribiribin.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Cis Ni Liathain](../src/folk/cis_ni_liathain.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [City Of New Orleans](../src/folk/city_of_new_orleans.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 9; Notice; Index; Endings: repeat end assumed at 48 |
| [City of Savannah](../src/folk/city_of_savannah.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Cití Na gCumann](../src/folk/citi_na_gcumann.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Civilization (Bongo, Bongo, Bongo)](../src/openbook/c/civilization_bongo_bongo_bongo.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Clair](../src/pop/clair.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 12, "D.S. al Coda" at 28, "Coda" at 30 |
| [Clair de lune](../src/classical/clair_de_lune.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Clancy's](../src/folk/clancys.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 9 |
| [Clap yo' hands](../src/openbook/c/clap_yo_hands.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Clare's Dragoons](../src/folk/clares_dragoons.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Clarinet polka](../src/openbook/c/clarinet_polka.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Clarisse](../src/pop/clarisse.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Clarity](../src/pop/clarity.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Clark's Hornpipe](../src/folk/clarks_hornpipe.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Clarke's](../src/folk/clarkes.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Clean Pease Strae](../src/folk/clean_pease_strae.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Cleaning The Hen House](../src/folk/cleaning_the_hen_house.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Clementine](../src/openbook/c/clementine.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Climb Ev'ry Mountain](../src/openbook/c/climb_evry_mountain.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 31 |
| [Clocks](../src/rockbook/coldplay/clocks.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Close Enough For Love](../src/openbook/c/close_enough_for_love.ly.tera) | Initial 328 | M, S, B | Spacing: 11, 12 |
| [Close Every Door](../src/pop/close_every_door.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Close to You](../src/openbook/c/close_to_you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 2, 18, 32; Notice; Page |
| [Cluck Old Hen](../src/folk/cluck_old_hen.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Cnoc Na gClarac](../src/folk/cnoc_na_gclarac.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Cnocán An Teampaill](../src/folk/cnocan_an_teampaill.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Coat Of Many Colors](../src/country/coat_of_many_colors.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: "D.S. al Coda" at 52, coda at 53 |
| [Cock of the North](../src/folk/cock_of_the_north.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Cockles and Mussels](../src/folk/cockles_and_mussels.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Coffey's](../src/folk/coffeys.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Coilsfield House](../src/folk/coilsfield_house.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Cold Duck Time](../src/openbook/c/cold_duck_time.ly.tera) | Initial 328 | M, S, B | Notice |
| [Cold Frosty Morning](../src/folk/cold_frosty_morning.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Cold, Cold Heart](../src/country/cold_cold_heart.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 32 |
| [Cole's Song](../src/pop/coles_song.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Coleg y Br Fyrgol Abertawe](../src/folk/coleg_y_br_fyrgol_abertawe.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 12, 16; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Coleman's](../src/folk/colemans.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Coleman's Cross](../src/folk/colemans_cross.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Coleraine](../src/folk/coleraine.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Colonel Bogey](../src/openbook/c/colonel_bogey.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Colonel Fraser](../src/folk/colonel_fraser.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Colonel McBain](../src/folk/colonel_mcbain.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Colonel Rodgers' Favourite](../src/folk/colonel_rodgers_favourite.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Colonel Rodney's](../src/folk/colonel_rodneys.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Colonel Thornton](../src/folk/colonel_thornton.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Color My World](../src/pop/color_my_world.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: segno at 17, "To Coda" at 32, "D.S. al Coda" at 48, coda at 49 |
| [Colors Of The Wind](../src/openbook/c/colors_of_the_wind.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 49; Notice; Index |
| [Colosseum](../src/folk/colosseum.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Colour My World](../src/openbook/c/colour_my_world.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Coloured Aristocracy](../src/folk/coloured_aristocracy.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Comb Your Hair And Curl It](../src/folk/comb_your_hair_and_curl_it.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Come Away With Me](../src/pop/come_away_with_me.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Come Back To Camden](../src/rockbook/morrissey/come_back_to_camden.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 5, 33, 38, 45, 46, 51, 53, 54, 60, 69, 71, 73 |
| [Come Back To Erin](../src/folk/come_back_to_erin.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Come Back To Sorrento](../src/folk/come_back_to_sorrento.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Come Closer To Me](../src/openbook/c/come_closer_to_me.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Come Dance and Sing](../src/folk/come_dance_and_sing.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Come Dance With Me](../src/openbook/c/come_dance_with_me.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 12; Notice; Index |
| [Come Fly With Me](../src/openbook/c/come_fly_with_me.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Come Hither With Your Zither](../src/openbook/c/come_hither_with_your_zither.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: 32 |
| [Come In From The Rain](../src/pop/come_in_from_the_rain.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 26, 43; Notice; Index; Ties: 62 |
| [Come On Home](../src/openbook/c/come_on_home.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Route: "After solos D.S. al Coda ( no repeat )" at 33 |
| [Come On-A My House](../src/pop/come_on_a_my_house.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Come Outside](../src/pop/come_outside.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 35 |
| [Come Prima](../src/openbook/c/come_prima.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Endings: 16 |
| [Come Saturday Morning](../src/openbook/c/come_saturday_morning.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Come Softly To Me](../src/pop/come_softly_to_me.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Come To Me, Bend To Me](../src/openbook/c/come_to_me_bend_to_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Come Up The Back Stairs](../src/folk/come_up_the_back_stairs.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Come Up To The Room, I Want Ye](../src/folk/come_up_to_the_room_i_want_ye.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Come Upstairs With Me](../src/folk/come_upstairs_with_me.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Come West Along The Road](../src/folk/come_west_along_the_road.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Come What May](../src/pop/come_what_may.ly.tera) | Batch 11 (200) | M, S, B, E | Spacing: 47, 56, 65; Notice; Index |
| [Come, Holy Ghost](../src/gospel/come_holy_ghost.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Come, Josephine, In My Flying Machine](../src/openbook/c/come_josephine_in_my_flying_machine.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 63, 65; Notice; Page |
| [Come, Thou Fount Of Every Blessing](../src/gospel/come_thou_fount_of_every_blessing.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Come, We That Love The Lord](../src/gospel/come_we_that_love_the_lord.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Comedy Tonight](../src/openbook/c/comedy_tonight.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 18; Notice; Page |
| [Comin' Through The Rye](../src/folk/comin_through_the_rye.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Comment Ça Va](../src/folk/comment_ca_va.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 10, "To Coda" at 23, "D.S. al Coda" at 42, coda at 43 |
| [Como Fue](../src/openbook/c/como_fue.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 13 |
| [Como La Flor](../src/pop/como_la_flor.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Como Una Sombra](../src/pop/como_una_sombra.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 10, coda at 38, "D.S. al Coda" at 41, coda at 42 |
| [Con Carthy's Favourite](../src/folk/con_carthys_favourite.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Con Cassidy's](../src/folk/con_cassidys.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Con Cassidy's Highland](../src/folk/con_cassidys_highland.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Con McGinley's Highland](../src/folk/con_mcginleys_highland.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Con Te Partiro](../src/pop/con_te_partiro.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Concerto Pour Une Voix](../src/classical/concerto_pour_une_voix.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: coda at 7, "Fine" at 11, "D.C. al Coda" at 23, coda at 25, "D.C. al Fine" at 33; Endings: forward repeat assumed at 1, forward repeat assumed at 12; No chords |
| [Condon's Frolics](../src/folk/condons_frolics.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Coney Island Baby](../src/pop/coney_island_baby.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Congratulations](../src/pop/congratulations.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "D.S.alCoda" at 36, "Coda" at 38 |
| [Connie The Soldier](../src/folk/connie_the_soldier.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Consider The Lilies](../src/gospel/consider_the_lilies.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Consider Yourself](../src/openbook/c/consider_yourself.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Constant Billy](../src/folk/constant_billy.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Constantly](../src/openbook/c/constantly.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Contentment Is Wealth](../src/folk/contentment_is_wealth.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Cool Blues](../src/openbook/c/cool_blues.ly.tera) | Initial 328 | M, S, B | Notice |
| [Cool Ray](../src/openbook/c/cool_ray.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 5, coda at 10, "D.S. al Coda" at 26, coda at 31 |
| [Cool Water](../src/country/cool_water.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: empty final ending after 30 |
| [Cooley's](../src/folk/cooleys.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [Copacabana (At The Copa)](../src/openbook/c/copacabana_at_the_copa.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Coquette](../src/openbook/c/coquette.ly.tera) | Initial 328 | M, S, B | - |
| [Core 'Ngrato](../src/folk/core_ngrato.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Coridinio](../src/folk/coridinio.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9, forward repeat assumed at 17; No chords |
| [Cork Hill](../src/folk/cork_hill.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Corn Rigs](../src/folk/corn_rigs.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Cornelius Curtin's Big Balloon](../src/folk/cornelius_curtins_big_balloon.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Corner Pocket](../src/openbook/c/corner_pocket.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Corney Is Coming](../src/folk/corney_is_coming.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Cornish Quickstep](../src/folk/cornish_quickstep.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Cornish Rhapsody](../src/classical/cornish_rhapsody.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Cotton Fields](../src/openbook/c/cotton_fields.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Cotton-eyed Joe](../src/folk/cotton_eyed_joe.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Coucou](../src/openbook/c/coucou.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Could I Have This Dance](../src/country/could_i_have_this_dance.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 31, coda at 37 |
| [Could It Be Magic](../src/pop/could_it_be_magic.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: segno at 17 |
| [Could This Be Magic](../src/pop/could_this_be_magic.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Couleur Cafe](../src/openbook/c/couleur_cafe.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Count Your Blessings](../src/openbook/c/count_your_blessings.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Page |
| [Counting Colors In The Rainbow](../src/pop/counting_colors_in_the_rainbow.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Counting Stars](../src/pop/counting_stars.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Country Bumpkin](../src/country/country_bumpkin.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Cow-Cow Boogie](../src/openbook/c/cow_cow_boogie.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Crabs In The Skillet](../src/folk/crabs_in_the_skillet.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Cracklin' Rosie](../src/pop/cracklin_rosie.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, forward repeat assumed at 11 |
| [Cradle Song](../src/folk/cradle_song.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Crazy](../src/country/crazy.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 7, 8, 15, 16, 20, 23, 24; Notice; Index |
| [Crazy He Calls Me](../src/openbook/c/crazy_he_calls_me.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Crazy Little Thing Called Love](../src/rockbook/queen/crazy_little_thing_called_love.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Creeping Docken](../src/folk/creeping_docken.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Crepuscolo Sul Mare](../src/openbook/c/crepuscolo_sul_mare.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Cristo Redentor](../src/openbook/c/cristo_redentor.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 13 |
| [Crocodile Rock](../src/rockbook/elton_john/crocodile_rock.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 25, 26; Notice; Index; Ties: 17, 21 |
| [Croen y Ddeted Felan](../src/folk/croen_y_ddeted_felan.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Cronin's](../src/folk/cronins.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Crooked Stove Pipe](../src/folk/crooked_stove_pipe.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Cross Over The Bridge](../src/openbook/c/cross_over_the_bridge.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Cross Your Heart](../src/openbook/c/cross_your_heart.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Crossing the Minch](../src/folk/crossing_the_minch.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Crossing The Shannon](../src/folk/crossing_the_shannon.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Crossing To Ireland](../src/folk/crossing_to_ireland.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Crowley's](../src/folk/crowleys.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Cruel Is The Snow That Sweeps Glencoe](../src/folk/cruel_is_the_snow_that_sweeps_glencoe.ly.tera) | Batch 25 (400) | M, S, B, E | Ties: 4, 12, 15 |
| [Cruella De Vil](../src/openbook/c/cruella_de_vil.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 3, 11, 27 |
| [Cruising Down The River](../src/pop/cruising_down_the_river.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 28, "D.S. al Coda" at 48, "Coda" at 49 |
| [Cry](../src/openbook/c/cry.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Cryin' Time](../src/country/cryin_time.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "Fine" at 17, "D.S. al Fine" at 26 |
| [Crying](../src/pop/crying.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Crying In The Chapel](../src/gospel/crying_in_the_chapel.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 28 |
| [Crying My Heart Out Over You](../src/country/crying_my_heart_out_over_you.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Crying Time](../src/country/crying_time.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Csak Benned](../src/gospel/csak_benned.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Csak Állok Szótlanul](../src/gospel/csak_allok_szotlanul.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 2, 7, 8, 11 |
| [Cseh Nóta](../src/folk/cseh_nota.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Cserkészinduló](../src/folk/cserkeszindulo.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Csillagok, csillagok, szépen ragyogjatok](../src/folk/csillagok_csillagok_szepen_ragyogjatok.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 3, "D.C. al Fine" at 9; No chords |
| [Csinom Palko, Csinom Janko](../src/folk/csinom_palko_csinom_janko.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Csákány, Buzogány](../src/folk/csakany_buzogany.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Cuando Calienta el Sol](../src/openbook/c/cuando_calienta_el_sol.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 7, 8; Notice; Page |
| [Cuanto Le Gusta](../src/openbook/c/cuanto_le_gusta.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Cuba Linda](../src/openbook/c/cuba_linda.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 1, 2, 5, 9, 13, 15; No chords |
| [Cuban Love Song](../src/openbook/c/cuban_love_song.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 56 |
| [Cucanandy](../src/folk/cucanandy.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Cuckoo Waltz](../src/folk/cuckoo_waltz.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "ToCoda" at 21, "D.S.alCoda" at 42, "Coda" at 44; Endings: 28, 35 |
| [Cuckoo's Nest](../src/folk/cuckoos_nest.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Cuddle Up A Little Closer, Lovey Mine](../src/openbook/c/cuddle_up_a_little_closer_lovey_mine.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 4, 12; Notice; Index |
| [Cuilin Ui Chaoimh](../src/folk/cuilin_ui_chaoimh.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Cuillin Reel](../src/folk/cuillin_reel.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Cumberland Reel](../src/folk/cumberland_reel.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Cumbia sobre el Mar](../src/openbook/c/cumbia_sobre_el_mar.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Cups](../src/pop/cups.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Cutting Bracken](../src/folk/cutting_bracken.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Czardas](../src/classical/czardas.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: segno at 34, coda at 49, "To Coda" at 49, "D.S. al Coda" at 65, coda at 66, "Coda" at 66; Endings: 78 |
| [Cèst si bon](../src/openbook/c/cest_si_bon.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Célèbre Mazurka Variata](../src/classical/celebre_mazurka_variata.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Còta Mòr Ealasaid](../src/folk/cota_mor_ealasaid.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Da Aald Hill Grinnd](../src/folk/da_aald_hill_grinnd.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Da Caald Nights O' Winter](../src/folk/da_caald_nights_o_winter.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Da Day Dawn](../src/folk/da_day_dawn.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Da Ferry](../src/folk/da_ferry.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 10 |
| [Da Forefit O' Da Ship](../src/folk/da_forefit_o_da_ship.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Da Foula Reel](../src/folk/da_foula_reel.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Da Full Rigged Ship](../src/folk/da_full_rigged_ship.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 9, forward repeat assumed at 17; No chords |
| [Da Scallowa Lasses](../src/folk/da_scallowa_lasses.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Da Spirit O' Whisky](../src/folk/da_spirit_o_whisky.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Daar Is De Lente, Daar Is De Zon](../src/folk/daar_is_de_lente_daar_is_de_zon.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Daddy Wouldn't Buy Me A Bow Wow](../src/openbook/d/daddy_wouldnt_buy_me_a_bow_wow.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "Fine" at 8; Endings: forward repeat assumed at 1 |
| [Daddy's Little Girl](../src/openbook/d/daddys_little_girl.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 32; Notice; Page; Endings: 32 |
| [Daddy, Don't You Walk So Fast](../src/pop/daddy_dont_you_walk_so_fast.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Dag Sinterklaasje](../src/christmas/dag_sinterklaasje.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Dag, Schatteboutje!](../src/folk/dag_schatteboutje.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 1, "Fine" at 32, segno at 48; Endings: malformed repeat/ending markup flattened |
| [Dahil Sa Iyo](../src/folk/dahil_sa_iyo.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Daisy Bell](../src/openbook/d/daisy_bell.ly.tera) | Initial 328 | M, S, B | - |
| [Daltól Hangos](../src/folk/daltol_hangos.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Dan Breen's](../src/folk/dan_breens.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Dan Collins' Father's](../src/folk/dan_collins_fathers.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Dan O'Keeffe's](../src/folk/dan_okeeffes.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Dan Powrie's Farewell](../src/folk/dan_powries_farewell.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Dan Sullivan's Shamrock Swing Band](../src/folk/dan_sullivans_shamrock_swing_band.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Danbury Hill](../src/folk/danbury_hill.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Dance Of The Riverwoman](../src/folk/dance_of_the_riverwoman.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Dance On](../src/pop/dance_on.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 13 |
| [Dance Ti' Thy Daddy](../src/folk/dance_ti_thy_daddy.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Dance With A Dolly](../src/openbook/d/dance_with_a_dolly.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Dance With My Father](../src/pop/dance_with_my_father.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 27; Ties: 23 |
| [Dance, Little Lady](../src/openbook/d/dance_little_lady.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Dancin' On A Saturday Night](../src/pop/dancin_on_a_saturday_night.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: segno at 17, "To Coda" at 32, coda at 33, "D.S. al Coda" at 33, "Coda" at 34 |
| [Dancing](../src/pop/dancing.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: repeat end assumed at 20 |
| [Dancing In The Dark](../src/openbook/d/dancing_in_the_dark.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 31; Notice; Page |
| [Dancing Queen](../src/pop/dancing_queen.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Dancing The Baby](../src/folk/dancing_the_baby.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Dancing With Tears In My Eyes](../src/openbook/d/dancing_with_tears_in_my_eyes.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Dandy Denny Cronin](../src/folk/dandy_denny_cronin.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Daniel](../src/folk/daniel.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 13; Endings: malformed repeat/ending markup flattened |
| [Dank Sei Dir, Herr](../src/gospel/dank_sei_dir_herr.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 51; Notice; Index; Ties: 39, 51; Route: coda at 30, "To Coda" at 30, "D.C. al Coda" at 49, coda at 50, "Coda" at 50 |
| [Danke Schoen](../src/pop/danke_schoen.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 31 |
| [Dankie](../src/gospel/dankie.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Danny](../src/pop/danny.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Danny Ab's](../src/folk/danny_abs.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 5 |
| [Danny Boy](../src/openbook/d/danny_boy.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Dans Fisel](../src/folk/dans_fisel.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Danse De Chez Nous](../src/folk/danse_de_chez_nous.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Danse norvégienne](../src/openbook/d/danse_norvegienne.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 13; Notice; Page |
| [Dansero](../src/openbook/d/dansero.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Darby The Driver](../src/folk/darby_the_driver.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Dardanella](../src/openbook/d/dardanella.ly.tera) | Initial 328 | M, S, B | - |
| [Dark Cafe](../src/pop/dark_cafe.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Dark Eyes](../src/openbook/d/dark_eyes.ly.tera) | Initial 328 | M, S, B | - |
| [Dark Girl Dressed In Blue](../src/folk/dark_girl_dressed_in_blue.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Dark Moon](../src/country/dark_moon.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "Fine" at 12, "D.C. al Fine" at 20 |
| [Darktown Strutters' Ball](../src/openbook/d/darktown_strutters_ball.ly.tera) | Initial 328 | M, S, B | - |
| [Darling](../src/openbook/d/darling.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Darling Lili](../src/openbook/d/darling_lili.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 16; Notice; Index; Endings: 38 |
| [Darling, Je vous aime beaucoup](../src/openbook/d/darling_je_vous_aime_beaucoup.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 9; Notice; Page |
| [Das Publikum War Heute Wieder Wundervoll](../src/pop/das_publikum_war_heute_wieder_wundervoll.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Dashing White Sergeant](../src/folk/dashing_white_sergeant.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Dat Dere](../src/openbook/d/dat_dere.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened; No chords |
| [Dave Collins'](../src/folk/dave_collins.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Davie's Brae](../src/folk/davies_brae.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Davy-Davy Knick-Knack](../src/folk/davy_davy_knick_knack.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Day by Day](../src/openbook/d/day_by_day.ly.tera) | Initial 328 | M, S, B | Notice |
| [Day Dream](../src/openbook/d/day_dream.ly.tera) | Initial 328 | M, S, B | - |
| [Day in, Day out](../src/openbook/d/day_in_day_out.ly.tera) | Initial 328 | M, S, B | Notice |
| [Day-O (The Banana Boat Song)](../src/folk/day_o_the_banana_boat_song.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "Fine" at 9, "D.C. al Fine" at 73; Ties: 33, 57 |
| [Daybreak](../src/openbook/d/daybreak.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Daydream Believer](../src/pop/daydream_believer.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: "D.S." at 40 |
| [Daydreams About Night Things](../src/country/daydreams_about_night_things.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 17, "D.C. al Fine" at 34 |
| [Daystar](../src/gospel/daystar.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 10, 16, 24, 28, 30, 42, 48, 56, 60, 62, 72, 76, 78, 84, 88 |
| [Daytime Friends And Night-Time Lovers](../src/country/daytime_friends_and_night_time_lovers.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 49, 50 |
| [Dağlar Dağlar](../src/rockbook/baris_manco/daglar_daglar.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [De Bedelaar Van Parijs](../src/pop/de_bedelaar_van_parijs.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [De Bostella](../src/folk/de_bostella.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [De Kabouterdans](../src/folk/de_kabouterdans.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [De La Rey](../src/folk/de_la_rey.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [De Nacht Is Nog Zo Lang](../src/folk/de_nacht_is_nog_zo_lang.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 38; Route: segno at 1, segno at 42 |
| [De Oude Man En De Zee](../src/folk/de_oude_man_en_de_zee.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 13, segno at 73 |
| [De Regenboog](../src/folk/de_regenboog.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [De Tiroler Ramba Samba](../src/folk/de_tiroler_ramba_samba.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: coda at 40, "D.C. al Coda" at 42, coda at 43 |
| [De Veleta](../src/folk/de_veleta.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened; No chords |
| [De Vlieger](../src/pop/de_vlieger.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: coda at 32, segno at 33, coda at 34, coda at 34 |
| [De Vogeltjesdans](../src/pop/de_vogeltjesdans.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: segno at 7, "Fine" at 37, segno at 39 |
| [De Zak Van Sinterklaas](../src/christmas/de_zak_van_sinterklaas.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Dear God](../src/country/dear_god.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Dear Heart](../src/openbook/d/dear_heart.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Dear Hearts And Gentle People](../src/openbook/d/dear_hearts_and_gentle_people.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Dear Old Donegal](../src/folk/dear_old_donegal.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 10, segno at 59 |
| [Dear Tobacco](../src/folk/dear_tobacco.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [Deborah's Theme](../src/pop/deborahs_theme.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [December 1963](../src/pop/december_1963.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "Coda" at 9, "Coda" at 19, "D.S." at 19, "Coda" at 20 |
| [Deck the Halls](../src/christmas/deck_the_halls.ly.tera) | Initial 328 | M, S, B | - |
| [Dedicated To You](../src/openbook/d/dedicated_to_you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 6, 14, 16, 20, 32; Notice; Page |
| [Deep In A Dream](../src/openbook/d/deep_in_a_dream.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 9, 31; Notice; Index |
| [Deep In My Heart](../src/openbook/d/deep_in_my_heart.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Deep In The Heart Of Texas](../src/country/deep_in_the_heart_of_texas.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Deep Night](../src/openbook/d/deep_night.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Deep Purple](../src/openbook/d/deep_purple.ly.tera) | Initial 328 | M, S, B | - |
| [Defying Gravity](../src/openbook/d/defying_gravity.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Deixa](../src/openbook/d/deixa.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Delaney's](../src/folk/delaneys.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Delilah](../src/pop/delilah.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Delta Dawn](../src/country/delta_dawn.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Denis Doody's](../src/folk/denis_doodys.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Dennis Murphy's](../src/folk/dennis_murphys.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Denny Mescall's](../src/folk/denny_mescalls.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Der Holle Rache (Queen of the Night Aria)](../src/classical/der_holle_rache_queen_of_the_night_aria.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 25, coda at 33, "D.S. al Coda" at 37, "D.S. al Coda" at 51; No chords |
| [Der Letzte Tag](../src/pop/der_letzte_tag.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Dermot Grogan's](../src/folk/dermot_grogans.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Dernier Quartier](../src/pop/dernier_quartier.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: 8; No chords |
| [Desperado](../src/rockbook/eagles/desperado.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 17 |
| [Dessous Les Lauriers Blancs](../src/folk/dessous_les_lauriers_blancs.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Det Er Forår, Alting Klippes Ned](../src/folk/det_er_forar_alting_klippes_ned.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Detour Ahead](../src/openbook/d/detour_ahead.ly.tera) | Initial 328 | M, S, B, A, E | Notice |
| [Detroit City (I Wanna Go Home)](../src/country/detroit_city_i_wanna_go_home.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "To Coda" at 14, "D.S. al Coda" at 25, coda at 26 |
| [Deutschlandlied (Kaiserhymne)](../src/classical/deutschlandlied_kaiserhymne.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Dever The Dancer](../src/folk/dever_the_dancer.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Devil Woman](../src/country/devil_woman.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Devils Of Dublin](../src/folk/devils_of_dublin.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Devlin's](../src/folk/devlins.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Diamonds](../src/pop/diamonds.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Diamonds Are A Girls Best Friend](../src/openbook/d/diamonds_are_a_girls_best_friend.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 26, 33, 52; Notice; Index; Endings: 50 |
| [Diana](../src/pop/diana.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Diane](../src/openbook/d/diane.ly.tera) | Initial 328 | M, S, B | - |
| [Diary](../src/pop/diary.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 1, "To Coda" at 15, "D.S. al Coda" at 24, "Coda" at 25 |
| [Dicitencello Vuie](../src/openbook/d/dicitencello_vuie.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Ties: 21, 25 |
| [Dick Gossip's](../src/folk/dick_gossips.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Dick Sherlock's](../src/folk/dick_sherlocks.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Dick's Maggot](../src/folk/dicks_maggot.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 1, forward repeat assumed at 5 |
| [Did I Remember?](../src/openbook/d/did_i_remember.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 7, 8, 24; Notice; Index |
| [Did You Ever See A Dream Walking?](../src/openbook/d/did_you_ever_see_a_dream_walking.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 13; Notice; Page; Endings: 32 |
| [Did You Wash Your Father's Shirt](../src/folk/did_you_wash_your_fathers_shirt.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Didn't We](../src/openbook/d/didnt_we.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Die Kleine Tur Zum Paradies](../src/folk/die_kleine_tur_zum_paradies.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 2, coda at 16, "D.S. al Fine" at 34, coda at 35, "Fine" at 39 |
| [Die Young](../src/pop/die_young.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Dig](../src/openbook/d/dig.ly.tera) | Initial 328 | M, S, B | Notice; Route: to coda at 30, coda at 33 |
| [Diga, Diga, Doo](../src/openbook/d/diga_diga_doo.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Dill Pickle Rag](../src/folk/dill_pickle_rag.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Dillon Brown](../src/folk/dillon_brown.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Dillon's Fancy](../src/folk/dillons_fancy.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Din Tarrant's](../src/folk/din_tarrants.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Ding Dong Merrily on High](../src/christmas/ding_dong_merrily_on_high.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Dinny Delaney's](../src/folk/dinny_delaneys.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Dinny O'Keefe's](../src/folk/dinny_okeefes.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Dionne](../src/folk/dionne.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Dippermouth Blues](../src/openbook/d/dippermouth_blues.ly.tera) | Initial 328 | M, S, B | - |
| [Dites - Moi](../src/openbook/d/dites_moi.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Dixie](../src/openbook/d/dixie.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Dixie Hoedown](../src/folk/dixie_hoedown.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Diz Que Fui Por Aí](../src/openbook/d/diz_que_fui_por_ai.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 42; Route: "Fine" at 29, "D.C. al Fine" at 45; No chords |
| [Djatchko Kolo](../src/folk/djatchko_kolo.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Do I Hear A Waltz](../src/openbook/d/do_i_hear_a_waltz.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Do I Love You?](../src/openbook/d/do_i_love_you.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Do I Worry?](../src/openbook/d/do_i_worry.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 3, 11; Notice; Index; Endings: forward repeat assumed at 1 |
| [Do It Again!](../src/openbook/d/do_it_again.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Ties: 11 |
| [Do That To Me One More Time](../src/pop/do_that_to_me_one_more_time.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 15 |
| [Do What You Do, Do Well](../src/country/do_what_you_do_do_well.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Do You Ever Think Of Me?](../src/openbook/d/do_you_ever_think_of_me.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 23, 31, 33; Notice; Index; Endings: backward repeat assumed at 31, empty final ending after 32 |
| [Do You Hear the People Sing?](../src/pop/do_you_hear_the_people_sing.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Do You Hear What I Hear?](../src/christmas/do_you_hear_what_i_hear.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 33; Notice; Index; Endings: backward repeat assumed at 15 |
| [Do You Know My Jesus?](../src/gospel/do_you_know_my_jesus.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Do You Know The Way To San Jose?](../src/pop/do_you_know_the_way_to_san_jose.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Do You Want Any More?](../src/folk/do_you_want_any_more.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Do You Want To Dance](../src/pop/do_you_want_to_dance.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 8, 16, 24, 52, 59; Notice; Index; Ties: 48 |
| [Do You Want To Know A Secret](../src/rockbook/beatles/do_you_want_to_know_a_secret.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 17, "D.C. al Coda" at 34, coda at 40 |
| [Do You?](../src/openbook/d/do_you.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 34; Notice; Index; Endings: 32 |
| [Do-Re-Mi](../src/openbook/d/do_re_mi.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Doc Boyd](../src/folk/doc_boyd.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Doctor O'Neill](../src/folk/doctor_oneill.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Does The Spearmint Lose Its Flavor On The Bedpost Overnight](../src/openbook/d/does_the_spearmint_lose_its_flavor_on_the_bedpost_overnight.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Does Your Heart Beat For Me](../src/openbook/d/does_your_heart_beat_for_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Dolores](../src/openbook/d/dolores.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Domhnall Dubh](../src/folk/domhnall_dubh.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Dominique](../src/pop/dominique.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 15, "D.S. al Coda" at 26, coda at 27 |
| [Domino](../src/openbook/d/domino.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Don'cha Go 'Way Mad](../src/openbook/d/doncha_go_way_mad.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Don't](../src/rockbook/elvis_presley/dont.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Don't Ask](../src/pop/dont_ask.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Don't Ask Me Why](../src/openbook/d/dont_ask_me_why.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Don't Be Afraid Of Romance](../src/openbook/d/dont_be_afraid_of_romance.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Don't Be Cruel](../src/rockbook/elvis_presley/dont_be_cruel.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Don't Be That Way](../src/openbook/d/dont_be_that_way.ly.tera) | Initial 328 | M, S, B | Spacing: 2, 4, 6, 8, 10, 12, 14, 16, 26, 28, 30, 32 |
| [Don't Break The Heart That Loves You](../src/pop/dont_break_the_heart_that_loves_you.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 4; Notice; Index |
| [Don't Bring Lulu](../src/openbook/d/dont_bring_lulu.ly.tera) | Initial 328 | M, S, B | - |
| [Don't Cry For Me Argentina](../src/openbook/d/dont_cry_for_me_argentina.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Don't Cry Out Loud](../src/pop/dont_cry_out_loud.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Don't Dilly Dally On The Way](../src/openbook/d/dont_dilly_dally_on_the_way.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Don't Fence Me In](../src/openbook/d/dont_fence_me_in.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 9, 24; Notice; Page |
| [Don't Go To Strangers](../src/openbook/d/dont_go_to_strangers.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 15, 31; Notice |
| [Don't It Make My Brown Eyes Blue](../src/country/dont_it_make_my_brown_eyes_blue.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Don't Know Much](../src/pop/dont_know_much.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 30, 40, 45; Notice; Index |
| [Don't Know Why](../src/openbook/d/dont_know_why.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 5, segno at 24 |
| [Don't Let The Stars Get In Your Eyes](../src/country/dont_let_the_stars_get_in_your_eyes.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "Fine" at 19, "D.S.alFine" at 35 |
| [Don't Let The Sun Catch You Crying](../src/pop/dont_let_the_sun_catch_you_crying.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 2, 6, 17, 24, 35, 36, 44, 46, 50, 60; Notice; Index |
| [Don't Make Fun Of Daddy's Voice](../src/rockbook/morrissey/dont_make_fun_of_daddys_voice.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 1, 6, 11, 15 |
| [Don't Rain On My Parade](../src/openbook/d/dont_rain_on_my_parade.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 7, 8, 15, 42, 49, 50, 51; Notice; Page |
| [Don't Sit Under The Apple Tree](../src/openbook/d/dont_sit_under_the_apple_tree.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Don't Smoke in Bed](../src/openbook/d/dont_smoke_in_bed.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 16, 18, 20, 24, 32, 34, 36, 40; Notice; Page |
| [Don't Speak](../src/rockbook/no_doubt/dont_speak.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: empty final ending after 52 |
| [Don't Stop Believin'](../src/pop/dont_stop_believin.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 17 |
| [Don't Sweetheart Me](../src/openbook/d/dont_sweetheart_me.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 33; Notice; Index |
| [Don't Tell A Lie About Me, Dear](../src/openbook/d/dont_tell_a_lie_about_me_dear.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Don't Think Twice,It's All Right](../src/rockbook/bob_dylan/dont_think_twice_its_all_right.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 36, 70 |
| [Don't Worry 'Bout Me](../src/openbook/d/dont_worry_bout_me.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 34, 35; Notice; Page |
| [Don't Worry Baby](../src/rockbook/beach_boys/dont_worry_baby.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Don't Worry, Be Happy](../src/pop/dont_worry_be_happy.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Don't You Know](../src/classical/dont_you_know.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Don't You Know I Care](../src/openbook/d/dont_you_know_i_care.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Don't You Love Her Madly?](../src/rockbook/doors/dont_you_love_her_madly.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 27 |
| [Don't You Worry 'Bout A Thing](../src/pop/dont_you_worry_bout_a_thing.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 16, "D.S. al Coda" at 54, coda at 55; Endings: forward repeat assumed at 20, 17 |
| [Dona Nobis Pacem](../src/gospel/dona_nobis_pacem.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Donal O'Connor's](../src/folk/donal_oconnors.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Donald Blue](../src/folk/donald_blue.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Donald Ian Rankine](../src/folk/donald_ian_rankine.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Donna](../src/rockbook/ritchie_valens/donna.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Donnybrook Fair](../src/folk/donnybrook_fair.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [Doodle-Doo-Doo](../src/openbook/d/doodle_doo_doo.ly.tera) | Initial 328 | M, S, B | - |
| [Doodley Doodley Dank](../src/folk/doodley_doodley_dank.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [Doralice](../src/openbook/d/doralice.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Dormi, Dormi, Dormi](../src/openbook/d/dormi_dormi_dormi.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: coda at 37, "To Coda" at 37, "D.C. al Coda" at 55, coda at 57, "Coda" at 57 |
| [Dornoch Links](../src/folk/dornoch_links.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Dorset Four Hand Reel](../src/folk/dorset_four_hand_reel.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 33, 34 |
| [Dos Gardenias](../src/openbook/d/dos_gardenias.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 10, 15, 31, 55, 62, 67; Notice; Index |
| [Double Rise](../src/folk/double_rise.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 1, forward repeat assumed at 18, forward repeat assumed at 26 |
| [Douce Ambiance](../src/openbook/d/douce_ambiance.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: coda at 6, "LAST TIME TO CODA" at 6, coda at 41 |
| [Dowd's Favourite](../src/folk/dowds_favourite.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Down Among The Sheltering Palms](../src/openbook/d/down_among_the_sheltering_palms.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Down At The Old Bull And Bush](../src/openbook/d/down_at_the_old_bull_and_bush.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Down By The Old Mill Stream](../src/folk/down_by_the_old_mill_stream.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: 49 |
| [Down By The River](../src/openbook/d/down_by_the_river.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 6, 16, 22, 27, 28; Notice; Index |
| [Down In The Depths](../src/openbook/d/down_in_the_depths.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Endings: 54; Ties: 15, 23, 24 |
| [Down In The Glen](../src/folk/down_in_the_glen.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Down in the Mines](../src/folk/down_in_the_mines.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Down On The Corner](../src/rockbook/creedence_clearwater_revival/down_on_the_corner.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 17, "D.S." at 25 |
| [Down The Back Lane](../src/folk/down_the_back_lane.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Down The Broom](../src/folk/down_the_broom.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Down The Road](../src/folk/down_the_road.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Down the Tannoch Road](../src/folk/down_the_tannoch_road.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Down With Love](../src/openbook/d/down_with_love.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Down Yonder](../src/openbook/d/down_yonder.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 63; Ties: 41, 43 |
| [Downton Abbey Theme](../src/pop/downton_abbey_theme.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Downtown](../src/pop/downtown.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 29 |
| [Dr Jazz](../src/openbook/d/dr_jazz.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Dr. Gilbert's](../src/folk/dr_gilberts.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Drag Her Round The Road](../src/folk/drag_her_round_the_road.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Dream](../src/openbook/d/dream.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Dream a Little Dream of Me](../src/openbook/d/dream_a_little_dream_of_me.ly.tera) | Initial 328 | M, S, B | - |
| [Dream Dancing](../src/openbook/d/dream_dancing.ly.tera) | Initial 328 | M, S, B | Spacing: 52; Notice |
| [Dream Lover](../src/pop/dream_lover.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 60; Notice; Index |
| [Dreamin'](../src/pop/dreamin.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Dreams Of The Everyday Housewife](../src/country/dreams_of_the_everyday_housewife.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Dreamsville](../src/openbook/d/dreamsville.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 6, 14, 30; Notice; Page |
| [Dreamy Eyes](../src/pop/dreamy_eyes.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Dribbles Of Brandy](../src/folk/dribbles_of_brandy.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Drifting and Dreaming](../src/openbook/d/drifting_and_dreaming.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Drink to Me Only with Thine Eyes](../src/folk/drink_to_me_only_with_thine_eyes.ly.tera) | Initial 328 | M, S, B | - |
| [Drinking From My Saucer](../src/gospel/drinking_from_my_saucer.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 3, 10, 19, 26, 51, 58 |
| [Drogheda Bay](../src/folk/drogheda_bay.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Drops of Brandy](../src/folk/drops_of_brandy.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 6 |
| [Drover Lads](../src/folk/drover_lads.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Drowsy Maggie](../src/folk/drowsy_maggie.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Drummond Castle](../src/folk/drummond_castle.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Drumnagarry](../src/folk/drumnagarry.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Drunk At Night And Dry In The Morning](../src/folk/drunk_at_night_and_dry_in_the_morning.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Drunken Piper](../src/folk/drunken_piper.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Drunken Sailor](../src/folk/drunken_sailor.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Du kom med alt det der var dig](../src/folk/du_kom_med_alt_det_der_var_dig.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Du schreibst Geschichte](../src/rockbook/madsen/du_schreibst_geschichte.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Du, Du Liegst Mir Im Herzen](../src/folk/du_du_liegst_mir_im_herzen.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Dublin Airport](../src/folk/dublin_airport.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Dublin Streets](../src/folk/dublin_streets.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Dubuque](../src/folk/dubuque.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Duchess of Hamilton's Rant](../src/folk/duchess_of_hamiltons_rant.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Duck River](../src/folk/duck_river.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Duizenden mooie dromen](../src/pop/duizenden_mooie_dromen.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: 38 |
| [Duke Of Perth](../src/folk/duke_of_perth.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Dulaman Na Binne Bui](../src/folk/dulaman_na_binne_bui.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Duncan](../src/country/duncan.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Duncan's Waltz](../src/folk/duncans_waltz.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Dungaree Doll](../src/pop/dungaree_doll.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Dunphy's](../src/folk/dunphys.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Durang's](../src/folk/durangs.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Durham Rangers](../src/folk/durham_rangers.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Durham Town](../src/folk/durham_town.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Dusky Meadow](../src/folk/dusky_meadow.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Dust in the Wind](../src/rockbook/kansas/dust_in_the_wind.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 10; Notice; Index |
| [Dust My Broom](../src/rockbook/robert_johnson/dust_my_broom.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Dwelling Place](../src/gospel/dwelling_place.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Dwyer's](../src/folk/dwyers.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Dálaigh's](../src/folk/dalaighs.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Délibábos Hortobágyon](../src/folk/delibabos_hortobagyon.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Dónall Na Gréine](../src/folk/donall_na_greine.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [E Pari Ra](../src/folk/e_pari_ra.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [E preciso dizer adeus](../src/openbook/e/e_preciso_dizer_adeus.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Eamon Coyne's](../src/folk/eamon_coynes.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Eanach Dhúin](../src/folk/eanach_dhuin.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Earl Bley's Jig](../src/folk/earl_bleys_jig.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Early In The Morning](../src/pop/early_in_the_morning.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: segno at 15, "To Coda" at 28, "D.S. al Coda" at 36, coda at 39, "CODA" at 39; Endings: 29 |
| [Early Morning Rain](../src/rockbook/gordon_lightfoot/early_morning_rain.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 9, 20, 34; Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Early One Morning](../src/folk/early_one_morning.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Ease Your Mind](../src/rockbook/sioen/ease_your_mind.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [East Dene](../src/folk/east_dene.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [East Hill Breakdown](../src/folk/east_hill_breakdown.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [East Neuk of Fife](../src/folk/east_neuk_of_fife.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [East Of The Hebrides](../src/folk/east_of_the_hebrides.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [East Tennessee Blues](../src/folk/east_tennessee_blues.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Easter Parade](../src/openbook/e/easter_parade.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 16, 32; Notice; Page |
| [Easter Snow](../src/folk/easter_snow.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Easy Street](../src/openbook/e/easy_street.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Ebb Tide](../src/openbook/e/ebb_tide.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Echoes Of Killarney](../src/folk/echoes_of_killarney.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Ed Reavy's](../src/folk/ed_reavys.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Eddie Kelly's](../src/folk/eddie_kellys.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Edelweiss](../src/openbook/e/edelweiss.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Een Beetje Verliefd](../src/pop/een_beetje_verliefd.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 5, coda at 37, segno at 46, coda at 47 |
| [Een Bloemetjesgordijn](../src/folk/een_bloemetjesgordijn.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 4, coda at 34, segno at 62, coda at 63 |
| [Een Hartje Van Goud](../src/folk/een_hartje_van_goud.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Egan's](../src/folk/egans.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Eger városa](../src/folk/eger_varosa.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Egy Asszonynak Kilenc A Leánya](../src/folk/egy_asszonynak_kilenc_a_leanya.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 12 |
| [Egyptian Fantasy](../src/openbook/e/egyptian_fantasy.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 15, 17, 18, 20, 21, 23, 25, 26, 28, 29, 32; Notice; Index |
| [Egyszer Egy Kiralyfi](../src/folk/egyszer_egy_kiralyfi.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Együtt Fog Ujjongni](../src/gospel/egyutt_fog_ujjongni.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Eibhlí Gheal Chiúin Ní Chearbhaill](../src/folk/eibhli_gheal_chiuin_ni_chearbhaill.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Eight Days A Week](../src/openbook/e/eight_days_a_week.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: to coda at 16, D.S. at 25, coda at 26 |
| [Eighth Of January](../src/folk/eighth_of_january.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Eilean Beag Donn A' Chuain](../src/folk/eilean_beag_donn_a_chuain.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Eileen Curran](../src/folk/eileen_curran.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Eileen O'Callaghan's](../src/folk/eileen_ocallaghans.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Eileen O'Grady](../src/folk/eileen_ogrady.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Eileen O'Riordan's](../src/folk/eileen_oriordans.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Ein Bett Im Kornfeld](../src/pop/ein_bett_im_kornfeld.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Ein Bißchen Frieden](../src/pop/ein_bi_chen_frieden.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 10, coda at 27, segno at 30, coda at 31; Endings: empty final ending after 28 |
| [Eine Insel Für Zwei](../src/folk/eine_insel_fur_zwei.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 21, 22, 25, 26, 27, 29, 30, 33, 34; Route: "Fine" at 21; Endings: empty final ending after 36, 20 |
| [Either It's Love Or It Isn't](../src/openbook/e/either_its_love_or_it_isnt.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 2, 8, 12, 16, 20, 28, 32; Notice; Index; Ties: 31 |
| [Eklunda](../src/folk/eklunda.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [El Choclo](../src/openbook/e/el_choclo.ly.tera) | Initial 328 | M, S, B | Endings: 25, 34 |
| [El Condor Pasa](../src/folk/el_condor_pasa.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [El Cuarto De Tula](../src/openbook/e/el_cuarto_de_tula.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [El Cumbanchero](../src/openbook/e/el_cumbanchero.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: segno at 2, coda at 16, "To Coda" at 16, "D.S. al Coda" at 34, "Coda" at 36 |
| [El dia que me quieras](../src/openbook/e/el_dia_que_me_quieras.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: 57 |
| [El Paso](../src/country/el_paso.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 8; Ties: 38 |
| [El Pueblo Unido Jamás Será Vencido](../src/folk/el_pueblo_unido_jamas_sera_vencido.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 16 |
| [El Rancho Rock](../src/rockbook/champs/el_rancho_rock.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 28 |
| [El Relicario](../src/openbook/e/el_relicario.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Eleanor Neary's](../src/folk/eleanor_nearys.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Eleanor Plunkett](../src/folk/eleanor_plunkett.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [Eleanor Rigby](../src/openbook/e/eleanor_rigby.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Electric Feel](../src/rockbook/mgmt/electric_feel.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 1, 3, 7, 9, 11, 13, 15, 21, 23, 27, 31, 33 |
| [Elindultam Szep Hazambol](../src/folk/elindultam_szep_hazambol.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Elizabeth Kelly's Delight](../src/folk/elizabeth_kellys_delight.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Elke Zonnestraal Ben Jij](../src/pop/elke_zonnestraal_ben_jij.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Ella](../src/pop/ella.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 107 |
| [Elment A Lidi Néni A Vásárba](../src/folk/elment_a_lidi_neni_a_vasarba.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Elmer's Tune](../src/openbook/e/elmers_tune.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Elmultak A Mezeshetek](../src/folk/elmultak_a_mezeshetek.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Elsie Marley](../src/folk/elsie_marley.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Elvira](../src/openbook/e/elvira.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Elzic's Farewell](../src/folk/elzics_farewell.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [Embraceable You](../src/openbook/e/embraceable_you.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 12, 16, 20, 24, 31, 32 |
| [Emily](../src/openbook/e/emily.ly.tera) | Initial 328 | M, S, B | - |
| [Emma](../src/folk/emma.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Emma And Jamie's Wedding](../src/folk/emma_and_jamies_wedding.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Emmanuel](../src/gospel/emmanuel.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Emotions](../src/country/emotions.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Empty Arms](../src/pop/empty_arms.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Empty Chairs At Empty Tables](../src/openbook/e/empty_chairs_at_empty_tables.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "To Coda" at 7, "D.C. al Coda" at 25, coda at 26; Endings: forward repeat assumed at 1, backward repeat assumed at 8 |
| [En Az Ejjel Nem Aludtam Egy Orat](../src/folk/en_az_ejjel_nem_aludtam_egy_orat.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 12 |
| [En Dan Die Handjes De Lucht In](../src/folk/en_dan_die_handjes_de_lucht_in.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [En Dro](../src/folk/en_dro.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [En Elmentem A Kocsmaba Magamat Mulatni](../src/folk/en_elmentem_a_kocsmaba_magamat_mulatni.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [En Vagyok Az, Aki Nem Jo](../src/folk/en_vagyok_az_aki_nem_jo.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Encadenados](../src/openbook/e/encadenados.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Enchanted](../src/pop/enchanted.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Endless Love](../src/openbook/e/endless_love.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: to coda at 22, D.S. at 38, coda at 39 |
| [Endlessly](../src/openbook/e/endlessly.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [English Country Garden](../src/folk/english_country_garden.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16; Notice; Index |
| [Enjoy Yourself](../src/openbook/e/enjoy_yourself.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Enlist For A Sailor](../src/folk/enlist_for_a_sailor.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Enrico](../src/folk/enrico.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Entre Le Boeuf Et L'Ane Gris](../src/christmas/entre_le_boeuf_et_lane_gris.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 9, 15, 19, 20; Notice; Index; Endings: 13 |
| [Entree](../src/folk/entree.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Eonach Mhic Coilín](../src/folk/eonach_mhic_coilin.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Er Staat Een Paard In De Gang](../src/folk/er_staat_een_paard_in_de_gang.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 3, coda at 18, "D.S. al Coda" at 25, coda at 26 |
| [Erdo, Erdo, Erdo, Marosszeki Kerek Erdo](../src/folk/erdo_erdo_erdo_marosszeki_kerek_erdo.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1 |
| [Erdo, Erdo, Kerek Erdo](../src/folk/erdo_erdo_kerek_erdo.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Erdélyi Induló](../src/folk/erdelyi_indulo.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Erdő Mellett Estvéledtem](../src/folk/erdo_mellett_estveledtem.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Erdő mellett nem jó lakni](../src/folk/erdo_mellett_nem_jo_lakni.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Erdő Szélén Sátoroznak](../src/folk/erdo_szelen_satoroznak.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Erin's Shore](../src/folk/erins_shore.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Es Gibt Kein Bier Auf Hawaii](../src/folk/es_gibt_kein_bier_auf_hawaii.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 36 |
| [Es ist ein Ros entsprungen](../src/christmas/es_ist_ein_ros_entsprungen.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Es wird scho glei dumpa](../src/christmas/es_wird_scho_glei_dumpa.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Esik az eső, ázik a heveder](../src/folk/esik_az_eso_azik_a_heveder.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 2, "D.C. al Fine" at 4 |
| [Esik Eső Csendesen](../src/folk/esik_eso_csendesen.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 3, "D.C. al Fine" at 8 |
| [Esik Eső, De Nem Ázok](../src/folk/esik_eso_de_nem_azok.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [España Waltzes](../src/classical/espana_waltzes.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "D.C. al Fine" at 35, segno at 37, "Fine" at 51, "D.S. al Fine" at 70; Endings: forward repeat assumed at 1, backward repeat assumed at 17, backward repeat assumed at 33, empty final ending after 34, 68 |
| [Espoirs Perdus](../src/pop/espoirs_perdus.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 151; Endings: 32, 50, 116 |
| [Espresso Polka](../src/folk/espresso_polka.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Essa Moça Tá Diferente](../src/openbook/e/essa_moca_ta_diferente.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 16, segno at 25, segno at 35 |
| [Esta Plena](../src/openbook/e/esta_plena.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Estate](../src/openbook/e/estate.ly.tera) | Initial 328 | M, S, B | Notice |
| [Este Van Már, Késő Este, Pásztortüzek](../src/folk/este_van_mar_keso_este_pasztortuzek.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Esther's](../src/folk/esthers.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Estrellita](../src/openbook/e/estrellita.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 39; Notice; Index |
| [Esztike](../src/folk/esztike.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1 |
| [Eternal Father, Strong to Save](../src/gospel/eternal_father_strong_to_save.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Eternal Flame](../src/pop/eternal_flame.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: coda at 6, "D.C. al Coda (w. repeat)" at 25, coda at 26; Endings: forward repeat assumed at 1; Ties: 37 |
| [Eternally](../src/openbook/e/eternally.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 35; Notice; Page; Endings: 33 |
| [Eternity](../src/pop/eternity.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 40; Notice; Index; Endings: forward repeat assumed at 1, 25, 50 |
| [Eu Sei Que Vou Te Amar](../src/openbook/e/eu_sei_que_vou_te_amar.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Eugene Stratton](../src/folk/eugene_stratton.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Ev Chistr 'Ta, Laou](../src/folk/ev_chistr_ta_laou.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Ev'ry Day Of My Life](../src/openbook/e/evry_day_of_my_life.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Ev'rything I Love](../src/openbook/e/evrything_i_love.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 47, 50; Notice; Page |
| [Ev'rything I've Got (Belongs To You)](../src/openbook/e/evrything_ive_got_belongs_to_you.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Route: segno at 9, "To Coda" at 60, "D.S. al Coda" at 64, coda at 65; Endings: 61 |
| [Ev'rywhere](../src/openbook/e/evrywhere.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Evening Bells](../src/openbook/e/evening_bells.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Ever Gentle, Ever Sweet](../src/gospel/ever_gentle_ever_sweet.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 8, 16, 26, 34, 44, 52 |
| [Evergreen](../src/openbook/e/evergreen.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 44; Notice; Page |
| [Every Breath You Take](../src/rockbook/sting/every_breath_you_take.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 15, "Coda" at 53 |
| [Every Little Movement](../src/openbook/e/every_little_movement.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Every Little Thing She Does Is Magic](../src/rockbook/sting/every_little_thing_she_does_is_magic.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 24; Notice; Index; Route: segno at 1, coda at 14, coda at 17, segno at 18, "D.S. al Coda" at 18 |
| [Every Night About This Time](../src/openbook/e/every_night_about_this_time.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Every Time I Look At You](../src/pop/every_time_i_look_at_you.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 14, 18, 31, 43, 47; Notice; Index |
| [Every Time Two Fools Collide](../src/country/every_time_two_fools_collide.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Every Which Way But Loose](../src/country/every_which_way_but_loose.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Everybody Hurts](../src/rockbook/rem/everybody_hurts.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 43; Route: segno at 4, coda at 18, "To Coda" at 18, "D.S. al Coda" at 34, coda at 35 |
| [Everybody Loves Somebody Sometime](../src/openbook/e/everybody_loves_somebody_sometime.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 8, 20, 24, 32; Notice; Page |
| [Everybody Ought To Go To Sunday School](../src/gospel/everybody_ought_to_go_to_sunday_school.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Everybody's Somebody's Fool](../src/country/everybodys_somebodys_fool.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "D.S. al Fine" at 52 |
| [Everybody's Talkin'](../src/pop/everybodys_talkin.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: "D.C.al.Coda" at 31, coda at 32 |
| [Everyone Is Someone If You Love Them](../src/pop/everyone_is_someone_if_you_love_them.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 15 |
| [Everyone's Gone To The Moon](../src/pop/everyones_gone_to_the_moon.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Everything](../src/pop/everything.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 15, 25, 29, 53, 57; Endings: malformed repeat/ending markup flattened |
| [Everything A Man Could Ever Need](../src/country/everything_a_man_could_ever_need.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 37; Notice; Index; Route: segno at 1, "To Coda" at 55, "D.S. al Coda" at 58, coda at 59 |
| [Everything I Have Is Yours](../src/openbook/e/everything_i_have_is_yours.ly.tera) | Initial 328 | M, S, B | Spacing: 16 |
| [Everything Is Beautiful](../src/pop/everything_is_beautiful.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Everywhere You Go](../src/openbook/e/everywhere_you_go.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Evil Ways](../src/rockbook/santana/evil_ways.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 7, 25, 44, 61, 62, 63; Notice; Index |
| [Exodus](../src/openbook/e/exodus.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Expectation Waltz (Ozhidanie)](../src/folk/expectation_waltz_ozhidanie.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 32, "D.C." at 67; Endings: forward repeat assumed at 1 |
| [Experimental Film](../src/rockbook/they_might_be_giants/experimental_film.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Eye Level](../src/pop/eye_level.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Eye of the Tiger](../src/rockbook/survivor/eye_of_the_tiger.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 18 |
| [Eyes of Blue](../src/folk/eyes_of_blue.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Ez A Vonat Most Van Indulóban](../src/folk/ez_a_vonat_most_van_induloban.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Ez Az A Nap](../src/gospel/ez_az_a_nap.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Fabiola](../src/pop/fabiola.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 9, "D.S." at 26; Endings: malformed repeat/ending markup flattened |
| [Fair Jenny's Jig](../src/folk/fair_jennys_jig.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Fairest Lord Jesus](../src/gospel/fairest_lord_jesus.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Fairy Dance](../src/folk/fairy_dance.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 6 |
| [Fais Comme L'Oiseau](../src/pop/fais_comme_loiseau.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 5, "To Coda" at 11, "D.S. al Coda" at 20, coda at 21 |
| [Fais Dodo](../src/folk/fais_dodo.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Faith Can Move Mountains](../src/openbook/f/faith_can_move_mountains.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Faithful Forever](../src/openbook/f/faithful_forever.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 31 |
| [Fallin'](../src/pop/fallin.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Falling About](../src/folk/falling_about.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1, forward repeat assumed at 9 |
| [Falling In Love Again](../src/openbook/f/falling_in_love_again.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Falling Slowly](../src/rockbook/glen_hansard/falling_slowly.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Fanny Power](../src/folk/fanny_power.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Fantastic Circle](../src/pop/fantastic_circle.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 1, 9 |
| [Fantômas](../src/pop/fantomas.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Far Away Places](../src/openbook/f/far_away_places.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 15, 16, 31, 32; Notice; Page |
| [Far From Home](../src/folk/far_from_home.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Farewell](../src/folk/farewell.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Farewell Marian](../src/folk/farewell_marian.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Farewell To Connaught](../src/folk/farewell_to_connaught.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Farewell To Erin](../src/folk/farewell_to_erin.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Farewell To Fiunary](../src/folk/farewell_to_fiunary.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Farewell To Gurteen](../src/folk/farewell_to_gurteen.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Farewell To Ireland](../src/folk/farewell_to_ireland.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Farewell To Leitrim](../src/folk/farewell_to_leitrim.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Farewell To Lisheen](../src/folk/farewell_to_lisheen.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Farewell To The Creeks](../src/folk/farewell_to_the_creeks.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Farewell To The Troubles Of The World](../src/folk/farewell_to_the_troubles_of_the_world.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Farewell to Whisky](../src/folk/farewell_to_whisky.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Farmer's Jamboree](../src/folk/farmers_jamboree.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Farmer's Market](../src/openbook/f/farmers_market.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 6, Fine at 28 |
| [Faroe Rum](../src/folk/faroe_rum.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Farrel O'Gara's](../src/folk/farrel_ogaras.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Fascinating Rhythm](../src/openbook/f/fascinating_rhythm.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 24 |
| [Fascination](../src/openbook/f/fascination.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 8, 24; Notice; Page |
| [Fashions For Spring](../src/pop/fashions_for_spring.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 19 |
| [Fasten The Leg In Her](../src/folk/fasten_the_leg_in_her.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Fatback](../src/openbook/f/fatback.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 2, 3, 10, 14, 15, 22; Notice; Index; Route: "Coda" at 40; Endings: forward repeat assumed at 2 |
| [Father And Son](../src/rockbook/cat_stevens/father_and_son.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: coda at 10, coda at 19 |
| [Father Dollard's](../src/folk/father_dollards.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Father Kelly's Jig](../src/folk/father_kellys_jig.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Fawn Eyes](../src/openbook/f/fawn_eyes.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 43; Route: coda at 23, coda at 43; Endings: 58 |
| [Fear A' Bhàta](../src/folk/fear_a_bhata.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Feed The Birds](../src/openbook/f/feed_the_birds.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Feel](../src/pop/feel.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Feel Like Makin' Love](../src/openbook/f/feel_like_makin_love.ly.tera) | Initial 328 | M, S, B | - |
| [Feelin' Groovy](../src/pop/feelin_groovy.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Feeling Good](../src/openbook/f/feeling_good.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 5, 10, 12, 15, 17, 22, 28, 33, 34, 35; Notice; Page |
| [Feelings](../src/openbook/f/feelings.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Feher Kapcat Igazan](../src/folk/feher_kapcat_igazan.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "Fine" at 3, "D.C. al Fine" at 6; Endings: forward repeat assumed at 1 |
| [Fehér Fuszulykavirág](../src/folk/feher_fuszulykavirag.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Fel Nagy Oromre](../src/christmas/fel_nagy_oromre.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Fel, fel, cserkészpajtás](../src/folk/fel_fel_cserkeszpajtas.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1; No chords |
| [Feliz Navidad](../src/christmas/feliz_navidad.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 5, coda at 10, "To Coda" at 10, "D.S. al Coda" at 36, "Coda" at 37 |
| [Felsutott A Nap Sugara](../src/folk/felsutott_a_nap_sugara.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Felszallott A Pava](../src/folk/felszallott_a_pava.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Fent Leszek Szerdán A Citadellán](../src/folk/fent_leszek_szerdan_a_citadellan.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 8, "D.C. al Fine" at 16; Endings: forward repeat assumed at 1 |
| [Fernando](../src/pop/fernando.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Ferny Hill](../src/folk/ferny_hill.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Ferry Cross the Mersey](../src/rockbook/gerry_and_the_pacemakers/ferry_cross_the_mersey.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 1, 2, 3, 5, 6, 7, 9, 16, 17, 19, 20, 21, 39, 41, 42, 43, 53, 55, 56; Notice; Index |
| [Feudin' And Fightin'](../src/openbook/f/feudin_and_fightin.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Ffidl Ffadl](../src/folk/ffidl_ffadl.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Fickle Fingers](../src/pop/fickle_fingers.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Fiddle Hill Jig](../src/folk/fiddle_hill_jig.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Fiddler's Cramp](../src/folk/fiddlers_cramp.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Fields of Gold](../src/rockbook/sting/fields_of_gold.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 40, 41, 55, 56, 57, 58; Notice; Page |
| [Fieldtown Processional](../src/folk/fieldtown_processional.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Fiery Clock Fyece](../src/folk/fiery_clock_fyece.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Fiesta Mexicana](../src/pop/fiesta_mexicana.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Fill Me Now](../src/gospel/fill_me_now.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Finbarr Dwyer's](../src/folk/finbarr_dwyers.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Finbarr Dwyer's Favourite](../src/folk/finbarr_dwyers_favourite.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Find Your Time](../src/pop/find_your_time.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Fine And Dandy](../src/openbook/f/fine_and_dandy.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 32, 33; Notice; Page |
| [Fingal's Cave](../src/folk/fingals_cave.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Fings Ain't Wot They Used T' Be](../src/openbook/f/fings_aint_wot_they_used_t_be.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Finnegan's Wake](../src/folk/finnegans_wake.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Fire And Rain](../src/rockbook/james_taylor/fire_and_rain.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 4, 23, 29, 48; Notice; Index |
| [Fire Down Below](../src/openbook/f/fire_down_below.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 15, "D.S. al Coda" at 41, coda at 42, "CODA" at 42 |
| [Fireflies](../src/pop/fireflies.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 80; Notice; Index; Endings: forward repeat assumed at 50, forward repeat assumed at 69, backward repeat assumed at 84 |
| [Fireman's](../src/folk/firemans.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Fireside Reel](../src/folk/fireside_reel.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Fisher's Hornpipe](../src/folk/fishers_hornpipe.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Fit As A Fiddle](../src/openbook/f/fit_as_a_fiddle.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 15, 24, 32, 33; Notice; Index; Endings: 31 |
| [Five Foot Two, Eyes of Blue](../src/openbook/f/five_foot_two_eyes_of_blue.ly.tera) | Initial 328 | M, S, B | - |
| [Five Long Years](../src/openbook/f/five_long_years.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Five O'Clock In The Morning](../src/folk/five_oclock_in_the_morning.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Flaherty's](../src/folk/flahertys.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Flapjack](../src/folk/flapjack.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Flashdance... What a Feeling](../src/pop/flashdance_what_a_feeling.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "D.S. al Coda" at 48, coda at 49; Ties: 68 |
| [Flight Of The Bumblebee](../src/classical/flight_of_the_bumblebee.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Flim](../src/pop/flim.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Flirt](../src/openbook/f/flirt.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 40; Notice; Index |
| [Flop-eared Mule](../src/folk/flop_eared_mule.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Flora Macdonald](../src/folk/flora_macdonald.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Flow Gently Sweet Afton](../src/folk/flow_gently_sweet_afton.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Flower Duet](../src/classical/flower_duet.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 24 |
| [Flower of Scotland](../src/folk/flower_of_scotland.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 11, 18; Notice; Index |
| [Flowers of Edinburgh](../src/folk/flowers_of_edinburgh.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 5, 6; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Flutes](../src/pop/flutes.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Fly Away](../src/country/fly_away.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "D.C.alCoda" at 37, "Coda" at 38 |
| [Fly Home, Little Heart](../src/openbook/f/fly_home_little_heart.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Fold Your Wings](../src/openbook/f/fold_your_wings.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Folie A Amphion](../src/openbook/f/folie_a_amphion.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Ties: 15 |
| [Follow me](../src/country/follow_me.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Follow Me Up To Carlow](../src/folk/follow_me_up_to_carlow.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Foolish Pride](../src/pop/foolish_pride.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Fools rush in](../src/openbook/f/fools_rush_in.ly.tera) | Initial 328 | M, S, B | Notice |
| [Foot Tapper](../src/rockbook/shadows/foot_tapper.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Footprints In The Sand](../src/pop/footprints_in_the_sand.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 6, 7, 10, 11, 12, 15, 19, 20, 23, 24, 27, 28, 29, 31, 35, 36, 37, 41, 44, 46, 47, 51, 53, 54, 57 |
| [Footy Aygen The Wa'](../src/folk/footy_aygen_the_wa.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [For Baby (For Bobbie)](../src/country/for_baby_for_bobbie.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [For Dancers Only](../src/openbook/f/for_dancers_only.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: repeat end assumed at 36 |
| [For He's A Jolly Good Fellow](../src/folk/for_hes_a_jolly_good_fellow.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [For Heaven's Sake](../src/openbook/f/for_heavens_sake.ly.tera) | Initial 328 | M, S, B | Spacing: 21; Notice |
| [For Lena And Lennie](../src/openbook/f/for_lena_and_lennie.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 1, 2, 4, 6, 9, 10, 11, 13, 16, 17, 20, 21, 23, 25; Notice; Index |
| [For Me and My Gal](../src/openbook/f/for_me_and_my_gal.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 4, 16, 20; Notice; Page |
| [For Once In My Life](../src/pop/for_once_in_my_life.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 13, 40; Notice; Index; Endings: 30, forward repeat assumed at 1 |
| [For the Beauty of the Earth](../src/gospel/for_the_beauty_of_the_earth.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [For The First Time](../src/pop/for_the_first_time.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [For The Good Times](../src/openbook/f/for_the_good_times.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 34; Notice; Page |
| [For The Sake Of Old Decency](../src/folk/for_the_sake_of_old_decency.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [For The Very First Time](../src/openbook/f/for_the_very_first_time.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [For Turiya](../src/openbook/f/for_turiya.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [For You](../src/openbook/f/for_you.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 3 |
| [Forde's](../src/folk/fordes.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Forever](../src/openbook/f/forever.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Forever And Ever](../src/openbook/f/forever_and_ever.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Forget Domani](../src/openbook/f/forget_domani.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 25, 41; Notice; Index |
| [Forty Second Street](../src/openbook/f/forty_second_street.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 4, 11, 28; Notice; Page |
| [Forty Shades Of Green](../src/country/forty_shades_of_green.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 2 |
| [Foul Weather Call](../src/folk/foul_weather_call.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Four In The Morning](../src/country/four_in_the_morning.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Four on Six](../src/openbook/f/four_on_six.ly.tera) | Initial 328 | M, S, B | Notice |
| [Four Strong Winds](../src/folk/four_strong_winds.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "Fine" at 17 |
| [Four Walls](../src/country/four_walls.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Foxie Foxtrot](../src/pop/foxie_foxtrot.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: coda at 47, coda at 50 |
| [Fr. McKenzie's](../src/folk/fr_mckenzies.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Fradley Reel](../src/folk/fradley_reel.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 10 |
| [Fraher's](../src/folk/frahers.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Frailach](../src/folk/frailach.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Fram Apon Him](../src/folk/fram_apon_him.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Franc A'Phoill](../src/folk/franc_aphoill.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Frances John McGovern](../src/folk/frances_john_mcgovern.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Francis Aucoin](../src/folk/francis_aucoin.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [Frankie](../src/pop/frankie.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Fraulein](../src/country/fraulein.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 32; Notice; Index; Endings: 32 |
| [Fred Finn's](../src/folk/fred_finns.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Fred Roden's Reel](../src/folk/fred_rodens_reel.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Freds Frolics](../src/folk/freds_frolics.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Freight Train](../src/folk/freight_train.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [French Canadian Four-step](../src/folk/french_canadian_four_step.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Frenesi](../src/openbook/f/frenesi.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 32; Notice; Page |
| [Friday On My Mind](../src/rockbook/easybeats/friday_on_my_mind.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Friendly Persuasion](../src/openbook/f/friendly_persuasion.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Friends With You](../src/country/friends_with_you.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Friendship](../src/openbook/f/friendship.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Frim Fram Sauce](../src/openbook/f/frim_fram_sauce.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 2, 3, 4, 5, 6, 7, 10, 12, 13, 14, 15, 16, 18, 20, 21, 22, 23, 25, 26, 27, 29, 30, 31, 32, 34, 36, 37, 38, 39; Notice; Index |
| [From A Distance](../src/openbook/f/from_a_distance.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [From A Jack To A King](../src/country/from_a_jack_to_a_king.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [From All That Dwell Below The Skies](../src/gospel/from_all_that_dwell_below_the_skies.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [From Galway To Dublin](../src/folk/from_galway_to_dublin.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [From Here To Eternity](../src/openbook/f/from_here_to_eternity.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 32; Notice; Index; Ties: 32 |
| [From Me To You](../src/rockbook/beatles/from_me_to_you.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [From Russia With Love](../src/openbook/f/from_russia_with_love.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [From The Vine Came The Grape](../src/folk/from_the_vine_came_the_grape.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 2, "Fine" at 35, "D.S. al Fine" at 52; Endings: forward repeat assumed at 1, backward repeat assumed at 33 |
| [Fuir Le Bonheur De Peur Qu'Il Ne Se Sauve](../src/pop/fuir_le_bonheur_de_peur_quil_ne_se_sauve.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 9, "D.C. al Fine" at 15; Endings: forward repeat assumed at 1; No chords |
| [Full Moon And Empty Arms](../src/openbook/f/full_moon_and_empty_arms.ly.tera) | Initial 328 | M, S, B | Spacing: 3, 7, 13, 19, 23, 31; Notice |
| [Fun and Games](../src/openbook/f/fun_and_games.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Fun To Be Fooled](../src/openbook/f/fun_to_be_fooled.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Fungii Mama](../src/openbook/f/fungii_mama.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: segno at 1, coda at 24, coda at 26; Ties: 12 |
| [Funiculi, Funicula](../src/folk/funiculi_funicula.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Funky Bag](../src/openbook/f/funky_bag.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Funky Dog](../src/openbook/f/funky_dog.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Funky Dragonfly](../src/openbook/f/funky_dragonfly.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 1, 2; Endings: forward repeat assumed at 1; No chords |
| [Funny Face](../src/country/funny_face.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Funny girl](../src/openbook/f/funny_girl.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Funny How Time Slips Away](../src/country/funny_how_time_slips_away.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 11, 15, 16, 32, 43, 47, 48; Notice; Index |
| [Fur Elise](../src/classical/fur_elise.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Fáinne Geal An Lae](../src/folk/fainne_geal_an_lae.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Föl, Föl, Vitézek](../src/folk/fol_fol_vitezek.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Fölém Hajló Jóságodra](../src/gospel/folem_hajlo_josagodra.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [G. I. Jive](../src/openbook/g/g_i_jive.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Gabriel's Oboe](../src/pop/gabriels_oboe.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Galician](../src/folk/galician.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Galician Muiñeira](../src/folk/galician_muineira.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Gallagher's Frolics](../src/folk/gallaghers_frolics.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Galopede](../src/folk/galopede.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Galveston](../src/country/galveston.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Galway Bay](../src/folk/galway_bay.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Galway Races](../src/folk/galway_races.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Game of Thrones Main Theme](../src/pop/game_of_thrones_main_theme.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Games That Lovers Play](../src/pop/games_that_lovers_play.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Gan Ainm](../src/folk/gan_ainm.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Gangnam Style](../src/pop/gangnam_style.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Garden Song](../src/folk/garden_song.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: "ToCoda" at 15, "D.C." at 31, "alCoda" at 32, "Coda" at 34 |
| [Garrett Barry's](../src/folk/garrett_barrys.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Garry Owen](../src/folk/garry_owen.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Garster's Dream](../src/folk/garsters_dream.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Gaspe Reel](../src/folk/gaspe_reel.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Gavotte](../src/folk/gavotte.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Geaftaí Baile Bhuí](../src/folk/geaftai_baile_bhui.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Geef Mij De Liefde En De Gein](../src/folk/geef_mij_de_liefde_en_de_gein.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 12, coda at 39, segno at 72, coda at 73 |
| [Gehe Nicht, O Gregor](../src/folk/gehe_nicht_o_gregor.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Gentle On My Mind](../src/country/gentle_on_my_mind.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 4; Notice; Page; Endings: 34 |
| [Gentle Shepherd](../src/gospel/gentle_shepherd.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Geordie Hinnie](../src/folk/geordie_hinnie.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [George White's Favourite](../src/folk/george_whites_favourite.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Georgy Girl](../src/pop/georgy_girl.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 36; Notice; Page; Ties: 26 |
| [Ger The Rigger](../src/folk/ger_the_rigger.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Gerald Thomas' Burnt Potato](../src/folk/gerald_thomas_burnt_potato.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Gerry Commane's](../src/folk/gerry_commanes.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Gesu Bambino](../src/christmas/gesu_bambino.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Get A Life](../src/pop/get_a_life.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 21; Endings: forward repeat assumed at 32, backward repeat assumed at 35 |
| [Get Happy](../src/openbook/g/get_happy.ly.tera) | Initial 328 | M, S, B | Spacing: 33 |
| [Get Me Away From Here, I'm Dying](../src/rockbook/belle_and_sebastian/get_me_away_from_here_im_dying.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 5 |
| [Get Me to the Church on Time](../src/openbook/g/get_me_to_the_church_on_time.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Get Out And Get Under The Moon](../src/openbook/g/get_out_and_get_under_the_moon.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 4, 12, 16, 20, 28, 32, 44; Notice; Index |
| [Get Out Those Old Records](../src/openbook/g/get_out_those_old_records.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Get Up Old Woman And Shake Yourself](../src/folk/get_up_old_woman_and_shake_yourself.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Get Up, Stand Up](../src/rockbook/bob_marley/get_up_stand_up.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 16, "D.C. al Fine" at 32 |
| [Gevangen In Mijn Hart](../src/folk/gevangen_in_mijn_hart.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Ghoid Iad Mo Bhean Uam An Raoir](../src/folk/ghoid_iad_mo_bhean_uam_an_raoir.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Ghost Riders In The Sky](../src/country/ghost_riders_in_the_sky.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Gigi](../src/openbook/g/gigi.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Gigi L'Amoroso](../src/pop/gigi_lamoroso.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: segno at 46, segno at 74 |
| [Gilderoy](../src/folk/gilderoy.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Gillie Callum](../src/folk/gillie_callum.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [Gilly Gilly Ossenfeffer Katzenellen Bogen by the Sea](../src/pop/gilly_gilly_ossenfeffer_katzenellen_bogen_by_the_sea.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Gimme A Little Kiss, Will Ya, Huh?](../src/openbook/g/gimme_a_little_kiss_will_ya_huh.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Gin I Were Where The Gadie Rins](../src/folk/gin_i_were_where_the_gadie_rins.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 5; Endings: forward repeat assumed at 2 |
| [Gina](../src/pop/gina.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 33, 34; Notice; Index |
| [Gina Lollobrigida](../src/pop/gina_lollobrigida.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 6, "D.S. al Coda" at 37, coda at 38 |
| [Gingerbread Boy](../src/openbook/g/gingerbread_boy.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Gipsy's Hornpipe](../src/folk/gipsys_hornpipe.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Girl](../src/rockbook/beatles/girl.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 12; Notice; Index; Ties: 17, 21, 22, 23, 25; Route: segno at 2, coda at 12, coda at 12, segno at 26, coda at 27 |
| [Girl Afraid](../src/rockbook/smiths/girl_afraid.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Ties: 38 |
| [Girl Of My Dreams (I Love You)](../src/openbook/g/girl_of_my_dreams_i_love_you.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 24, 34; Notice; Page |
| [Girl, You'll Be A Woman Soon](../src/pop/girl_youll_be_a_woman_soon.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "D.S.alCoda.to" at 72, "Coda" at 74, "Coda" at 74 |
| [Girls Just Want to Have Fun](../src/pop/girls_just_want_to_have_fun.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: segno at 5, "To Coda" at 12, "D.S. al Coda" at 31, coda at 32 |
| [Gisburn Processional](../src/folk/gisburn_processional.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Git Along Little Dogies](../src/folk/git_along_little_dogies.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Give Me Back My Man](../src/rockbook/b52s/give_me_back_my_man.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 16, 35, 36; Endings: forward repeat assumed at 1 |
| [Give Me One Reason](../src/rockbook/tracy_chapman/give_me_one_reason.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Give Me the Simple Life](../src/openbook/g/give_me_the_simple_life.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Give My Regards To Broadway](../src/openbook/g/give_my_regards_to_broadway.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Give Them All To Jesus](../src/gospel/give_them_all_to_jesus.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Give Us A Drink Of Water](../src/folk/give_us_a_drink_of_water.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Glad To Be Unhappy](../src/openbook/g/glad_to_be_unhappy.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 23; Notice; Page |
| [Glencolmcille](../src/folk/glencolmcille.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Glendaruel Highlanders](../src/folk/glendaruel_highlanders.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Glendora](../src/pop/glendora.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Glengarry's Dirk](../src/folk/glengarrys_dirk.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Glengarry's March](../src/folk/glengarrys_march.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Glentrasna](../src/folk/glentrasna.ly.tera) | Batch 26 (400) | M, S, B, E | Ties: 3, 15, 18, 21 |
| [Glitrende hav](../src/folk/glitrende_hav.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Gloomy Winter](../src/folk/gloomy_winter.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Gloria, Gloria, Aleluya](../src/gospel/gloria_gloria_aleluya.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Glory](../src/folk/glory.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Glória](../src/gospel/gloria.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 32, 33, 40, 45, 49, 57; No chords |
| [Glücklich](../src/pop/glucklich.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Gneevgullia](../src/folk/gneevgullia.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Go Away, Little Girl](../src/pop/go_away_little_girl.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 2 |
| [Go to the Devil and Shake Yourself](../src/folk/go_to_the_devil_and_shake_yourself.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Go West](../src/pop/go_west.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Goat On The Green](../src/folk/goat_on_the_green.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [God Bless America](../src/openbook/g/god_bless_america.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [God Is Good All The Time](../src/gospel/god_is_good_all_the_time.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 14, 15, 16, 33, 37, 57, 59, 99, 102 |
| [God of Our Fathers](../src/gospel/god_of_our_fathers.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [God On The Mountain](../src/gospel/god_on_the_mountain.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 30, 62, 70 |
| [God Only Knows](../src/rockbook/beach_boys/god_only_knows.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 16, "Play through A then to Coda" at 35, coda at 36 |
| [God Put a Smile Upon Your Face](../src/rockbook/coldplay/god_put_a_smile_upon_your_face.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 107, 111, 115; Notice; Index; Ties: 9; Endings: malformed repeat/ending markup flattened |
| [God Rest Ye Merry, Gentlemen](../src/christmas/god_rest_ye_merry_gentlemen.ly.tera) | Initial 328 | M, S, B | - |
| [God Save The King](../src/folk/god_save_the_king.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Godly Men](../src/gospel/godly_men.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Going Down South](../src/folk/going_down_south.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Going Home](../src/rockbook/mark_knopfler/going_home.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Going My Way](../src/openbook/g/going_my_way.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Going To The Well For Water](../src/folk/going_to_the_well_for_water.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Gold And Silver Waltz](../src/classical/gold_and_silver_waltz.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Golden Earrings](../src/openbook/g/golden_earrings.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Golden Slippers](../src/folk/golden_slippers.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Golden Wedding](../src/openbook/g/golden_wedding.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Goldfinger](../src/pop/goldfinger.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 1, 3; Notice; Index; Endings: 35 |
| [Golliwog's Cakewalk](../src/openbook/g/golliwog_s_cakewalk.ly.tera) | Initial 328 | M, S, B | - |
| [Gone](../src/country/gone.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 10, 22, 29, 30, 42, 50; Notice; Index |
| [Gonna Build A Mountain](../src/openbook/g/gonna_build_a_mountain.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Gonna Fly Now](../src/pop/gonna_fly_now.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Good Christian Men, Rejoice](../src/christmas/good_christian_men_rejoice.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Good Golly, Miss Molly](../src/rockbook/little_richard/good_golly_miss_molly.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 30 |
| [Good King Wenceslas](../src/christmas/good_king_wenceslas.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Good Luck Charm](../src/rockbook/elvis_presley/good_luck_charm.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Good morning](../src/openbook/g/good_morning.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Good Morning Heartache](../src/openbook/g/good_morning_heartache.ly.tera) | Initial 328 | M, S, B | Spacing: 8 |
| [Good Morning To Your Nightcap](../src/folk/good_morning_to_your_nightcap.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Good Night](../src/pop/good_night.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Good Night and Joy be with you](../src/folk/good_night_and_joy_be_with_you.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 16; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Good Riddance (Time of Your Life)](../src/rockbook/green_day/good_riddance_time_of_your_life.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 1, 2, 3, 4, 9 |
| [Good Vibrations](../src/rockbook/beach_boys/good_vibrations.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 31, forward repeat assumed at 1 |
| [Goodbye](../src/openbook/g/goodbye.ly.tera) | Initial 328 | M, S, B | Spacing: 18; Notice |
| [Goodbye Cruel World](../src/pop/goodbye_cruel_world.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Goodbye Girls I'm Going To Boston](../src/folk/goodbye_girls_im_going_to_boston.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Goodbye World, Goodbye](../src/gospel/goodbye_world_goodbye.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Goodbye, Hawaii](../src/folk/goodbye_hawaii.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Goodbye, Yellow Brick Road](../src/rockbook/elton_john/goodbye_yellow_brick_road.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Goodnight My Love](../src/openbook/g/goodnight_my_love.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Goodnight Sweetheart](../src/openbook/g/goodnight_sweetheart.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Goodnight, Irene](../src/folk/goodnight_irene.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 15; Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Goodtime Charlie's Got The Blues](../src/pop/goodtime_charlies_got_the_blues.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Goody Goody](../src/openbook/g/goody_goody.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Gorman's](../src/folk/gormans.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Gort Na Mona](../src/folk/gort_na_mona.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Gospel John](../src/openbook/g/gospel_john.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Graduation Day](../src/pop/graduation_day.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Gran Torino](../src/pop/gran_torino.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 15, 28; Route: "2nd Time to coda" at 12, "CODA" at 28; Endings: forward repeat assumed at 23 |
| [Granada](../src/openbook/g/granada.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 81, 82, 83; Notice; Index |
| [Grand Old Duke of York](../src/folk/grand_old_duke_of_york.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Grandfather's Clock](../src/folk/grandfathers_clock.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Grandfather's Pet](../src/folk/grandfathers_pet.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Grandma Got Run Over By A Reindeer](../src/christmas/grandma_got_run_over_by_a_reindeer.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Grandpa's](../src/folk/grandpas.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Granny In The Corner](../src/folk/granny_in_the_corner.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Grant Lamb's](../src/folk/grant_lambs.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Grass Is Greener](../src/pop/grass_is_greener.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Grateful](../src/pop/grateful.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Great Balls of Fire](../src/rockbook/jerry_lee_lewis/great_balls_of_fire.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 11 |
| [Great Day](../src/openbook/g/great_day.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Great Is Thy Faithfulness](../src/gospel/great_is_thy_faithfulness.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Green Eyes](../src/openbook/g/green_eyes.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 24, 32; Notice; Page |
| [Green Fields](../src/folk/green_fields.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 1, "To Coda" at 11, "D.S. al Coda" at 21, coda at 22 |
| [Green Fields Of Canada](../src/folk/green_fields_of_canada.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Green Grow the Rushes](../src/folk/green_grow_the_rushes.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Green Meadow](../src/folk/green_meadow.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Green Mountain Petronella](../src/folk/green_mountain_petronella.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Green Onions](../src/rockbook/booker_t_and_the_mgs/green_onions.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Green River](../src/rockbook/creedence_clearwater_revival/green_river.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Green, Green](../src/folk/green_green.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 17, forward repeat assumed at 18 |
| [Green, Green Grass Of Home](../src/country/green_green_grass_of_home.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Greenback Dollar](../src/folk/greenback_dollar.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Greenholm](../src/folk/greenholm.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Gregory is Here](../src/openbook/g/gregory_is_here.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 23 |
| [Grind Hans Jässpôdspolska](../src/folk/grind_hans_jasspodspolska.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Groove Merchant](../src/openbook/g/groove_merchant.ly.tera) | Initial 328 | M, S, B | Notice |
| [Guaguanco](../src/openbook/g/guaguanco.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Guantanamera](../src/openbook/g/guantanamera.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 21; Notice; Page; Route: to coda at 7, coda at 21 |
| [Guardian Angel](../src/openbook/g/guardian_angel.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 28; Route: "Fine" at 27 |
| [Guess I'll Hang My Tears Out To Dry](../src/openbook/g/guess_ill_hang_my_tears_out_to_dry.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 4, 12, 28; Notice; Page |
| [Gurty's Frolics](../src/folk/gurtys_frolics.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Guter Mond, Du Gehst So Stille](../src/folk/guter_mond_du_gehst_so_stille.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Guys And Dolls](../src/openbook/g/guys_and_dolls.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 24, 34; Notice; Page |
| [Gyertek, Fiúk, Menjünk A Kocsmába](../src/folk/gyertek_fiuk_menjunk_a_kocsmaba.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Gyertyaláng](../src/gospel/gyertyalang.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Gypsy In My Soul](../src/openbook/g/gypsy_in_my_soul.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Gypsy Love Song](../src/openbook/g/gypsy_love_song.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Gypsy Princess](../src/folk/gypsy_princess.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Gyre And Gimble](../src/folk/gyre_and_gimble.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Gyönyörű Vagy, Én Uram](../src/gospel/gyonyoru_vagy_en_uram.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Győri kanász a dombon](../src/folk/gyori_kanasz_a_dombon.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Gábor Áron rézágyúja](../src/folk/gabor_aron_rezagyuja.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1; No chords |
| [Gärdebylåten](../src/folk/gardebylaten.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Ha Ennekem](../src/folk/ha_ennekem.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Ha felmegyek a budai nagy hegyre](../src/folk/ha_felmegyek_a_budai_nagy_hegyre.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 2, "D.C. al Fine" at 6; No chords |
| [Ha Majd A Nyarunknak Vége](../src/folk/ha_majd_a_nyarunknak_vege.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Ha Én Rózsa Volnék](../src/folk/ha_en_rozsa_volnek.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Habanera](../src/classical/habanera.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Had It Not Been](../src/gospel/had_it_not_been.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 20, 23, 27, 28, 30, 53, 56, 60, 61, 63 |
| [Hadnagyuram](../src/folk/hadnagyuram.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 6, "D.C. al Fine" at 20 |
| [Haere Mai](../src/folk/haere_mai.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Hail, Holy Queen](../src/gospel/hail_holy_queen.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: segno at 43, "To Coda" at 60, "D.S. al Coda" at 77, coda at 78 |
| [Hajlékomba](../src/gospel/hajlekomba.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Half A Person](../src/rockbook/smiths/half_a_person.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 9, 30, 38, 41; Route: "TO CODA" at 27, "CODA" at 40 |
| [Half As Much](../src/country/half_as_much.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Hallelujah](../src/rockbook/leonard_cohen/hallelujah.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Hallelujah Chorus](../src/classical/hallelujah_chorus.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 21, 24, 27, 62; Notice; Index |
| [Hallelujah, I'm a Bum](../src/folk/hallelujah_im_a_bum.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Hallelujah, Praise The Lamb](../src/gospel/hallelujah_praise_the_lamb.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Halljátok, Cigányok](../src/folk/halljatok_ciganyok.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 3, "D.C. al Fine" at 9 |
| [Hamish The Carpenter](../src/folk/hamish_the_carpenter.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Hampton Bays](../src/openbook/h/hampton_bays.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "D.C. al Fine" at 36; Endings: forward repeat assumed at 5 |
| [Hand Me Down The Tackle](../src/folk/hand_me_down_the_tackle.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Hands Across The Table](../src/openbook/h/hands_across_the_table.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Handsome Sally](../src/folk/handsome_sally.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Handy Man](../src/pop/handy_man.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 61, 63, 65, 67, 69; Notice; Index |
| [Hangman's](../src/folk/hangmans.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Hanschen Klein](../src/folk/hanschen_klein.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Happiness Is A Thing Called Joe](../src/openbook/h/happiness_is_a_thing_called_joe.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 17; Notice; Page |
| [Happy Birthday To You](../src/folk/happy_birthday_to_you.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Happy Christmas, Little Friend](../src/christmas/happy_christmas_little_friend.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 37 |
| [Happy Days](../src/pop/happy_days.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 18, "D.C. al Coda" at 26, coda at 27 |
| [Happy Days Are Here Again](../src/openbook/h/happy_days_are_here_again.ly.tera) | Initial 328 | M, S, B | Route: segno at 3, Fine at 19 |
| [Happy Heart](../src/pop/happy_heart.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Happy Holiday](../src/christmas/happy_holiday.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Happy Meeting](../src/folk/happy_meeting.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Happy To Meet, Sorry To Part](../src/folk/happy_to_meet_sorry_to_part.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Happy Together](../src/rockbook/turtles/happy_together.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Happy Trails](../src/country/happy_trails.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Happy Xmas (War Is Over)](../src/christmas/happy_xmas_war_is_over.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Haragszik Az Edesanyam](../src/folk/haragszik_az_edesanyam.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Harbor Lights](../src/openbook/h/harbor_lights.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Hard Candy Christmas](../src/christmas/hard_candy_christmas.ly.tera) | Batch 11 (200) | M, S, B, E | Spacing: 71; Notice; Index |
| [Hard Times Come Again No More](../src/folk/hard_times_come_again_no_more.ly.tera) | Initial 328 | M, S, B | - |
| [Hardiman The Fiddler](../src/folk/hardiman_the_fiddler.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Hark the Herald Angels Sing](../src/christmas/hark_the_herald_angels_sing.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Harmonica](../src/folk/harmonica.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Harmonica Tijd](../src/folk/harmonica_tijd.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 5, segno at 38, "D.S. al Fine" at 58 |
| [Harper Valley P.T.A.](../src/country/harper_valley_p_t_a.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Harper's Frolick](../src/folk/harpers_frolick.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Harris Dance](../src/folk/harris_dance.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Harsog A Trombita](../src/folk/harsog_a_trombita.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Harvest Home](../src/folk/harvest_home.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Harvest Storm](../src/folk/harvest_storm.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Hasta Mañana](../src/pop/hasta_manana.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Haste To The Wedding](../src/folk/haste_to_the_wedding.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Haunted Ballroom](../src/openbook/h/haunted_ballroom.ly.tera) | Initial 328 | M, S, B | Notice; Route: Fine at 8, D.C. at 24 |
| [Hava Nagilah](../src/openbook/h/hava_nagilah.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: "Fine" at 8, "D.C. al Fine" at 32; Ties: 3 |
| [Have A Drink With Me](../src/folk/have_a_drink_with_me.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Have A Good Time](../src/country/have_a_good_time.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Endings: 35 |
| [Have You Ever Been Lonely](../src/openbook/h/have_you_ever_been_lonely.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 12, 16, 24, 32, 34; Notice; Page; Endings: 32 |
| [Have You Ever Seen the Rain?](../src/rockbook/creedence_clearwater_revival/have_you_ever_seen_the_rain.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Have You Heard](../src/openbook/h/have_you_heard.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Have You Looked Into Your Heart](../src/pop/have_you_looked_into_your_heart.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Have Yourself A Merry Little Christmas](../src/openbook/h/have_yourself_a_merry_little_christmas.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Hawaii Five-O](../src/pop/hawaii_five_o.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Hawaiian Hospitality](../src/folk/hawaiian_hospitality.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Hawaiian War Chant](../src/folk/hawaiian_war_chant.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: segno at 25 |
| [Hawk's Hornpipe](../src/folk/hawks_hornpipe.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: empty final ending after 9, empty final ending after 19 |
| [Hayat Bayram Olsa](../src/pop/hayat_bayram_olsa.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 2, segno at 28; Endings: 23; No chords |
| [Haymaker's Jig](../src/folk/haymakers_jig.ly.tera) | Batch 22 (400) | M, S, B, E | Ties: 1, 10; Endings: forward repeat assumed at 2 |
| [He](../src/gospel/he.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [He Hideth My Soul](../src/gospel/he_hideth_my_soul.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [He Is Here](../src/gospel/he_is_here.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [He Lives](../src/gospel/he_lives.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 26; Notice; Index |
| [He Paid A Debt](../src/gospel/he_paid_a_debt.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 8, 24 |
| [He Stopped Loving Her Today](../src/country/he_stopped_loving_her_today.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 19, "Fine" at 26, "D.S. al Fine" at 34; Endings: forward repeat assumed at 1 |
| [He Was There All The Time](../src/gospel/he_was_there_all_the_time.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [He Was Too Good To Me](../src/openbook/h/he_was_too_good_to_me.ly.tera) | Initial 328 | M, S, B | Spacing: 6, 16, 20, 23, 25, 27, 32, 36, 39, 40, 45; Notice |
| [He Wears A Pair Of Silver Wings](../src/openbook/h/he_wears_a_pair_of_silver_wings.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [He'll Have To Go](../src/country/hell_have_to_go.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [He's A Pirate](../src/pop/hes_a_pirate.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [He's A Tramp](../src/openbook/h/hes_a_tramp.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 6; Notice; Index |
| [He's Got The Whole World In His Hands](../src/gospel/hes_got_the_whole_world_in_his_hands.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Health To The Ladies](../src/folk/health_to_the_ladies.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Heart Beat Tango](../src/pop/heart_beat_tango.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Heart Of Glass](../src/rockbook/blondie/heart_of_glass.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 1, 6, 15, 26, 28, 29, 31; Endings: forward repeat assumed at 10, forward repeat assumed at 18 |
| [Heart of Gold](../src/rockbook/neil_young/heart_of_gold.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 22, 44; Notice; Index |
| [Heartaches](../src/openbook/h/heartaches.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Heartaches By The Number](../src/country/heartaches_by_the_number.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Heartbeats](../src/pop/heartbeats.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Heartbreak Hotel](../src/rockbook/elvis_presley/heartbreak_hotel.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Heat Wave](../src/openbook/h/heat_wave.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Heatwave](../src/pop/heatwave.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Heaven And Eden](../src/pop/heaven_and_eden.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Heaven Came Down](../src/gospel/heaven_came_down.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Heaven Can Wait](../src/openbook/h/heaven_can_wait.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 7, 15, 16, 20, 24, 32, 33; Notice; Index; Endings: 31 |
| [Heaven Sent](../src/rockbook/heather_nova/heaven_sent.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 30, coda at 45, "D.S. al Coda" at 66, "Coda" at 67 |
| [Heaven's Child](../src/gospel/heavens_child.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 53, 56, 59 |
| [Heb je even voor mij](../src/pop/heb_je_even_voor_mij.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 56, 106 |
| [Hector The Hero](../src/folk/hector_the_hero.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Heights of Alma](../src/folk/heights_of_alma.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Hej, Rozmaring, Rozmaring](../src/folk/hej_rozmaring_rozmaring.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Hej, Vargáné Káposztát Főz](../src/folk/hej_vargane_kaposztat_foz.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Helena Polka](../src/openbook/h/helena_polka.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Hell Broke Loose In Georgia](../src/folk/hell_broke_loose_in_georgia.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Hello Again](../src/pop/hello_again.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Hello Good Morning](../src/pop/hello_good_morning.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Hello Mary Lou](../src/country/hello_mary_lou.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Hello! Ma Baby](../src/openbook/h/hello_ma_baby.ly.tera) | Initial 328 | M, S, B | - |
| [Hello, Goodbye](../src/rockbook/beatles/hello_goodbye.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Hello, Hello, Who's Your Lady Friend?](../src/openbook/h/hello_hello_whos_your_lady_friend.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Hello, Walls](../src/country/hello_walls.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Help Me Make It Through The Night](../src/country/help_me_make_it_through_the_night.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 17, "D.S. al Coda" at 35, coda at 36 |
| [Help Yourself](../src/pop/help_yourself.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 21, "D.S. al Fine" at 60, "Fine" at 61 |
| [Help!](../src/rockbook/beatles/help.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 38; Endings: empty final ending after 40, 39 |
| [Helvic Head](../src/folk/helvic_head.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Hemels Blauw](../src/pop/hemels_blauw.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 9, coda at 16, segno at 48, coda at 49 |
| [Hen Ferchetan](../src/folk/hen_ferchetan.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Henchey's Delight](../src/folk/hencheys_delight.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Henry McDermott Roe](../src/folk/henry_mcdermott_roe.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 18; No chords |
| [Her Golden Hair Was Curling Down](../src/folk/her_golden_hair_was_curling_down.ly.tera) | Batch 26 (400) | M, S, B, E | Ties: 18; No chords |
| [Her Mantle So Green](../src/folk/her_mantle_so_green.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Here Comes Santa Claus](../src/christmas/here_comes_santa_claus.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Here Comes The Sun](../src/rockbook/beatles/here_comes_the_sun.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Here I Am, Lord](../src/gospel/here_i_am_lord.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 37; Endings: malformed repeat/ending markup flattened |
| [Here In My Arms](../src/openbook/h/here_in_my_arms.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Here In My Heart](../src/pop/here_in_my_heart.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Here Is Love](../src/gospel/here_is_love.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Here Lies Love](../src/openbook/h/here_lies_love.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Here There and Everywhere](../src/rockbook/beatles/here_there_and_everywhere.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 4, 6, 19; Notice; Page |
| [Here We Come A-Wassailing](../src/christmas/here_we_come_a_wassailing.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Here Without You](../src/rockbook/three_doors_down/here_without_you.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Here You Come Again](../src/pop/here_you_come_again.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "D.C. al Coda" at 27, coda at 28 |
| [Hernando's Hideaway](../src/openbook/h/hernandos_hideaway.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Hero](../src/pop/hero.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 12, coda at 19, "To Coda" at 19, segno at 31, coda at 31, "D.s." at 31, "al Coda" at 31, coda at 32 |
| [Het Dondert En Het Bliksemt](../src/pop/het_dondert_en_het_bliksemt.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Het Kleine Café Aan De Haven](../src/pop/het_kleine_cafe_aan_de_haven.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Het Kleine Paradijs](../src/folk/het_kleine_paradijs.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 19, segno at 41 |
| [Het Leven Is Goed In 't Brabantse Land](../src/folk/het_leven_is_goed_in_t_brabantse_land.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 6, coda at 35, "D.S. al Coda" at 37, coda at 38, "Fine" at 39 |
| [Hexham Quadrille](../src/folk/hexham_quadrille.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10, forward repeat assumed at 19 |
| [Hexham Races](../src/folk/hexham_races.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Hey Baby](../src/pop/hey_baby.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 9; Notice; Index; Endings: forward repeat assumed at 1; Ties: 26 |
| [Hey Good Lookin'](../src/country/hey_good_lookin.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Hey Jude](../src/rockbook/beatles/hey_jude.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 7, "D.S. al Coda" at 29, coda at 30 |
| [Hey Little Hen](../src/openbook/h/hey_little_hen.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Hey there](../src/openbook/h/hey_there.ly.tera) | Initial 328 | M, S, B | Route: to coda at 5, coda at 17 |
| [Hey There Delilah](../src/rockbook/plain_white_ts/hey_there_delilah.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Ties: 21, 25 |
| [Hey You The Bluest](../src/openbook/h/hey_you_the_bluest.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 2, 4, 6, 8, 10, 11, 21, 22, 23, 25, 26, 29, 31, 33, 35, 37, 38, 40; Notice; Index; Route: "Fine" at 39; Endings: 12 |
| [Hey, Jealous Lover](../src/openbook/h/hey_jealous_lover.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 8, 16, 36; Notice; Index |
| [Hey, Look Me Over](../src/openbook/h/hey_look_me_over.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Hey, Mr. Banjo](../src/country/hey_mr_banjo.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Hey, Soul Sister](../src/pop/hey_soul_sister.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Hi-Heel Sneakers](../src/pop/hi_heel_sneakers.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Hi-Jig-A-Jig](../src/pop/hi_jig_a_jig.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Hi-Lili Hi-Lo](../src/openbook/h/hi_lili_hi_lo.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Hi-There](../src/folk/hi_there.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Hickey's](../src/folk/hickeys.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Hidegen Fújnak A Szelek](../src/folk/hidegen_fujnak_a_szelek.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [High Caul Cap](../src/folk/high_caul_cap.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [High Hopes](../src/openbook/h/high_hopes.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 12 |
| [High Noon](../src/openbook/h/high_noon.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Highland Boat Song](../src/folk/highland_boat_song.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Highland Cathedral](../src/folk/highland_cathedral.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: repeat end assumed at 33 |
| [Highland Cradle Song](../src/folk/highland_cradle_song.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Highland Mary](../src/folk/highland_mary.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Highland Whisky](../src/folk/highland_whisky.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Highway To Kilkenny](../src/folk/highway_to_kilkenny.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 6; No chords |
| [Hij Was Een Smokkelaar](../src/folk/hij_was_een_smokkelaar.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 9, "Fine" at 40, "D.S. al Fine" at 72 |
| [Hillside In Scotland](../src/folk/hillside_in_scotland.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Himnusz](../src/folk/himnusz.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Hindustan](../src/openbook/h/hindustan.ly.tera) | Initial 328 | M, S, B | - |
| [His Life for Mine](../src/gospel/his_life_for_mine.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 28, 30, 33, 34, 50, 54, 60, 61, 65, 68, 75, 98, 105 |
| [Hit The Road Jack](../src/pop/hit_the_road_jack.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Hit The Road To Dreamland](../src/openbook/h/hit_the_road_to_dreamland.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 26; Notice; Index; Endings: empty final ending after 8 |
| [Hjärtats Saga](../src/folk/hjartats_saga.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Ho Ro My Nut Brown Maiden](../src/folk/ho_ro_my_nut_brown_maiden.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Hobo's Lullaby](../src/folk/hobos_lullaby.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Hoedje Van Papier](../src/folk/hoedje_van_papier.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Hogmany Jig](../src/folk/hogmany_jig.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Hogy Ne Sírjon Az Az Anya](../src/folk/hogy_ne_sirjon_az_az_anya.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Hogyha Nékem Sok Pénzem Lesz](../src/folk/hogyha_nekem_sok_penzem_lesz.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1 |
| [Hokey Pokey](../src/openbook/h/hokey_pokey.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Hoki Mai](../src/folk/hoki_mai.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Hold Me](../src/openbook/h/hold_me.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Hold Me, Thrill Me, Kiss Me](../src/pop/hold_me_thrill_me_kiss_me.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Hold My Hand](../src/pop/hold_my_hand.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Hold the Line](../src/rockbook/toto/hold_the_line.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Hold The Reins](../src/folk/hold_the_reins.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Hole in the Wall](../src/folk/hole_in_the_wall.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Holiday For Strings](../src/pop/holiday_for_strings.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Holy Day](../src/pop/holy_day.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 7, segno at 27, "To Coda" at 39, "D.S. al Coda" at 45, coda at 46, "D.C. al Fine" at 48 |
| [Holy God, We Praise Thy Name](../src/gospel/holy_god_we_praise_thy_name.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Holy Ground](../src/gospel/holy_ground.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 1, 7, 15, 17, 21, 24, 25, 29, 31, 34, 38, 48, 50, 54, 57, 58, 62, 64, 66, 68; No chords |
| [Holy Spirit, Thou Art Welcome](../src/gospel/holy_spirit_thou_art_welcome.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 15, 31, 47, 63 |
| [Holy, Holy, Holy, Lord God Almighty](../src/gospel/holy_holy_holy_lord_god_almighty.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Home](../src/openbook/h/home.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 1, 2, 3, 4, 30, 31, 32; Notice; Page; Route: segno at 13, to coda at 21, D.S. at 33, coda at 34 |
| [Home Among the Gum Trees](../src/folk/home_among_the_gum_trees.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "TO CODA" at 20, "CODA" at 29; Endings: malformed repeat/ending markup flattened |
| [Home For The Holidays](../src/christmas/home_for_the_holidays.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 36; Notice; Index; Route: segno at 2, "To Coda" at 13, "To Coda" at 14, "D.S. al Coda" at 33, coda at 34; Endings: 15 |
| [Home From The Sea](../src/folk/home_from_the_sea.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Home On The Range](../src/folk/home_on_the_range.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Home, Sweet Home](../src/folk/home_sweet_home.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "D.C. al Fine" at 25, "Fine" at 26 |
| [Hometown](../src/openbook/h/hometown.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Homeward Bound](../src/pop/homeward_bound.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Hommage à Edmond Parizeau](../src/folk/hommage_a_edmond_parizeau.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Homokóra](../src/pop/homokora.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1 |
| [Honesty](../src/rockbook/billy_joel/honesty.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "D.S. al Coda" at 29 |
| [Honey](../src/openbook/h/honey.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 14; Notice; Page |
| [Honey Creek Cruise](../src/openbook/h/honey_creek_cruise.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 2, 25, 26; Notice; Index; Endings: 23 |
| [Honey Harbour](../src/folk/honey_harbour.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Honey Pie](../src/rockbook/beatles/honey_pie.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 25, "To Coda" at 38, "D.S. al Coda" at 52, coda at 53; Endings: 19 |
| [Honey, Honey](../src/pop/honey_honey.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Honky Tonk](../src/openbook/h/honky_tonk.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Honvéd Banda](../src/folk/honved_banda.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Hoor De Wind Waait Door De Bomen](../src/christmas/hoor_de_wind_waait_door_de_bomen.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Hopwas Hornpipe](../src/folk/hopwas_hornpipe.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Horse's Bransle](../src/folk/horses_bransle.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Hosanna, Loud Hosanna](../src/gospel/hosanna_loud_hosanna.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Hosszú Fekete Haj](../src/folk/hosszu_fekete_haj.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Hot Air Balloon](../src/pop/hot_air_balloon.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Hot Diggity](../src/pop/hot_diggity.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: "After last refrain To Coda" at 12, coda at 33 |
| [Hot N Cold](../src/pop/hot_n_cold.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Hot Punch](../src/folk/hot_punch.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Hound Dog](../src/rockbook/elvis_presley/hound_dog.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [House Of Blue Lights](../src/openbook/h/house_of_blue_lights.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [House of Gold](../src/country/house_of_gold.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 6, 27, 75 |
| [House of Jade](../src/openbook/h/house_of_jade.ly.tera) | Initial 328 | M, S, B | Notice |
| [How About You](../src/openbook/h/how_about_you.ly.tera) | Initial 328 | M, S, B | Notice; Endings: 50 |
| [How Am I To Know](../src/openbook/h/how_am_i_to_know.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [How Are Things in Glocca Morra?](../src/openbook/h/how_are_things_in_glocca_morra.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 2, 4, 8, 10, 12, 19; Notice; Page |
| [How Beautiful](../src/gospel/how_beautiful.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 11, 15, 16, 19, 21, 23, 24, 28, 32, 43, 47, 48, 51, 53, 55, 56, 60, 64, 74, 78, 80, 82, 94, 98, 99, 102, 104, 106, 107, 111, 115, 128, 131, 134, 138, 139, 142, 146, 147, 151, 155 |
| [How Can I Keep From Singing](../src/gospel/how_can_i_keep_from_singing.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [How Can You Buy Killarney](../src/folk/how_can_you_buy_killarney.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [How Can You Mend A Broken Heart](../src/pop/how_can_you_mend_a_broken_heart.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 25 |
| [How Come You Do Me Like You Do?](../src/openbook/h/how_come_you_do_me_like_you_do.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [How Could You Believe Me When I Said I Love You?](../src/openbook/h/how_could_you_believe_me_when_i_said_i_love_you.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 5, "Fine" at 61, "D.S. al Fine" at 81; Endings: malformed repeat/ending markup flattened |
| [How Deep Is Your Love](../src/pop/how_deep_is_your_love.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [How Do You Keep The Music Playing](../src/openbook/h/how_do_you_keep_the_music_playing.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 16; Notice; Page |
| [How Firm A Foundation](../src/gospel/how_firm_a_foundation.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [How Great Is Our God](../src/gospel/how_great_is_our_god.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [How Great Thou Art](../src/gospel/how_great_thou_art.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [How Green Was My Valley](../src/openbook/h/how_green_was_my_valley.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 8; Ties: 26 |
| [How Long Has This Been Going On?](../src/openbook/h/how_long_has_this_been_going_on.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 10, 14, 18 |
| [How Many Hearts Have You Broken](../src/openbook/h/how_many_hearts_have_you_broken.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [How Much Is That Doggie In The Window?](../src/pop/how_much_is_that_doggie_in_the_window.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [How My Heart Sings](../src/openbook/h/how_my_heart_sings.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: segno at 2, "To Coda" at 9, "D.S. al Coda" at 25, coda at 26 |
| [How Near Is Love](../src/pop/how_near_is_love.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [How Old Am I?](../src/openbook/h/how_old_am_i.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: empty final ending after 9 |
| [How Soon](../src/openbook/h/how_soon.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [How Soon Is Now?](../src/rockbook/smiths/how_soon_is_now.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Ties: 25 |
| [How To Handle A Woman](../src/openbook/h/how_to_handle_a_woman.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [How to Save a Life](../src/rockbook/the_fray/how_to_save_a_life.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 4, 62, 79 |
| [How You Gonna Keep 'Em Down On The Farm?](../src/openbook/h/how_you_gonna_keep_em_down_on_the_farm.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Hudie Gallagher's March](../src/folk/hudie_gallaghers_march.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Hugh Gillespie's](../src/folk/hugh_gillespies.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Hugh's Happy](../src/folk/hughs_happy.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Hughie Travers'](../src/folk/hughie_travers.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Huguette Waltz](../src/openbook/h/huguette_waltz.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Huilen Is Voor Jou Te Laat](../src/pop/huilen_is_voor_jou_te_laat.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 6, "Fine" at 21, segno at 37 |
| [Huish The Cat](../src/folk/huish_the_cat.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Hull's Victory](../src/folk/hulls_victory.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Hullichan Jig](../src/folk/hullichan_jig.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Humber Jumber (The Frisky)](../src/folk/humber_jumber_the_frisky.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Humoresque](../src/classical/humoresque.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Humours of California](../src/folk/humours_of_california.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Hundred Pipers](../src/folk/hundred_pipers.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Hungarian Dance No. 5](../src/classical/hungarian_dance_no_5.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Hungarian Rhapsody No. 2](../src/classical/hungarian_rhapsody_no_2.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 80, 98 |
| [Hungry Heart](../src/rockbook/bruce_springsteen/hungry_heart.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Hunt The Squirrel](../src/folk/hunt_the_squirrel.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Hunting The Hare](../src/folk/hunting_the_hare.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Huntsman's Chorus](../src/folk/huntsmans_chorus.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Hurricane Season](../src/openbook/h/hurricane_season.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 5, coda at 7, "D.S. al Coda" at 14, coda at 15; No chords |
| [Hurry Home](../src/folk/hurry_home.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 10, "To Coda" at 24, coda at 25, "D.S. al Coda" at 45, segno at 46, "CODA" at 46 |
| [Hurry The Jug](../src/folk/hurry_the_jug.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Hurt](../src/pop/hurt.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Hurt So Bad](../src/pop/hurt_so_bad.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Huszárgyerek, huszárgyerek](../src/folk/huszargyerek_huszargyerek.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Huszárnak Soroznak](../src/folk/huszarnak_soroznak.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Hymn To Freedom](../src/openbook/h/hymn_to_freedom.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 32; Notice; Index |
| [Hármat tojott a fekete kánya](../src/folk/harmat_tojott_a_fekete_kanya.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Házunk előtt, kedves édesanyám](../src/folk/hazunk_elott_kedves_edesanyam.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 7, "D.C. al Fine" at 13; Endings: forward repeat assumed at 1; No chords |
| [Hétre Ma Várom A Nemzetinél](../src/pop/hetre_ma_varom_a_nemzetinel.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 17, "Fine" at 24, "D.S. al Fine" at 40; Endings: forward repeat assumed at 1 |
| [I Ain't Gonna Give Nobody None Of My Jelly Roll](../src/openbook/i/i_aint_gonna_give_nobody_none_of_my_jelly_roll.ly.tera) | Initial 328 | M, S, B | - |
| [I Ain't Got Nobody](../src/openbook/i/i_aint_got_nobody.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 23, 24, 31, 47, 49; Notice; Page |
| [I Ain't Got Nothin' But The Blues](../src/openbook/i/i_aint_got_nothin_but_the_blues.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 16, 34; Notice; Page |
| [I Ain't Marching Anymore](../src/folk/i_aint_marching_anymore.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 3, 11, 13, 31; Route: "Coda" at 53 |
| [I Almost Lost My Mind](../src/pop/i_almost_lost_my_mind.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [I Always Get Lucky With You](../src/country/i_always_get_lucky_with_you.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [I Am A Rock](../src/pop/i_am_a_rock.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I Am Woman](../src/pop/i_am_woman.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 20 |
| [I Am... I Said](../src/pop/i_am_i_said.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I Apologise](../src/openbook/i/i_apologise.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I Apologize](../src/openbook/i/i_apologize.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 1, 9, 25; Notice; Index |
| [I Believe](../src/openbook/i/i_believe.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [I Believe I Can Fly](../src/pop/i_believe_i_can_fly.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [I Believe In A Hill Called Mount Calvary](../src/gospel/i_believe_in_a_hill_called_mount_calvary.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [I Belong To Glasgow](../src/openbook/i/i_belong_to_glasgow.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [I Bowed On My Knees And Cried Holy](../src/gospel/i_bowed_on_my_knees_and_cried_holy.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Ties: 114 |
| [I Broke My Arm To Meet You](../src/pop/i_broke_my_arm_to_meet_you.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 15, 25, 26, 29, 30, 40, 55, 56, 59, 60; Endings: forward repeat assumed at 1 |
| [I Buried My Wife And Danced On Her Grave](../src/folk/i_buried_my_wife_and_danced_on_her_grave.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [I Cain't Say No](../src/pop/i_caint_say_no.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 23, "Fine" at 79, "D.S. al Fine" at 97; Endings: malformed repeat/ending markup flattened |
| [I Came, I Saw, I Conga'd](../src/openbook/i/i_came_i_saw_i_congad.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 8, 34 |
| [I Can Dream, Can't I?](../src/openbook/i/i_can_dream_cant_i.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [I Can Give You The Starlight](../src/openbook/i/i_can_give_you_the_starlight.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [I Can See Clearly Now](../src/pop/i_can_see_clearly_now.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 1, coda at 12, "D.S. al Coda" at 52, coda at 53 |
| [I Can Sing a Rainbow](../src/pop/i_can_sing_a_rainbow.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I Can't Begin To Tell You](../src/openbook/i/i_cant_begin_to_tell_you.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 9, 16, 32, 34; Notice; Index; Endings: 32; Ties: 35 |
| [I Can't Believe I'm Losing You](../src/openbook/i/i_cant_believe_im_losing_you.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 8, 16, 33; Notice; Index |
| [I Can't Believe That You're in Love with Me](../src/openbook/i/i_cant_believe_that_youre_in_love_with_me.ly.tera) | Initial 328 | M, S, B | - |
| [I Can't Explain It](../src/pop/i_cant_explain_it.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "FINE" at 35; Endings: malformed repeat/ending markup flattened |
| [I Can't Help It](../src/openbook/i/i_cant_help_it.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I Can't Make You Love Me](../src/pop/i_cant_make_you_love_me.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 32; Notice; Index; Route: segno at 20, "To Coda" at 32, "D.S. al Coda" at 45, coda at 46; Endings: malformed repeat/ending markup flattened |
| [I Can't Stand Up For Falling Down](../src/rockbook/elvis_costello/i_cant_stand_up_for_falling_down.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 7, 8, 11, 12, 13, 16, 19, 20, 23, 24, 27, 29, 30, 36, 38, 39, 40, 44, 46, 47; Endings: forward repeat assumed at 41 |
| [I Can't Stop Loving You](../src/openbook/i/i_cant_stop_loving_you.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 32 |
| [I Confess](../src/openbook/i/i_confess.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: 31 |
| [I Could Have Told You](../src/openbook/i/i_could_have_told_you.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 34; Notice; Index; Endings: 32 |
| [I Couldn't Sleep A Wink Last Night](../src/openbook/i/i_couldnt_sleep_a_wink_last_night.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I Didn't Know About You](../src/openbook/i/i_didnt_know_about_you.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 15, 16 |
| [I Do Like To Be Beside The Seaside](../src/openbook/i/i_do_like_to_be_beside_the_seaside.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [I Do, I Do, I Do, I Do, I Do](../src/pop/i_do_i_do_i_do_i_do_i_do.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [I Don't Care If The Sun Don't Shine](../src/openbook/i/i_dont_care_if_the_sun_dont_shine.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [I Don't Dream In Black And White](../src/pop/i_dont_dream_in_black_and_white.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 20, 25 |
| [I Don't Hurt Anymore](../src/country/i_dont_hurt_anymore.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I Don't Know How To Love Him](../src/openbook/i/i_dont_know_how_to_love_him.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Ties: 27 |
| [I Don't Mind If You Forget Me](../src/rockbook/morrissey/i_dont_mind_if_you_forget_me.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 5, 12 |
| [I Don't See Me In Your Eyes Anymore](../src/openbook/i/i_dont_see_me_in_your_eyes_anymore.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Don't Wanna Be A Loser](../src/pop/i_dont_wanna_be_a_loser.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 16, 30, 49, 55, 59; Route: "CODA" at 51; Endings: forward repeat assumed at 45 |
| [I Don't Wanna Play House](../src/country/i_dont_wanna_play_house.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 52 |
| [I Don't Want To Live On The Moon](../src/pop/i_dont_want_to_live_on_the_moon.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: 18 |
| [I Don't Want To Miss A Thing](../src/pop/i_dont_want_to_miss_a_thing.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "D.S. al Coda" at 34, coda at 35 |
| [I Don't Want To Walk Without You](../src/openbook/i/i_dont_want_to_walk_without_you.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 28; Notice; Index |
| [I Double Dare You](../src/openbook/i/i_double_dare_you.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I Dreamed A Dream](../src/openbook/i/i_dreamed_a_dream.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 5, 7, 9, 11, 13, 17, 23, 27, 29, 30, 32, 34, 36, 38, 41, 44, 46, 47, 48; Notice; Index |
| [I Dreamed I Searched Heaven For You](../src/gospel/i_dreamed_i_searched_heaven_for_you.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [I Fall To Pieces](../src/country/i_fall_to_pieces.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I Feel A Song Comin' On](../src/openbook/i/i_feel_a_song_comin_on.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 2, 15, 18, 30, 42; Notice; Index |
| [I Feel Pretty](../src/openbook/i/i_feel_pretty.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [I Feel The Blues](../src/openbook/i/i_feel_the_blues.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [I Find No Fault In Him](../src/gospel/i_find_no_fault_in_him.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I Found A Friend](../src/openbook/i/i_found_a_friend.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [I Found A Million Dollar Baby (in a Five and Ten Cent Store)](../src/openbook/i/i_found_a_million_dollar_baby_in_a_five_and_ten_cent_store.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I Get A Kick Out Of You](../src/openbook/i/i_get_a_kick_out_of_you.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 15, 20, 27, 52; Notice |
| [I Get Along Without You Very Well](../src/openbook/i/i_get_along_without_you_very_well.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I Get Ideas](../src/openbook/i/i_get_ideas.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Go Crazy](../src/pop/i_go_crazy.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [I Got A Right To Sing the Blues](../src/openbook/i/i_got_a_right_to_sing_the_blues.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [I Got A Wife](../src/pop/i_got_a_wife.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [I Got It Bad And That Ain't Good](../src/openbook/i/i_got_it_bad_and_that_aint_good.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 5, 24, 32; Notice; Page |
| [I Got the Sun in the Mornin'](../src/openbook/i/i_got_the_sun_in_the_mornin.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Ties: 1, 9, 10, 15, 16, 23 |
| [I Guess I'll Have To Change My Plan](../src/openbook/i/i_guess_ill_have_to_change_my_plan.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I Guess I'll Have To Dream The Rest](../src/openbook/i/i_guess_ill_have_to_dream_the_rest.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 22, 26, 40, 44; Notice; Index |
| [I Guess That's Why They Call It the Blues](../src/rockbook/elton_john/i_guess_thats_why_they_call_it_the_blues.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [I Ha'e A Wife O' Ma Ain](../src/folk/i_hae_a_wife_o_ma_ain.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [I Had The Craziest Dream](../src/openbook/i/i_had_the_craziest_dream.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 25; Notice; Page |
| [I Hadn't Anyone Till You](../src/openbook/i/i_hadnt_anyone_till_you.ly.tera) | Initial 328 | M, S, B | - |
| [I Hate This Part](../src/pop/i_hate_this_part.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 45 |
| [I Have A Bonnet Trimmed With Blue](../src/folk/i_have_a_bonnet_trimmed_with_blue.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [I Have A Dream](../src/pop/i_have_a_dream.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [I Have But One Heart](../src/openbook/i/i_have_but_one_heart.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 19; Notice; Index |
| [I Have Dreamed](../src/openbook/i/i_have_dreamed.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [I Have Forgiven Jesus](../src/rockbook/morrissey/i_have_forgiven_jesus.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [I Have No Money](../src/folk/i_have_no_money.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [I Have Two Yellow Goats](../src/folk/i_have_two_yellow_goats.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [I Hear A Dream](../src/openbook/i/i_hear_a_dream.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 13, 37; Notice; Index |
| [I Hear a Rhapsody](../src/openbook/i/i_hear_a_rhapsody.ly.tera) | Initial 328 | M, S, B | Spacing: 21 |
| [I Hear A Symphony](../src/pop/i_hear_a_symphony.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [I Hear Music](../src/openbook/i/i_hear_music.ly.tera) | Initial 328 | M, S, B | Notice |
| [I Heard The Bells On Christmas Day](../src/christmas/i_heard_the_bells_on_christmas_day.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [I Heard You Cried Last Night (And So Did I)](../src/openbook/i/i_heard_you_cried_last_night_and_so_did_i.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [I Honestly Love You](../src/pop/i_honestly_love_you.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 22, "D.C. al Coda" at 46, coda at 47; Endings: forward repeat assumed at 1 |
| [I Just Called To Say I Love You](../src/pop/i_just_called_to_say_i_love_you.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 19, 15 |
| [I Just Can't Wait to Be King](../src/pop/i_just_cant_wait_to_be_king.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 50, 52, 54, 56 |
| [I Just Don't Know If I Can](../src/pop/i_just_dont_know_if_i_can.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 5, 9, 11, 13, 15, 17, 19, 22, 23, 24, 25, 38, 39 |
| [I Just Fall In Love Again](../src/pop/i_just_fall_in_love_again.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [I Just Want To Make Love To You](../src/openbook/i/i_just_want_to_make_love_to_you.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [I Kissed A Girl](../src/pop/i_kissed_a_girl.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 11; Notice; Index; Route: "D.C. al Fine" at 21; Endings: forward repeat assumed at 13 |
| [I Knew I Loved You](../src/pop/i_knew_i_loved_you.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [I Know A Place](../src/pop/i_know_a_place.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [I Know Him So Well](../src/pop/i_know_him_so_well.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [I Know That You Know](../src/openbook/i/i_know_that_you_know.ly.tera) | Initial 328 | M, S, B | - |
| [I Know Very Well How I Got My Name](../src/rockbook/morrissey/i_know_very_well_how_i_got_my_name.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 15 |
| [I Know Where I'm Going](../src/folk/i_know_where_im_going.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 1, 3, 5, 9, 11, 13; Notice; Index |
| [I Know Why (and so do you)](../src/openbook/i/i_know_why_and_so_do_you.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I Left My Heart At The Stage Door Canteen](../src/openbook/i/i_left_my_heart_at_the_stage_door_canteen.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 15, 47, 49; Notice; Index |
| [I Liassat Kirschen Für Di Wachsn](../src/folk/i_liassat_kirschen_fur_di_wachsn.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 5, coda at 16, coda at 16, "D.S. al Coda" at 40, coda at 41, "Coda" at 41; Endings: 17 |
| [I Like Pie, I Like Cake](../src/openbook/i/i_like_pie_i_like_cake.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [I Like The Likes Of You](../src/openbook/i/i_like_the_likes_of_you.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [I Look To You](../src/pop/i_look_to_you.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 21, 22 |
| [I Looked East And I Looked West](../src/folk/i_looked_east_and_i_looked_west.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [I Love A Piano](../src/openbook/i/i_love_a_piano.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Love A Rainy Night](../src/country/i_love_a_rainy_night.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 12; Route: "D.S.alCoda" at 26, "Coda" at 27 |
| [I Love How You Love Me](../src/pop/i_love_how_you_love_me.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I Love You And Don't You Forget It](../src/openbook/i/i_love_you_and_dont_you_forget_it.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 30, "D.C. al Coda" at 66, "Coda" at 67 |
| [I Love You Because](../src/country/i_love_you_because.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 32 |
| [I Love You Best Of All](../src/openbook/i/i_love_you_best_of_all.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 15, 20, 32, 36, 48, 49; Notice; Index |
| [I Love You More And More Every Day](../src/country/i_love_you_more_and_more_every_day.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: 36 |
| [I Love You Truly](../src/openbook/i/i_love_you_truly.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [I Love You, Baby](../src/pop/i_love_you_baby.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 33 |
| [I Love You, Lord](../src/gospel/i_love_you_lord.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [I Married An Angel](../src/openbook/i/i_married_an_angel.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I may be wrong](../src/openbook/i/i_may_be_wrong.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I Melt With You](../src/rockbook/modern_english/i_melt_with_you.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 30, 40, 42 |
| [I Miss You So](../src/openbook/i/i_miss_you_so.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: 31 |
| [I Move On (Sintel's Song)](../src/pop/i_move_on_sintels_song.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 1, 2, 3, 4, 5, 6, 7, 26, 30; Notice; Index |
| [I Ne'er Shall Wean Her](../src/folk/i_neer_shall_wean_her.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [I Need You Now](../src/pop/i_need_you_now.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [I Never Has Seen Snow](../src/openbook/i/i_never_has_seen_snow.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 44, 45, 50, 51; Notice; Index; Ties: 9, 43 |
| [I Only Have Eyes For You](../src/openbook/i/i_only_have_eyes_for_you.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 8, 53; Notice |
| [I Only Want to Be with You](../src/pop/i_only_want_to_be_with_you.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [I Pretend](../src/pop/i_pretend.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [I Remember It Well](../src/openbook/i/i_remember_it_well.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: Fine at 32 |
| [I Remember You](../src/openbook/i/i_remember_you.ly.tera) | Initial 328 | M, S, B | Spacing: 23, 35, 36, 37, 38; Notice |
| [I Saw Her Standing There](../src/rockbook/beatles/i_saw_her_standing_there.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [I Saw Mommy Kissing Santa Claus](../src/christmas/i_saw_mommy_kissing_santa_claus.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I Saw Three Ships](../src/christmas/i_saw_three_ships.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I Say A Little Prayer](../src/openbook/i/i_say_a_little_prayer.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [I See The Moon](../src/openbook/i/i_see_the_moon.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [I Should Have Been Crucified](../src/gospel/i_should_have_been_crucified.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [I Started A Joke](../src/pop/i_started_a_joke.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 10, "D.C. al Coda" at 34; Endings: forward repeat assumed at 1 |
| [I Still Believe In You](../src/openbook/i/i_still_believe_in_you.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 8; Notice; Index; Endings: forward repeat assumed at 1, 32 |
| [I Surrender, Dear](../src/openbook/i/i_surrender_dear.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 20, 24, 32; Notice |
| [I Swear](../src/pop/i_swear.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 16, "To Coda" at 26, "D.S. al Coda" at 32, coda at 33; Endings: 27 |
| [I Talk To The Trees](../src/openbook/i/i_talk_to_the_trees.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I Think Of You](../src/openbook/i/i_think_of_you.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 5, 10, 15, 19, 33; Notice; Index |
| [I Thought About You](../src/openbook/i/i_thought_about_you.ly.tera) | Initial 328 | M, S, B | Spacing: 8; Notice |
| [I Told Ya I Love Ya Now Get Out](../src/openbook/i/i_told_ya_i_love_ya_now_get_out.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 57, 58; Notice; Page |
| [I Understand](../src/openbook/i/i_understand.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 8, 32; Notice; Index |
| [I Used To Be Color Blind](../src/openbook/i/i_used_to_be_color_blind.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Walk A Little Faster](../src/openbook/i/i_walk_a_little_faster.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I Walk The Line](../src/country/i_walk_the_line.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 8 |
| [I Wan'na Be Like You](../src/openbook/i/i_wanna_be_like_you.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [I Wanna Be Around](../src/openbook/i/i_wanna_be_around.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 24, 32; Notice; Page |
| [I Wanna Be Loved](../src/openbook/i/i_wanna_be_loved.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 34; Notice; Index |
| [I Wanna Be Loved by You](../src/openbook/i/i_wanna_be_loved_by_you.ly.tera) | Initial 328 | M, S, B, V, E, P | Route: Fine at 9, D.C. at 18 |
| [I Wanna Play Catch Up](../src/pop/i_wanna_play_catch_up.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 36; Route: "FINE" at 34; Endings: malformed repeat/ending markup flattened |
| [I Want](../src/pop/i_want.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [I Want A Girl](../src/openbook/i/i_want_a_girl.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 35; Notice; Page |
| [I Want A Little Girl](../src/openbook/i/i_want_a_little_girl.ly.tera) | Initial 328 | M, S, B | Notice |
| [I Want It That Way](../src/pop/i_want_it_that_way.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 14, empty final ending after 21 |
| [I Want to Be Happy](../src/openbook/i/i_want_to_be_happy.ly.tera) | Initial 328 | M, S, B | Spacing: 23, 24, 31, 32 |
| [I Want To Be Wanted](../src/pop/i_want_to_be_wanted.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 5, 6, 21, 22, 33, 37, 41, 49; Notice; Index |
| [I Want To Die On The Battlefield](../src/gospel/i_want_to_die_on_the_battlefield.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 19 |
| [I Want To Hold Your Hand](../src/rockbook/beatles/i_want_to_hold_your_hand.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I Want To Know What Love Is](../src/rockbook/foreigner/i_want_to_know_what_love_is.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [I Want To Live](../src/country/i_want_to_live.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 11, "D.S. al Coda" at 23, coda at 24 |
| [I Want To Stay Here](../src/pop/i_want_to_stay_here.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 42 |
| [I Want To Stroll Over Heaven With You](../src/gospel/i_want_to_stroll_over_heaven_with_you.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [I Want You, I Need You, I Love You](../src/rockbook/elvis_presley/i_want_you_i_need_you_i_love_you.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [I Was Born For Sport](../src/folk/i_was_born_for_sport.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [I Was Doing All Right](../src/openbook/i/i_was_doing_all_right.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I Went To Your Wedding](../src/country/i_went_to_your_wedding.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 46 |
| [I Whistle A Happy Tune](../src/openbook/i/i_whistle_a_happy_tune.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [I Will](../src/pop/i_will.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 22, 19 |
| [I Will Always Love You](../src/pop/i_will_always_love_you.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I Will Follow Him](../src/pop/i_will_follow_him.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: 39 |
| [I Will Go Home To Kintail](../src/folk/i_will_go_home_to_kintail.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [I Will Say Goodbye](../src/openbook/i/i_will_say_goodbye.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Will Serve Thee](../src/gospel/i_will_serve_thee.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [I Will Survive](../src/pop/i_will_survive.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [I Wish I Didn't Love You So](../src/openbook/i/i_wish_i_didnt_love_you_so.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 1, 3, 5, 7, 9, 11, 13, 15, 25, 27, 31; Notice; Page; Endings: 31 |
| [I Wish I Knew](../src/openbook/i/i_wish_i_knew.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 40; Notice; Page |
| [I Wish I Knew How It Would Feel To Be Free](../src/openbook/i/i_wish_i_knew_how_it_would_feel_to_be_free.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [I Wish I Never Saw You](../src/folk/i_wish_i_never_saw_you.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [I Wish I Were In Love Again](../src/openbook/i/i_wish_i_were_in_love_again.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 17; Notice; Page |
| [I Wished On The Moon](../src/openbook/i/i_wished_on_the_moon.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 5, 21; Notice; Page |
| [I Won't Be A Nun](../src/folk/i_wont_be_a_nun.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [I Won't Be Home No More](../src/country/i_wont_be_home_no_more.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I Won't Cry Anymore](../src/openbook/i/i_wont_cry_anymore.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Won't Give Up](../src/pop/i_wont_give_up.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [I Won't Send Roses](../src/openbook/i/i_wont_send_roses.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [I Wonder as I Wander](../src/christmas/i_wonder_as_i_wander.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I Wonder What's Become Of Sally](../src/openbook/i/i_wonder_whats_become_of_sally.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Wonder Where My Baby Is Tonight](../src/openbook/i/i_wonder_where_my_baby_is_tonight.ly.tera) | Initial 328 | M, S, B | - |
| [I Wonder Who's Kissing Her Now](../src/openbook/i/i_wonder_whos_kissing_her_now.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Would Not Be Denied](../src/gospel/i_would_not_be_denied.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [I Wouldn't Have Missed It For The World](../src/country/i_wouldnt_have_missed_it_for_the_world.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [I Write the Songs](../src/openbook/i/i_write_the_songs.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [I'd Climb The Highest Mountain](../src/openbook/i/id_climb_the_highest_mountain.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [I'd Like To Teach The World To Sing](../src/pop/id_like_to_teach_the_world_to_sing.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: segno at 2, "Fine" at 25, "D.S. al Fine" at 34 |
| [I'd Rather Be Married Than Left](../src/folk/id_rather_be_married_than_left.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [I'd Rather Have Jesus](../src/gospel/id_rather_have_jesus.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [I'll Always Love You](../src/openbook/i/ill_always_love_you.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 15, 24; Notice; Index |
| [I'll Be Home For Christmas](../src/openbook/i/ill_be_home_for_christmas.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [I'll Be Your Sweetheart](../src/openbook/i/ill_be_your_sweetheart.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [I'll Build A Stairway To Paradise](../src/openbook/i/ill_build_a_stairway_to_paradise.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 16, 17; Notice; Page |
| [I'll Buy Boots For Maggie](../src/folk/ill_buy_boots_for_maggie.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [I'll Buy That Dream](../src/openbook/i/ill_buy_that_dream.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I'll Catch The Sun](../src/country/ill_catch_the_sun.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: 15 |
| [I'll Dance At Your Wedding](../src/openbook/i/ill_dance_at_your_wedding.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 36 |
| [I'll Fly Away](../src/gospel/ill_fly_away.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I'll Follow My Secret Heart](../src/openbook/i/ill_follow_my_secret_heart.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [I'll Give You The Earth](../src/pop/ill_give_you_the_earth.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 30 |
| [I'll Hold You In My Heart](../src/country/ill_hold_you_in_my_heart.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [I'll Make Up For Ev'rything](../src/openbook/i/ill_make_up_for_evrything.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [I'll Mend Your Pots And Kettles - O](../src/folk/ill_mend_your_pots_and_kettles_o.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [I'll Never Fall In Love Again](../src/openbook/i/ill_never_fall_in_love_again.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I'll Never Find Another You](../src/pop/ill_never_find_another_you.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 40 |
| [I'll Never Say Never Again](../src/openbook/i/ill_never_say_never_again.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 16; Notice; Index |
| [I'll Never Slip Around Again](../src/country/ill_never_slip_around_again.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I'll Never Stop Loving You](../src/openbook/i/ill_never_stop_loving_you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 5, 6, 24; Notice; Page |
| [I'll Paint You A Song](../src/country/ill_paint_you_a_song.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 24, 28; Notice; Index |
| [I'll Remember You](../src/folk/ill_remember_you.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 14, 44; Notice; Index |
| [I'll See You Again](../src/openbook/i/ill_see_you_again.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I'll See You In My Dreams](../src/openbook/i/ill_see_you_in_my_dreams.ly.tera) | Initial 328 | M, S, B | - |
| [I'll String Along With You](../src/openbook/i/ill_string_along_with_you.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I'll Take You Home Again, Kathleen](../src/folk/ill_take_you_home_again_kathleen.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [I'll Talk To My Father](../src/gospel/ill_talk_to_my_father.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 8, 40 |
| [I'll Tell Me Ma](../src/folk/ill_tell_me_ma.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [I'll Walk Beside You](../src/openbook/i/ill_walk_beside_you.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [I'm A Fool To Want You](../src/openbook/i/im_a_fool_to_want_you.ly.tera) | Initial 328 | M, S, B | Spacing: 16; Notice |
| [I'm A Lonely Little Petunia In An Onion Patch](../src/pop/im_a_lonely_little_petunia_in_an_onion_patch.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [I'm All Smiles](../src/openbook/i/im_all_smiles.ly.tera) | Initial 328 | M, S, B | - |
| [I'm Alone Because I Love You](../src/openbook/i/im_alone_because_i_love_you.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 32; Notice; Index |
| [I'm Always Chasing Rainbows](../src/openbook/i/im_always_chasing_rainbows.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 20, 27; Notice; Page |
| [I'm an Old Cowhand](../src/openbook/i/im_an_old_cowhand.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I'm Coming Home](../src/pop/im_coming_home.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [I'm Crying Just For You](../src/openbook/i/im_crying_just_for_you.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 16, 34; Notice; Index |
| [I'm Falling In Love With Someone](../src/openbook/i/im_falling_in_love_with_someone.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [I'm Forever Blowing Bubbles](../src/openbook/i/im_forever_blowing_bubbles.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [I'm Getting Nuttin' For Christmas](../src/christmas/im_getting_nuttin_for_christmas.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I'm Getting Sentimental Over You](../src/openbook/i/im_getting_sentimental_over_you.ly.tera) | Initial 328 | M, S, B | - |
| [I'm Getting Tired So I Can Sleep](../src/openbook/i/im_getting_tired_so_i_can_sleep.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I'm Gonna Be (500 Miles)](../src/rockbook/proclaimers/im_gonna_be_500_miles.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [I'm Gonna Be a Country Girl Again](../src/country/im_gonna_be_a_country_girl_again.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "D.S.alCoda" at 36, "Coda" at 38; Endings: malformed repeat/ending markup flattened |
| [I'm Gonna Be A Wheel Someday](../src/rockbook/fats_domino/im_gonna_be_a_wheel_someday.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [I'm Gonna Knock On Your Door](../src/pop/im_gonna_knock_on_your_door.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [I'm Gonna Live Till I Die](../src/openbook/i/im_gonna_live_till_i_die.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I'm Gonna Lock My Heart (And Throw Away The Key)](../src/openbook/i/im_gonna_lock_my_heart_and_throw_away_the_key.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [I'm Happy About The Whole Thing](../src/openbook/i/im_happy_about_the_whole_thing.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [I'm Heading Back To Paradise](../src/country/im_heading_back_to_paradise.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 32 |
| [I'm In Love With Vienna](../src/classical/im_in_love_with_vienna.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [I'm In the Mood for Love](../src/openbook/i/im_in_the_mood_for_love.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 18, 24; Notice |
| [I'm Just A Lucky So And So](../src/openbook/i/im_just_a_lucky_so_and_so.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I'm Just Wild About Harry](../src/openbook/i/im_just_wild_about_harry.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I'm Looking Over A Four Leaf Clover](../src/openbook/i/im_looking_over_a_four_leaf_clover.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I'm Making Believe](../src/openbook/i/im_making_believe.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I'm Nobody's Baby](../src/openbook/i/im_nobodys_baby.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 6; Notice; Index; Endings: 32 |
| [I'm Out Of Candy, Darling](../src/pop/im_out_of_candy_darling.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 9, 15, 35 |
| [I'm Putting All My Eggs In One Basket](../src/openbook/i/im_putting_all_my_eggs_in_one_basket.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 18, 26 |
| [I'm Ready Now!](../src/folk/im_ready_now.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [I'm So Lonesome I Could Cry](../src/country/im_so_lonesome_i_could_cry.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 7, 39 |
| [I'm Sorry](../src/openbook/i/im_sorry.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [I'm Sorry I Made You Cry](../src/openbook/i/im_sorry_i_made_you_cry.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 32; Notice; Index; Endings: 31 |
| [I'm Stepping Out With A Memory Tonight](../src/openbook/i/im_stepping_out_with_a_memory_tonight.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I'm Still Without A Sweetheart](../src/openbook/i/im_still_without_a_sweetheart.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 31 |
| [I'm The Boy For Bewitching Them](../src/folk/im_the_boy_for_bewitching_them.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [I'm Thinking Tonight Of My Blue Eyes](../src/country/im_thinking_tonight_of_my_blue_eyes.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I'm Thrilled!](../src/pop/im_thrilled.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 15 |
| [I'm Through With Love](../src/openbook/i/im_through_with_love.ly.tera) | Initial 328 | M, S, B | Spacing: 9, 17 |
| [I'm Throwing My Arms Around Paris](../src/rockbook/morrissey/im_throwing_my_arms_around_paris.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 14, 19 |
| [I'm Too Far From Where I Started](../src/gospel/im_too_far_from_where_i_started.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 12, 13 |
| [I'm Waiting For You](../src/folk/im_waiting_for_you.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [I'm Walkin'](../src/rockbook/fats_domino/im_walkin.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 36; Ties: 37 |
| [I'm Walking Behind You](../src/openbook/i/im_walking_behind_you.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I'm With You](../src/pop/im_with_you.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [I'm Yours](../src/openbook/i/im_yours.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I've Been Working On the Railroad](../src/folk/ive_been_working_on_the_railroad.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [I've Found a New Baby](../src/openbook/i/ive_found_a_new_baby.ly.tera) | Initial 328 | M, S, B | - |
| [I've given up on love](../src/pop/ive_given_up_on_love.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [I've Got A Crush On You](../src/openbook/i/ive_got_a_crush_on_you.ly.tera) | Initial 328 | M, S, B | Spacing: 9, 18, 19 |
| [I've Got a Gal In Kalamazoo](../src/openbook/i/ive_got_a_gal_in_kalamazoo.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 11; Notice; Index |
| [I've Got A Lovely Bunch Of Coconuts](../src/pop/ive_got_a_lovely_bunch_of_coconuts.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 55 |
| [I've Got Five Dollars](../src/openbook/i/ive_got_five_dollars.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 24, 33, 34; Notice; Index |
| [I've Got My Love To Keep me Warm](../src/openbook/i/ive_got_my_love_to_keep_me_warm.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 16, 19, 27, 42, 44; Notice; Page; Route: segno at 2, D.S. at 43, Fine at 44 |
| [I've Got Peace Like A River](../src/gospel/ive_got_peace_like_a_river.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [I've Got Sixpence](../src/openbook/i/ive_got_sixpence.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [I've Got The World On  A String](../src/openbook/i/ive_got_the_world_on_a_string.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 16; Notice |
| [I've Gotta Be Me](../src/openbook/i/ive_gotta_be_me.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: repeat end assumed at 64 |
| [I've Just Seen Her](../src/openbook/i/ive_just_seen_her.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 15; Notice; Index |
| [I've Never Been In Love Before](../src/openbook/i/ive_never_been_in_love_before.ly.tera) | Initial 328 | M, S, B | Spacing: 2, 3, 8, 9, 10, 18, 20, 21, 25, 26, 27; Notice |
| [I've Never Been This Homesick Before](../src/gospel/ive_never_been_this_homesick_before.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [I've Told Ev'ry Little Star](../src/openbook/i/ive_told_evry_little_star.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I, Yi, Yi, Yi, Yi (I Like You Very Much)](../src/openbook/i/i_yi_yi_yi_yi_i_like_you_very_much.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Ida (Sweet As Apple Cider)](../src/openbook/i/ida_sweet_as_apple_cider.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Idaho](../src/openbook/i/idaho.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Idir Deighric 'Gus Breo'](../src/folk/idir_deighric_gus_breo.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Idle Moments](../src/openbook/i/idle_moments.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Ievan Polkka](../src/folk/ievan_polkka.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [If](../src/pop/if.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "To Coda" at 16, coda at 26 |
| [If (They Made Me A King)](../src/openbook/i/if_they_made_me_a_king.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 16, 31, 32, 33; Notice; Page; Endings: 31 |
| [If Ever I Marry, I Am A Son Of A Whore](../src/folk/if_ever_i_marry_i_am_a_son_of_a_whore.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [If Every Day Was Like Christmas](../src/christmas/if_every_day_was_like_christmas.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [If He Walked Into My Life](../src/openbook/i/if_he_walked_into_my_life.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [If I Could Be With You (One Hour Tonight)](../src/openbook/i/if_i_could_be_with_you_one_hour_tonight.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [If I Didn't Care](../src/openbook/i/if_i_didnt_care.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 2, 4, 18, 20; Notice; Index |
| [If I Fell](../src/rockbook/beatles/if_i_fell.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [If I Give My Heart To You](../src/openbook/i/if_i_give_my_heart_to_you.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [If I Had A Hammer](../src/folk/if_i_had_a_hammer.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [If I Had A Wife](../src/folk/if_i_had_a_wife.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [If I Had My Life To Live Over](../src/openbook/i/if_i_had_my_life_to_live_over.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [If I Had My Way](../src/openbook/i/if_i_had_my_way.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [If I Had Words](../src/pop/if_i_had_words.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [If I Had You](../src/openbook/i/if_i_had_you.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 8, 16, 24, 31, 33 |
| [If I Knew You Were Comin' I'd've Baked A Cake](../src/pop/if_i_knew_you_were_comin_idve_baked_a_cake.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [If I Love Again](../src/openbook/i/if_i_love_again.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [If I Loved You](../src/openbook/i/if_i_loved_you.ly.tera) | Initial 328 | M, S, B | Notice |
| [If I Only Had Time](../src/pop/if_i_only_had_time.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [If I Ruled The World](../src/openbook/i/if_i_ruled_the_world.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [If I Should Fall In Love Again](../src/openbook/i/if_i_should_fall_in_love_again.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [If I Should Lose You](../src/openbook/i/if_i_should_lose_you.ly.tera) | Initial 328 | M, S, B | Spacing: 16, 32; Notice |
| [If I Was A Blackbird](../src/folk/if_i_was_a_blackbird.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [If I Were A Boy](../src/pop/if_i_were_a_boy.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 2, 10, 16, 18, 24, 26, 32; Notice; Index |
| [If I Were A Rich Man (from Fiddler On The Roof)](../src/openbook/i/if_i_were_a_rich_man_from_fiddler_on_the_roof.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 1, coda at 7, D.S. at 37, coda at 38 |
| [If It's You](../src/openbook/i/if_its_you.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [If My Friends Could See Me Now](../src/openbook/i/if_my_friends_could_see_me_now.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [If Not For You](../src/pop/if_not_for_you.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 21; Notice; Index |
| [If Only](../src/pop/if_only.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [If That Isn't Love](../src/gospel/if_that_isnt_love.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [If The Stars Were Mine](../src/openbook/i/if_the_stars_were_mine.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 23, "D.C. al Coda" at 35, coda at 36; Endings: forward repeat assumed at 1, 24 |
| [If This Isn't Love](../src/openbook/i/if_this_isnt_love.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [If We Can't Be The Same Old Sweethearts](../src/openbook/i/if_we_cant_be_the_same_old_sweethearts.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 9; Notice; Index |
| [If We Hadn't Any Women In The World](../src/folk/if_we_hadnt_any_women_in_the_world.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 11; No chords |
| [If You Are But A Dream](../src/openbook/i/if_you_are_but_a_dream.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 23 |
| [If You Could Read My Mind](../src/pop/if_you_could_read_my_mind.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [If You Ever Go To Ireland](../src/folk/if_you_ever_go_to_ireland.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 2, coda at 5, segno at 21, coda at 21, coda at 23, "To Coda" at 23 |
| [If You Go](../src/openbook/i/if_you_go.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [If You Knew Susie](../src/openbook/i/if_you_knew_susie.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [If You Leave Me Now](../src/rockbook/chicago/if_you_leave_me_now.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 60; Route: segno at 17, "To Coda" at 29, "D.S." at 41, coda at 42; Endings: malformed repeat/ending markup flattened |
| [If You Love Me (Let Me Know)](../src/country/if_you_love_me_let_me_know.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [If You Love Me, Really Love Me](../src/openbook/i/if_you_love_me_really_love_me.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [If You Loved Me](../src/pop/if_you_loved_me.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [If You Never Come To Me](../src/openbook/i/if_you_never_come_to_me.ly.tera) | Initial 328 | M, S, B | Notice |
| [If You Wanna Be Happy](../src/pop/if_you_wanna_be_happy.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 1, "D.S. al CODA" at 9, coda at 20, "Coda" at 20; Endings: malformed repeat/ending markup flattened |
| [If You Want To Sing Out, Sing Out](../src/rockbook/cat_stevens/if_you_want_to_sing_out_sing_out.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [If You Were A Sailboat](../src/pop/if_you_were_a_sailboat.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [If You Were The Only Girl In The World](../src/openbook/i/if_you_were_the_only_girl_in_the_world.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [If You Will Not Have Me, You May Let Me Go](../src/folk/if_you_will_not_have_me_you_may_let_me_go.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [If You're Irish Come Into The Parlour](../src/openbook/i/if_youre_irish_come_into_the_parlour.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "D.C." at 63 |
| [Ik Ben Blij Dat Ik Je Niet Vergeten Ben](../src/pop/ik_ben_blij_dat_ik_je_niet_vergeten_ben.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 5, segno at 25 |
| [Ik Heb Unne Spijker In Munne Kop](../src/folk/ik_heb_unne_spijker_in_munne_kop.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 9, coda at 37, segno at 57, coda at 58 |
| [Ik Hou D'r Zo Van](../src/folk/ik_hou_dr_zo_van.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 85; Route: coda at 36, coda at 70, "Fine" at 118 |
| [Ik Meen 't](../src/folk/ik_meen_t.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Ik Wil Je Elke Dag Een Beetje Meer](../src/folk/ik_wil_je_elke_dag_een_beetje_meer.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Ikinci Bahar](../src/pop/ikinci_bahar.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 26, segno at 62; Endings: forward repeat assumed at 1; No chords |
| [Il Ballerino](../src/classical/il_ballerino.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 2; No chords |
| [Il Grillo È Buon Cantore](../src/classical/il_grillo_e_buon_cantore.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Il Mondo](../src/pop/il_mondo.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Il Pleut, Il Pleut, Bergere](../src/folk/il_pleut_il_pleut_bergere.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Il Silenzio](../src/pop/il_silenzio.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Image Of A Girl](../src/pop/image_of_a_girl.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 8, 16, 32; Notice; Index |
| [Imagine](../src/rockbook/john_lennon/imagine.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Impossible](../src/pop/impossible.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 40; Notice; Index |
| [In A Mellow Tone](../src/openbook/i/in_a_mellow_tone.ly.tera) | Initial 328 | M, S, B | - |
| [In A Monastery Garden](../src/classical/in_a_monastery_garden.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [In A Persian Market](../src/classical/in_a_persian_market.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [In A Shady Nook By A Babbling Brook](../src/openbook/i/in_a_shady_nook_by_a_babbling_brook.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Ties: 14 |
| [In And Out The Harbour](../src/folk/in_and_out_the_harbour.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [In Apple Blossom Time](../src/openbook/i/in_apple_blossom_time.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [In Cerca Di Te](../src/openbook/i/in_cerca_di_te.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [In De Stille Kempen](../src/folk/in_de_stille_kempen.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [In Dreams](../src/openbook/i/in_dreams.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 77; Endings: 74 |
| [In Heaven There Is No Beer](../src/folk/in_heaven_there_is_no_beer.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 11, "D.S." at 27 |
| [In His Time](../src/gospel/in_his_time.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [In Love in Vain](../src/openbook/i/in_love_in_vain.ly.tera) | Initial 328 | M, S, B | Notice |
| [In My Life](../src/rockbook/beatles/in_my_life.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 20 |
| [In My Merry Oldsmobile](../src/openbook/i/in_my_merry_oldsmobile.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [In My Own Little Corner](../src/openbook/i/in_my_own_little_corner.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [In The Bleak Midwinter](../src/christmas/in_the_bleak_midwinter.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [In the Chapel In The Moonlight](../src/openbook/i/in_the_chapel_in_the_moonlight.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [In the Cool, Cool, Cool Of The Evening](../src/openbook/i/in_the_cool_cool_cool_of_the_evening.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 17; Notice; Page |
| [In The Garden](../src/gospel/in_the_garden.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [In The Good Old Summertime](../src/openbook/i/in_the_good_old_summertime.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [In The Middle Of A Kiss](../src/openbook/i/in_the_middle_of_a_kiss.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 32; Notice; Index |
| [In The Moonlight](../src/pop/in_the_moonlight.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: 32 |
| [In The Presence Of Jehovah](../src/gospel/in_the_presence_of_jehovah.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 84 |
| [In the Wee Small Hours of the Morning](../src/openbook/i/in_the_wee_small_hours_of_the_morning.ly.tera) | Initial 328 | M, S, B | Spacing: 9, 13, 15 |
| [In Too Deep](../src/rockbook/genesis/in_too_deep.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Ties: 25; Route: segno at 21 |
| [In Walked Horace](../src/openbook/i/in_walked_horace.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 11 |
| [Indian Love Call](../src/openbook/i/indian_love_call.ly.tera) | Initial 328 | M, S, B | - |
| [Indian Point](../src/folk/indian_point.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 9, 11, 14, 15; Endings: forward repeat assumed at 1 |
| [Indian Reel](../src/folk/indian_reel.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Indian Summer](../src/openbook/i/indian_summer.ly.tera) | Initial 328 | M, S, B | Notice |
| [Indiansummer Tuesday](../src/openbook/i/indiansummer_tuesday.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 3, 4, 5, 6, 7, 8, 9, 10, 11; Notice; Index |
| [Ingonish](../src/folk/ingonish.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Innamorata (Sweetheart)](../src/openbook/i/innamorata_sweetheart.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 16, 33; Notice; Index |
| [Insieme](../src/pop/insieme.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "D.S. al Coda" at 44 |
| [Interesting Drug](../src/rockbook/morrissey/interesting_drug.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 4, 8, 16, 29 |
| [Interlude](../src/openbook/i/interlude.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Intermezzo From Cavalleria Rusticana](../src/classical/intermezzo_from_cavalleria_rusticana.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Interplay](../src/openbook/i/interplay.ly.tera) | Initial 328 | M, S, B | Notice |
| [Into His Presence](../src/gospel/into_his_presence.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 10, 12, 14, 18, 20, 22, 58, 60, 62, 66, 68, 70 |
| [Into My Arms](../src/rockbook/nick_cave/into_my_arms.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Ties: 10, 39 |
| [Inverness County](../src/folk/inverness_county.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Irgalmazz, Uram, Irgalmazz](../src/gospel/irgalmazz_uram_irgalmazz.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Irgendwie, irgendwo, irgendwann](../src/pop/irgendwie_irgendwo_irgendwann.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Irish Blood, English Heart](../src/rockbook/morrissey/irish_blood_english_heart.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Irish Whiskey](../src/folk/irish_whiskey.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Ironic](../src/pop/ironic.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: segno at 5, coda at 11, "To Coda" at 12, coda at 32, "D.S. al Coda" at 32 |
| [Ironlegs](../src/folk/ironlegs.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Is It True What They Say About Dixie](../src/openbook/i/is_it_true_what_they_say_about_dixie.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Is The Big Man Within?](../src/folk/is_the_big_man_within.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Is This The Way To Amarillo](../src/pop/is_this_the_way_to_amarillo.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 21, 25 |
| [Isa Lei](../src/folk/isa_lei.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Isfahan](../src/openbook/i/isfahan.ly.tera) | Initial 328 | M, S, B | Notice |
| [Islands In The Stream](../src/pop/islands_in_the_stream.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 35, forward repeat assumed at 1 |
| [Isle Of Capri](../src/openbook/i/isle_of_capri.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Isle Of Innisfree](../src/folk/isle_of_innisfree.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Isn't It A Pity](../src/openbook/i/isnt_it_a_pity.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 6, 12, 30, 47, 48; Notice; Page |
| [Isn't She Lovely](../src/openbook/i/isnt_she_lovely.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Isn't This A Lovely Day](../src/openbook/i/isnt_this_a_lovely_day.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Israel](../src/openbook/i/israel.ly.tera) | Initial 328 | M, S, B | Notice |
| [Istanbul](../src/openbook/i/istanbul.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Isten Báránya (Mise IV)](../src/gospel/isten_baranya_mise_iv.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [It All Depends On You](../src/openbook/i/it_all_depends_on_you.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 7, 15, 16, 31; Notice; Page; Endings: 31 |
| [It Came Upon the Midnight Clear](../src/christmas/it_came_upon_the_midnight_clear.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [It Can't Be Wrong](../src/openbook/i/it_cant_be_wrong.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [It Could Happen To You](../src/openbook/i/it_could_happen_to_you.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 12, 24, 28, 31, 33; Notice |
| [It Doesn't Matter Anymore](../src/pop/it_doesnt_matter_anymore.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [It Doesn't Rain Anymore](../src/pop/it_doesnt_rain_anymore.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [It Ends Tonight](../src/rockbook/all_american_rejects/it_ends_tonight.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 5; No chords |
| [It Had Better Be Tonight (Meglio Stasera)](../src/openbook/i/it_had_better_be_tonight_meglio_stasera.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 55 |
| [It Had To Be You](../src/openbook/i/it_had_to_be_you.ly.tera) | Initial 328 | M, S, B | Spacing: 2, 4, 8, 12, 18, 20, 24, 32, 34 |
| [It Happened Again](../src/pop/it_happened_again.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: backward repeat assumed at 31 |
| [It Happened In Monterey](../src/openbook/i/it_happened_in_monterey.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 9, 13, 32; Notice; Index; Endings: 32 |
| [It Is Finished](../src/gospel/it_is_finished.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [It Is No Secret](../src/gospel/it_is_no_secret.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 33, "D.S. al Coda" at 37, coda at 38 |
| [It Is Well with My Soul](../src/gospel/it_is_well_with_my_soul.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [It Isn't Fair](../src/openbook/i/it_isnt_fair.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 3, 8, 16, 23, 28, 31, 41, 47, 52; Notice; Index |
| [It Keeps Right On A-Hurtin'](../src/country/it_keeps_right_on_a_hurtin.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Endings: 36 |
| [It Looks Like Rain In Cherry Blossom Lane](../src/openbook/i/it_looks_like_rain_in_cherry_blossom_lane.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [It Must Be Him](../src/pop/it_must_be_him.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [It Only Happens When I Dance With You](../src/openbook/i/it_only_happens_when_i_dance_with_you.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 35; Notice; Page |
| [It Only Takes A Moment](../src/openbook/i/it_only_takes_a_moment.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 2, to coda at 31, D.S. at 49, coda at 50 |
| [It Started All Over Again](../src/openbook/i/it_started_all_over_again.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [It Was A Very Good Year](../src/openbook/i/it_was_a_very_good_year.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [It Was Written in the Stars](../src/openbook/i/it_was_written_in_the_stars.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 4, 8, 13, 16, 21; Notice; Page |
| [It Wasn't God Who Made Honky Tonk Angels](../src/country/it_wasnt_god_who_made_honky_tonk_angels.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [It's A Big Wide Wonderful World](../src/openbook/i/its_a_big_wide_wonderful_world.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [It's A Great Day For The Irish](../src/openbook/i/its_a_great_day_for_the_irish.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [It's A Hap-Hap-Happy Day](../src/openbook/i/its_a_hap_hap_happy_day.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [It's A Long Way To Tipperary](../src/openbook/i/its_a_long_way_to_tipperary.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [It's A Lovely Day Today](../src/openbook/i/its_a_lovely_day_today.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 32; Notice; Page |
| [It's a Lovely Day Tomorrow](../src/openbook/i/its_a_lovely_day_tomorrow.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [It's A Most Unusual Day](../src/openbook/i/its_a_most_unusual_day.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [It's A Pity To Say Goodnight](../src/openbook/i/its_a_pity_to_say_goodnight.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 7 |
| [It's A Sin To Tell A Lie](../src/openbook/i/its_a_sin_to_tell_a_lie.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [It's A Woman's World](../src/openbook/i/its_a_womans_world.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [It's A Wonderful World](../src/openbook/i/its_a_wonderful_world.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 12, 16; Notice; Index |
| [It's All In The Game](../src/pop/its_all_in_the_game.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [It's Almost Tomorrow](../src/pop/its_almost_tomorrow.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 10 |
| [It's Always You](../src/openbook/i/its_always_you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 5, 13, 29; Notice; Page |
| [It's Been A Long Long Time](../src/openbook/i/its_been_a_long_long_time.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 12; Notice; Page |
| [It's Been So Long](../src/openbook/i/its_been_so_long.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [It's Beginning to Look a Lot Like Christmas](../src/christmas/its_beginning_to_look_a_lot_like_christmas.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: coda at 18, coda at 26 |
| [It's Christmas In New York](../src/christmas/its_christmas_in_new_york.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 8, 17, 24, 32, 48; Notice; Index |
| [It's Christmas Time Again](../src/christmas/its_christmas_time_again.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [It's De-lovely](../src/openbook/i/its_de_lovely.ly.tera) | Initial 328 | M, S, B | - |
| [It's Easy To Remember](../src/openbook/i/its_easy_to_remember.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 35; Notice; Page |
| [It's Five O'Clock](../src/rockbook/aphrodites_child/its_five_oclock.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 15, 19, 23; Notice; Index; Route: coda at 10, coda at 25, "Coda" at 25 |
| [It's Going To Take Some Time](../src/pop/its_going_to_take_some_time.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [It's Gotta Be You](../src/openbook/i/its_gotta_be_you.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [It's Impossible](../src/pop/its_impossible.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [It's Just A Matter Of Time](../src/pop/its_just_a_matter_of_time.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [It's Morning Again](../src/openbook/i/its_morning_again.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 2, 4, 6, 7, 8, 9, 44; Notice; Index; Route: segno at 10, "D.S. al Coda" at 41, coda at 42, "Coda" at 42, "Fine" at 42 |
| [It's My Life](../src/rockbook/bon_jovi/its_my_life.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [It's Nice To Go Trav'ling](../src/openbook/i/its_nice_to_go_travling.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 24, 48; Notice; Index |
| [It's No Sin](../src/openbook/i/its_no_sin.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 4, 8, 12, 16, 26, 28; Notice; Index |
| [It's Not Unusual](../src/pop/its_not_unusual.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "coda" at 35; Ties: 6 |
| [It's Now or Never](../src/rockbook/elvis_presley/its_now_or_never.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "FINE" at 20; Endings: malformed repeat/ending markup flattened |
| [It's Only Make Believe](../src/rockbook/conway_twitty/its_only_make_believe.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [It's So Nice To Have A Man Around The House](../src/openbook/i/its_so_nice_to_have_a_man_around_the_house.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [It's So Peaceful In The Country](../src/openbook/i/its_so_peaceful_in_the_country.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Ties: 20, 21 |
| [It's Such A Good Feeling](../src/pop/its_such_a_good_feeling.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 26; Notice; Index |
| [It's the Most Wonderful Time of the Year](../src/christmas/its_the_most_wonderful_time_of_the_year.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 19, "D.S. al Coda" at 47, coda at 48; Endings: malformed repeat/ending markup flattened |
| [It's Time To Say Goodnight](../src/openbook/i/its_time_to_say_goodnight.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [It's Too Late](../src/rockbook/carole_king/its_too_late.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 16, 21, 23, 36, 40, 41, 42, 44, 50, 57, 61, 63, 65, 69; Notice; Index |
| [It's You I Like](../src/pop/its_you_i_like.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [It's You Or No One](../src/openbook/i/its_you_or_no_one.ly.tera) | Initial 328 | M, S, B | Spacing: 31; Notice |
| [Italian Polka](../src/folk/italian_polka.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Itsy Bitsy Teenie Weenie Yellow Polka Dot Bikini](../src/pop/itsy_bitsy_teenie_weenie_yellow_polka_dot_bikini.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 19; Notice; Index; Endings: 19 |
| [J'ai Deux Amours](../src/openbook/j/jai_deux_amours.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [J'attendrai](../src/openbook/j/jattendrai.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [J.B. Milne](../src/folk/j_b_milne.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Ja, Ja, So Blau Blüht Der Enzian](../src/folk/ja_ja_so_blau_bluht_der_enzian.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Ja-Da](../src/openbook/j/ja_da.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 8, 16 |
| [Jack Robinson](../src/folk/jack_robinson.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 19, forward repeat assumed at 27; No chords |
| [Jack Rowe](../src/folk/jack_rowe.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Jack The Ripper](../src/rockbook/morrissey/jack_the_ripper.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 7, 11 |
| [Jackie Coleman's](../src/folk/jackie_colemans.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Jackie Small's](../src/folk/jackie_smalls.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Jackson](../src/country/jackson.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 36; Ties: 20 |
| [Jackson's Breakdown](../src/folk/jacksons_breakdown.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Jackson's Morning Breeze](../src/folk/jacksons_morning_breeze.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Jackson's Rolling](../src/folk/jacksons_rolling.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Jacob (or Enrico)](../src/folk/jacob_or_enrico.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Jailhouse Rock](../src/rockbook/elvis_presley/jailhouse_rock.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Jaj, de beteg vagyok](../src/folk/jaj_de_beteg_vagyok.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Jaj, De Nagyon Régen Volt, De Soká Lesz](../src/folk/jaj_de_nagyon_regen_volt_de_soka_lesz.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Jaj, De Szép Kék Szeme Van Magának](../src/folk/jaj_de_szep_kek_szeme_van_maganak.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Jalava-Lied](../src/folk/jalava_lied.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Jambalaya](../src/country/jambalaya.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [James Bond Theme](../src/pop/james_bond_theme.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 12, 16, 20, 28, 32, 36, 40, 56; Notice; Index |
| [James Byrne's](../src/folk/james_byrnes.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [James Kelly's](../src/folk/james_kellys.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Jan Mijne Man](../src/folk/jan_mijne_man.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [January Snows](../src/folk/january_snows.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Jar Of Hearts](../src/pop/jar_of_hearts.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 50; Notice; Index |
| [Jardin d'Hiver](../src/openbook/j/jardin_dhiver.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Jaszkunsagi Gyerek Vagyok](../src/folk/jaszkunsagi_gyerek_vagyok.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Java Jive](../src/openbook/j/java_jive.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 22, 23 |
| [Jaybird](../src/folk/jaybird.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Jazz Baby](../src/openbook/j/jazz_baby.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Jazzing With Mag Leary](../src/folk/jazzing_with_mag_leary.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Jazzy](../src/openbook/j/jazzy.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: repeat end assumed at 26 |
| [Je cherche fortune](../src/folk/je_cherche_fortune.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Je Crois Entendre Encore](../src/classical/je_crois_entendre_encore.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Je Hebt Me Duizendmaal Bedrogen](../src/folk/je_hebt_me_duizendmaal_bedrogen.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 29, 69; Route: segno at 23, segno at 54 |
| [Je Veux](../src/pop/je_veux.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 2, 4, 6, 8, 34, 35, 48, 50, 52, 54, 56, 58; Notice; Index; Route: segno at 9, "To Coda" at 33, "D.S. al Coda" at 34, coda at 35 |
| [Jealous](../src/openbook/j/jealous.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 8 |
| [Jealous Heart](../src/country/jealous_heart.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Jealous Lover (Theme from The Apartment)](../src/openbook/j/jealous_lover_theme_from_the_apartment.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Jealousy (Jalousie)](../src/openbook/j/jealousy_jalousie.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 1, 9 |
| [Jean](../src/country/jean.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Jeanie with the Light Brown Hair](../src/folk/jeanie_with_the_light_brown_hair.ly.tera) | Initial 328 | M, S, B | - |
| [Jeannine, I Dream Of Lilac Time](../src/openbook/j/jeannine_i_dream_of_lilac_time.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Jeepers Creepers](../src/openbook/j/jeepers_creepers.ly.tera) | Initial 328 | M, S, B | Notice |
| [Jeg Ser Deg Sote Lam](../src/folk/jeg_ser_deg_sote_lam.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Jelly Roll](../src/openbook/j/jelly_roll.ly.tera) | Initial 328 | M, S, B | Notice |
| [Jenny Lind](../src/folk/jenny_lind.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 6, 7, 11, 15; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Jenny Nettles](../src/folk/jenny_nettles.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Jenny Picking Cockles](../src/folk/jenny_picking_cockles.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Jenny Pluck Pears](../src/folk/jenny_pluck_pears.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Jenny's Bawbee](../src/folk/jennys_bawbee.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 6 |
| [Jenny's Chickens](../src/folk/jennys_chickens.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Jenny's Wedding](../src/folk/jennys_wedding.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Jenny's Welcome To Charlie](../src/folk/jennys_welcome_to_charlie.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [Jer O'Connell's](../src/folk/jer_oconnells.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Jerry Daly's](../src/folk/jerry_dalys.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Jerry O'Sullivan's](../src/folk/jerry_osullivans.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 6; No chords |
| [Jerry's Beaver Hat](../src/folk/jerrys_beaver_hat.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [Jerusalem](../src/gospel/jerusalem.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 17; Ties: 17 |
| [Jessie Over The Bridge](../src/folk/jessie_over_the_bridge.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Jessie Smith](../src/folk/jessie_smith.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Jesu, Joy Of Man's Desiring](../src/classical/jesu_joy_of_mans_desiring.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Jesus Shall Reign](../src/gospel/jesus_shall_reign.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Jesus, My Lord, My God, My All](../src/gospel/jesus_my_lord_my_god_my_all.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Jesus, Take The Wheel](../src/country/jesus_take_the_wheel.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 22, "To Coda" at 28, "D.S. al Coda" at 45, coda at 46; No chords |
| [Jezebel](../src/openbook/j/jezebel.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 9, 13, 19, 20, 21, 30 |
| [Jezus, Te kozenk eljottel](../src/gospel/jezus_te_kozenk_eljottel.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 1; Endings: forward repeat assumed at 1 |
| [Jibnotable](../src/openbook/j/jibnotable.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "To Coda" at 24, "Coda" at 41; Endings: forward repeat assumed at 1 |
| [Jig Of Life](../src/folk/jig_of_life.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Jig Of The Dead](../src/folk/jig_of_the_dead.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Jim Keefe's](../src/folk/jim_keefes.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Jim Ward's](../src/folk/jim_wards.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Jimmy Allen](../src/folk/jimmy_allen.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Jimmy Doyle's](../src/folk/jimmy_doyles.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Jimmy Duffy's](../src/folk/jimmy_duffys.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Jimmy Lyon's](../src/folk/jimmy_lyons.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Jimmy Mo Mhíle Stór](../src/folk/jimmy_mo_mhile_stor.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Jimmy's Favourite](../src/folk/jimmys_favourite.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Jimmy's Return](../src/folk/jimmys_return.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Jingle Bells](../src/christmas/jingle_bells.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Jingle, Jangle, Jingle](../src/openbook/j/jingle_jangle_jingle.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Jingle, Jingle, Jingle](../src/christmas/jingle_jingle_jingle.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 8; Notice; Index; Endings: 31, forward repeat assumed at 1 |
| [Jinglin Johnnie](../src/folk/jinglin_johnnie.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Jive Samba](../src/openbook/j/jive_samba.ly.tera) | Initial 328 | M, S, B | Notice; Route: segno at 5, coda at 21, D.S. at 21, coda at 22 |
| [Jock O'Hazeldean](../src/folk/jock_ohazeldean.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Jodel Polka](../src/folk/jodel_polka.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 47; Route: segno at 4, "Fine" at 24, segno at 78; Endings: malformed repeat/ending markup flattened |
| [Joe Bane's](../src/folk/joe_banes.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Joe Ryan's](../src/folk/joe_ryans.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [John Brennan's](../src/folk/john_brennans.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [John Brennan's Dream](../src/folk/john_brennans_dream.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [John Brosnan's](../src/folk/john_brosnans.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [John Clifford's](../src/folk/john_cliffords.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [John Doherty's](../src/folk/john_dohertys.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [John Joe Casey's](../src/folk/john_joe_caseys.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [John Keane's](../src/folk/john_keanes.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [John Kelly's](../src/folk/john_kellys.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [John Leary's](../src/folk/john_learys.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [John McFadden's Favourite](../src/folk/john_mcfaddens_favourite.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [John McKenna's](../src/folk/john_mckennas.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [John Naughton's](../src/folk/john_naughtons.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [John O'Dwyer Of The Glen](../src/folk/john_odwyer_of_the_glen.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [John Peel](../src/folk/john_peel.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [John Ryan's](../src/folk/john_ryans.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [John Stenson's](../src/folk/john_stensons.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [John Watt Henry's](../src/folk/john_watt_henrys.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Johnny Allen's](../src/folk/johnny_allens.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Johnny B. Goode](../src/rockbook/chuck_berry/johnny_b_goode.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Johnny Boyle's](../src/folk/johnny_boyles.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Johnny Come Lately](../src/openbook/j/johnny_come_lately.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Johnny Cope](../src/folk/johnny_cope.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Johnny Cronin's](../src/folk/johnny_cronins.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Johnny From Gandsey](../src/folk/johnny_from_gandsey.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Johnny Going To Ceili](../src/folk/johnny_going_to_ceili.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Johnny Guitar](../src/openbook/j/johnny_guitar.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 54; Notice; Index |
| [Johnny Henry's](../src/folk/johnny_henrys.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Johnny I Do Miss You](../src/folk/johnny_i_do_miss_you.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Johnny I Hardly Knew Ya](../src/folk/johnny_i_hardly_knew_ya.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Johnny Loughran's](../src/folk/johnny_loughrans.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Johnny MacGill](../src/folk/johnny_macgill.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 16, 17 |
| [Johnny McIljohn's](../src/folk/johnny_mciljohns.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Johnny Mickey's](../src/folk/johnny_mickeys.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [Johnny Spillane's Favourite](../src/folk/johnny_spillanes_favourite.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Johnny When You Die](../src/folk/johnny_when_you_die.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Johnny's Gone to France](../src/folk/johnnys_gone_to_france.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 6 |
| [Johnston's](../src/folk/johnstons.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 11, forward repeat assumed at 20; No chords |
| [Jolig Gijsje](../src/folk/jolig_gijsje.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 1, "Fine" at 17, "D.S. al Fine" at 49 |
| [Jolly Dogs](../src/folk/jolly_dogs.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Jolly Old Saint Nicholas](../src/christmas/jolly_old_saint_nicholas.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Joshua Fit The Battle Of Jericho](../src/gospel/joshua_fit_the_battle_of_jericho.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 9, "D.S. al Fine" at 24, "Fine" at 25; Endings: forward repeat assumed at 17, backward repeat assumed at 24 |
| [Josie](../src/rockbook/steely_dan/josie.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: empty final ending after 39, 36 |
| [Joy Spring](../src/openbook/j/joy_spring.ly.tera) | Initial 328 | M, S, B | Notice |
| [Joy To The World](../src/openbook/j/joy_to_the_world.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Joys Of Quebec](../src/folk/joys_of_quebec.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Jubilee Stomp](../src/openbook/j/jubilee_stomp.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Judy's Turn To Cry](../src/pop/judys_turn_to_cry.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 4, 5, 13 |
| [Judy, Judy, Judy](../src/pop/judy_judy_judy.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 8, 17, 19, 39; Notice; Index |
| [Juhu!](../src/pop/juhu.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [JuJu](../src/openbook/j/juju.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Julcsa Hogyha Kimegy A Piacra](../src/folk/julcsa_hogyha_kimegy_a_piacra.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Julcsika, Tercsike](../src/folk/julcsika_tercsike.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 8, "D.C. al Fine" at 16; Endings: forward repeat assumed at 1 |
| [Julia Clifford's](../src/folk/julia_cliffords.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Julia Delaney's](../src/folk/julia_delaneys.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Julie's Jig](../src/folk/julies_jig.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Jump Monk](../src/openbook/j/jump_monk.ly.tera) | Initial 328 | M, S, B | Notice |
| [June in January](../src/openbook/j/june_in_january.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 21, 32, 34; Notice; Page |
| [Just A Baby's Prayer At Twilight](../src/openbook/j/just_a_babys_prayer_at_twilight.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Just A Closer Walk With Thee](../src/openbook/j/just_a_closer_walk_with_thee.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Just A Gigolo](../src/openbook/j/just_a_gigolo.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Just A Girl That Men Forget](../src/openbook/j/just_a_girl_that_men_forget.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 64 |
| [Just a Little Lovin'](../src/country/just_a_little_lovin.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Just A-Wearyin' For You](../src/openbook/j/just_a_wearyin_for_you.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Just An Old-Fashioned Girl](../src/openbook/j/just_an_old_fashioned_girl.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Just Because](../src/country/just_because.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Just Before The Battle, Mother](../src/folk/just_before_the_battle_mother.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Just Can't Get Enough](../src/rockbook/depeche_mode/just_cant_get_enough.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 25 |
| [Just Dance](../src/pop/just_dance.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 59, 63, 80; Notice; Index |
| [Just Dropped In (To See What Condition My Condition Was In)](../src/rockbook/kenny_rogers/just_dropped_in_to_see_what_condition_my_condition_was_in.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Just Let Me Cry](../src/pop/just_let_me_cry.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 4, 9, 12, 13, 14, 18, 23, 24, 27, 28, 29; Endings: forward repeat assumed at 16 |
| [Just Like A Butterfly That's Caught In The Rain](../src/openbook/j/just_like_a_butterfly_thats_caught_in_the_rain.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Just Married](../src/pop/just_married.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 43; Notice; Index |
| [Just Me](../src/pop/just_me.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Just Say I Love Her (Dicitencello vuie)](../src/pop/just_say_i_love_her_dicitencello_vuie.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 15, 31, 39, 55; Notice; Index |
| [Just Squeeze Me](../src/openbook/j/just_squeeze_me.ly.tera) | Initial 328 | M, S, B | - |
| [Just The Two Of Us](../src/pop/just_the_two_of_us.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Just The Way You Are](../src/openbook/j/just_the_way_you_are.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: segno at 89, "voice tacet on D.S." at 89, coda at 100, "D.S. al Coda" at 106, coda at 107, "Coda" at 107 |
| [Just Walking In The Rain](../src/pop/just_walking_in_the_rain.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Just You, Just Me](../src/openbook/j/just_you_just_me.ly.tera) | Initial 328 | M, S, B | Spacing: 18 |
| [Justified And Ancient](../src/pop/justified_and_ancient.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 6, 10, 18 |
| [János, Legyen](../src/folk/janos_legyen.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 12 |
| [Jézussal Járok Minden Nap](../src/gospel/jezussal_jarok_minden_nap.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Jó estét kívánok](../src/folk/jo_estet_kivanok.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 2, "D.C. al Fine" at 4; Endings: forward repeat assumed at 1 |
| [Jól van dolga a mostani huszárnak](../src/folk/jol_van_dolga_a_mostani_huszarnak.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Jöjj Hozzám](../src/gospel/jojj_hozzam.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Jöjj, Szentlélek](../src/gospel/jojj_szentlelek.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [K-K-K-Katy](../src/openbook/k/k_k_k_katy.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 20, 24; Notice; Page |
| [Kafoozalum](../src/folk/kafoozalum.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 3, 5, 11; Endings: forward repeat assumed at 2, forward repeat assumed at 6 |
| [Kansas City](../src/openbook/k/kansas_city.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Karen's Theme](../src/pop/karens_theme.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: segno at 5, "To Coda" at 14, "D.S. al Coda" at 28, coda at 29 |
| [Karma Police](../src/rockbook/radiohead/karma_police.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Karácsony](../src/rockbook/karpatia/karacsony.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Kas Ha Barh](../src/folk/kas_ha_barh.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Kate Dalrymple](../src/folk/kate_dalrymple.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Katie's Fancy](../src/folk/katies_fancy.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 18; No chords |
| [Katie's Rambles](../src/folk/katies_rambles.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Katyusha](../src/folk/katyusha.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Keel Row](../src/folk/keel_row.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Keep It a Secret](../src/openbook/k/keep_it_a_secret.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Keep It Up](../src/folk/keep_it_up.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Keep On The Firing Line](../src/gospel/keep_on_the_firing_line.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 20, 28, 44, 52, 68, 76 |
| [Keep The Faith](../src/rockbook/bon_jovi/keep_the_faith.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "To Coda" at 33; No chords |
| [Keep The Home Fires Burning](../src/openbook/k/keep_the_home_fires_burning.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Kegyelmed, Úr Jézus](../src/gospel/kegyelmed_ur_jezus.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 12 |
| [Kell Még Egy Szó](../src/folk/kell_meg_egy_szo.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 1, 2, 5, 8, 17, 18, 21, 27, 38, 39, 42, 44, 46; Route: segno at 17, "D.S. al Fine" at 42 |
| [Kelly the Boy from Killane](../src/folk/kelly_the_boy_from_killane.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Kelsterne Gardens](../src/folk/kelsterne_gardens.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Kelvingrove](../src/folk/kelvingrove.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Kenny Gilles Of Portnalong](../src/folk/kenny_gilles_of_portnalong.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Kentucky Waltz](../src/country/kentucky_waltz.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 33 |
| [Kenyered És Borod](../src/gospel/kenyered_es_borod.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Kerek a káposzta](../src/folk/kerek_a_kaposzta.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 2, coda at 4, "D.S. al Coda" at 5; No chords |
| [Kerry Mills'](../src/folk/kerry_mills.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Kerryman's Fling](../src/folk/kerrymans_fling.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Ket Szal Punkosdrozsa](../src/folk/ket_szal_punkosdrozsa.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Ket Szine Van A Legenynek](../src/folk/ket_szine_van_a_legenynek.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Kevin Keegan's](../src/folk/kevin_keegans.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 19 |
| [Kevin McHugh's](../src/folk/kevin_mchughs.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Kicsiny Falum](../src/folk/kicsiny_falum.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Kilenc Kis Gólya](../src/folk/kilenc_kis_golya.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 8, "D.C. al Fine" at 16; Endings: forward repeat assumed at 1 |
| [Kilkenny](../src/folk/kilkenny.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Killarney](../src/folk/killarney.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Killing Me Softly](../src/openbook/k/killing_me_softly.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Kilnamona](../src/folk/kilnamona.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Kilty Lads](../src/folk/kilty_lads.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Kimmel's](../src/folk/kimmels.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [King George](../src/folk/king_george.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [King Of The Clans](../src/folk/king_of_the_clans.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [King Of The Pipers](../src/folk/king_of_the_pipers.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [King Of The Road](../src/openbook/k/king_of_the_road.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: Fine at 16, D.C. at 25 |
| [Kingussie Flower](../src/folk/kingussie_flower.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Király Vagy](../src/gospel/kiraly_vagy.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 2; Endings: forward repeat assumed at 1; No chords |
| [Királyi Törvény](../src/pop/kiralyi_torveny.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 15 |
| [Kis Karacsony, Nagy Karacsony](../src/christmas/kis_karacsony_nagy_karacsony.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Kis Kece Lanyom](../src/folk/kis_kece_lanyom.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Kis Kút, Kerekes Kút](../src/folk/kis_kut_kerekes_kut.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Kiss An Angel Good Morning](../src/country/kiss_an_angel_good_morning.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "To Coda" at 25, "D.S. al Coda" at 30, coda at 32 |
| [Kiss Her Under The Coverlet](../src/folk/kiss_her_under_the_coverlet.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Kiss Me](../src/pop/kiss_me.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 5 |
| [Kiss Me Again](../src/openbook/k/kiss_me_again.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 37 |
| [Kiss Me Goodnight, Sergeant Major](../src/openbook/k/kiss_me_goodnight_sergeant_major.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Kiss Me Kate](../src/folk/kiss_me_kate.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Kiss Of Fire](../src/openbook/k/kiss_of_fire.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Kiss the Boys Goodbye](../src/openbook/k/kiss_the_boys_goodbye.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 6 |
| [Kiss The Maid Behind The Barrel](../src/folk/kiss_the_maid_behind_the_barrel.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Kisses Sweeter Than Wine](../src/folk/kisses_sweeter_than_wine.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 18 |
| [Kissing A Fool](../src/pop/kissing_a_fool.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 6, coda at 57, "D.S. al Coda" at 59 |
| [Kissing Is The Best Of A'](../src/folk/kissing_is_the_best_of_a.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Kit O'Connor's](../src/folk/kit_oconnors.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Kit O'Mahony](../src/folk/kit_omahony.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Kit Sok Boldog Pásztor](../src/folk/kit_sok_boldog_pasztor.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 3, 4, 5, 7, 8 |
| [Kitchen Girl](../src/folk/kitchen_girl.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Kitty Come Down From Limerick](../src/folk/kitty_come_down_from_limerick.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Kitty Goes A-Milking](../src/folk/kitty_goes_a_milking.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Kitty Got A Clinking Coming From The Fair](../src/folk/kitty_got_a_clinking_coming_from_the_fair.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Kitty In A Basket](../src/pop/kitty_in_a_basket.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: repeat end assumed at 33 |
| [Kitty In The Lane](../src/folk/kitty_in_the_lane.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Kitty Lie Over](../src/folk/kitty_lie_over.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [Kitty McGee](../src/folk/kitty_mcgee.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Kitty O'Niel](../src/folk/kitty_oniel.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Kitty O'Shea's](../src/folk/kitty_osheas.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Kitty Of Oulart](../src/folk/kitty_of_oulart.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Kitty Sean Cunningham's](../src/folk/kitty_sean_cunninghams.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Kitty The Hare](../src/folk/kitty_the_hare.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Kitty's Rambles](../src/folk/kittys_rambles.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Klein Bietjie Wyn](../src/folk/klein_bietjie_wyn.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: coda at 7, "To coda" at 7, "D.S. al Coda" at 25 |
| [Klein, Klein Kleutertje](../src/folk/klein_klein_kleutertje.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Kleine Kokette Katinka](../src/pop/kleine_kokette_katinka.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Kleiner Bär Von Berlin](../src/pop/kleiner_bar_von_berlin.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Knees Up Mother Brown](../src/folk/knees_up_mother_brown.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Knick-Knack](../src/folk/knick_knack.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 7, 8, 16, 17; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Kniktikklaas](../src/pop/kniktikklaas.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Knock Three Times](../src/pop/knock_three_times.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "D.S.and fade" at 29; Endings: forward repeat assumed at 1 |
| [Knocknagow](../src/folk/knocknagow.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Knotted Cord](../src/folk/knotted_cord.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Kombiné](../src/pop/kombine.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 7, "D.C. al Fine" at 15; Endings: forward repeat assumed at 1 |
| [Kossuth Lajos Azt Uzente](../src/folk/kossuth_lajos_azt_uzente.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Kossuth Lajos táborában](../src/folk/kossuth_lajos_taboraban.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Krasznahorka büszke vára](../src/folk/krasznahorka_buszke_vara.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Krisztus Az Úr](../src/gospel/krisztus_az_ur.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Kufstein Wals](../src/folk/kufstein_wals.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 11, coda at 68, segno at 72, coda at 73; Endings: malformed repeat/ending markup flattened |
| [Kyrie](../src/gospel/kyrie.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Köszönöm, Jézus](../src/gospel/koszonom_jezus.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 2, 4, 10, 12, 19, 21, 27, 33 |
| [Kőrösi Lány](../src/folk/korosi_lany.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [L'Horloge Tourne](../src/pop/lhorloge_tourne.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [L'Important C'Est La Rose](../src/openbook/l/limportant_cest_la_rose.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 5, "D.S. al Coda" at 28, coda at 29 |
| [L'Internationale](../src/folk/linternationale.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [L'Orage](../src/folk/lorage.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [L-O-V-E](../src/openbook/l/l_o_v_e.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [La Bamba](../src/rockbook/ritchie_valens/la_bamba.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [La Bastringue](../src/folk/la_bastringue.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [La Bikina](../src/folk/la_bikina.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 31; Route: segno at 25, "Fine" at 40, "D.S. al Fine" at 56; Endings: repeat end assumed at 56 |
| [La Brabançonne](../src/folk/la_brabanconne.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [La Cachila](../src/openbook/l/la_cachila.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [La Carrière](../src/pop/la_carriere.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 7; No chords |
| [La Comparsa](../src/openbook/l/la_comparsa.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [La Cucaracha](../src/folk/la_cucaracha.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [La Cumparsita](../src/openbook/l/la_cumparsita.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: "(fine)" at 18, "D.C.alfine" at 34 |
| [La Dame Blanche De L'Albarine](../src/pop/la_dame_blanche_de_lalbarine.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [La fille aux cheveux de lin](../src/classical/la_fille_aux_cheveux_de_lin.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, empty final ending after 7; No chords |
| [La Fête De Village](../src/folk/la_fete_de_village.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [La Gloria Eres Tu](../src/openbook/l/la_gloria_eres_tu.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: segno at 5, "FINE" at 39, "D.S. al Fine" at 40 |
| [La Golondrina](../src/folk/la_golondrina.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [La Gota Fria](../src/openbook/l/la_gota_fria.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 31, 63; Route: coda at 44, "D.C. al Coda" at 45, coda at 46; Endings: malformed repeat/ending markup flattened |
| [La Grande Chaine](../src/folk/la_grande_chaine.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [La Grondeuse](../src/folk/la_grondeuse.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [La Javanaise](../src/openbook/l/la_javanaise.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 22 |
| [La Marseillaise](../src/folk/la_marseillaise.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [La Paloma](../src/openbook/l/la_paloma.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [La Più Bella Del Mondo](../src/pop/la_piu_bella_del_mondo.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [La Poule](../src/folk/la_poule.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [La Ronfleuse Gobeil](../src/folk/la_ronfleuse_gobeil.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 6; No chords |
| [La Russe](../src/folk/la_russe.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [La Valse Vénézuélienne](../src/openbook/l/la_valse_venezuelienne.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "D.S. al fine" at 44; No chords |
| [La vie en rose](../src/openbook/l/la_vie_en_rose.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 14, 26, 27; Notice; Page |
| [Lace Covered Window](../src/folk/lace_covered_window.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Lad O'Beirne's Favourite](../src/folk/lad_obeirnes_favourite.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Ladies Step Up To Tea](../src/folk/ladies_step_up_to_tea.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Ladies' Triumph](../src/folk/ladies_triumph.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Lady](../src/pop/lady.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: segno at 3, "To Coda" at 16, "D.S. al Coda" at 24, coda at 26 |
| [Lady Anne Montgomery](../src/folk/lady_anne_montgomery.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Lady In Black](../src/rockbook/uriah_heep/lady_in_black.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 3, 6, 7 |
| [Lady in the Boat](../src/folk/lady_in_the_boat.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Lady Love](../src/pop/lady_love.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "D.C." at 34; Endings: forward repeat assumed at 1 |
| [Lady Madonna](../src/rockbook/beatles/lady_madonna.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 27; Notice; Index |
| [Lady Margaret Stewart](../src/folk/lady_margaret_stewart.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Lady Mary Douglas](../src/folk/lady_mary_douglas.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Lady of Ardross](../src/folk/lady_of_ardross.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 3, 11; Endings: forward repeat assumed at 2 |
| [Lady Of Spain](../src/openbook/l/lady_of_spain.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Lady Of The Lake](../src/folk/lady_of_the_lake.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Lady Sings The Blues](../src/openbook/l/lady_sings_the_blues.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 32; Notice; Page |
| [Lady, Play Your Mandolin](../src/openbook/l/lady_play_your_mandolin.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 20 |
| [Lahaina Luna](../src/folk/lahaina_luna.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Laid](../src/rockbook/james/laid.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 38, 41, 43 |
| [Laington's](../src/folk/laingtons.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Lakodalom Van A Mi Utcánkba](../src/folk/lakodalom_van_a_mi_utcankba.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Lambada (Chorando Se Foi)](../src/pop/lambada_chorando_se_foi.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Lambeth Walk](../src/openbook/l/lambeth_walk.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 19, 25, 43 |
| [Lamplighter's Hornpipe](../src/folk/lamplighters_hornpipe.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Land Der Berge](../src/folk/land_der_berge.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Langstrom's Pony](../src/folk/langstroms_pony.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Lanigan's Ball](../src/folk/lanigans_ball.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Lapi, lapi, cserelapi](../src/folk/lapi_lapi_cserelapi.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Laplace](../src/openbook/l/laplace.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 3; Notice; Index; Ties: 22; Route: coda at 23, coda at 25; Endings: forward repeat assumed at 1 |
| [Laputa Main Theme](../src/pop/laputa_main_theme.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 53; No chords |
| [Largo](../src/classical/largo.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Largo (Going Home)](../src/classical/largo_going_home.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Larry O'Gaff's](../src/folk/larry_ogaffs.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Larry Redican's Bow](../src/folk/larry_redicans_bow.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Larry The Beer Drinker](../src/folk/larry_the_beer_drinker.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Las Chiapanecas](../src/folk/las_chiapanecas.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 40, 56; Ties: 18, 30 |
| [Lass O' Dallogill](../src/folk/lass_o_dallogill.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Lasses Trust In Providence](../src/folk/lasses_trust_in_providence.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 6; No chords |
| [Last Night I Dreamed Of Heaven](../src/country/last_night_i_dreamed_of_heaven.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Last Night I Dreamt That Somebody Loved Me](../src/rockbook/smiths/last_night_i_dreamt_that_somebody_loved_me.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 2, 3, 10, 12, 13, 19, 20, 25, 27, 28 |
| [Last Night On The Back Porch](../src/openbook/l/last_night_on_the_back_porch.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Last Night When We Were Young](../src/openbook/l/last_night_when_we_were_young.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Last Night's Fun](../src/folk/last_nights_fun.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Last Night's Joy](../src/folk/last_nights_joy.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Last Train Home](../src/openbook/l/last_train_home.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "To Coda" at 25, "D.C. al Coda" at 49, coda at 50 |
| [Laudate Dominum](../src/classical/laudate_dominum.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 26, 27, 28; Notice; Index |
| [Laughing On The Outside](../src/openbook/l/laughing_on_the_outside.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 25; Notice; Index |
| [Laughter In The Rain](../src/pop/laughter_in_the_rain.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Lavender Blue](../src/folk/lavender_blue.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Endings: 7 |
| [Lavin's Favourite](../src/folk/lavins_favourite.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 11; No chords |
| [Lay Dee At Dee](../src/folk/lay_dee_at_dee.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Lay Down Beside Me](../src/country/lay_down_beside_me.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Lay Down Your Arms](../src/pop/lay_down_your_arms.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 1, 3, 5, 6, 9, 11, 12, 14, 16, 17, 18; Notice; Index; Route: "Fine" at 10, "D.C. al Fine" at 19 |
| [Lay Your Hands On Me](../src/rockbook/bon_jovi/lay_your_hands_on_me.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 18, "To Coda" at 32, "D.S. al Coda" at 42, coda at 43; Endings: forward repeat assumed at 1; No chords |
| [Layla](../src/rockbook/derek_and_the_dominos/layla.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 2 |
| [Lazy Countryside](../src/country/lazy_countryside.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Lazy River](../src/openbook/l/lazy_river.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Lazybones](../src/openbook/l/lazybones.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Le Chien](../src/pop/le_chien.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Le mille bolle blu](../src/pop/le_mille_bolle_blu.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 25; Notice; Index |
| [Le P'tit Quinquin](../src/folk/le_ptit_quinquin.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "Fine" at 8 |
| [Le Piochat](../src/pop/le_piochat.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 7; No chords |
| [Le Reel Des Jeunes Maries](../src/folk/le_reel_des_jeunes_maries.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Le Sentier De Neige](../src/pop/le_sentier_de_neige.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Le Sud](../src/pop/le_sud.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 1, 2, 15, 19, 21, 22, 25, 26; Notice; Index; Route: segno at 5, "To Coda" at 27, "D.S. al Coda" at 28, coda at 29 |
| [Le Temps des Cerises](../src/folk/le_temps_des_cerises.ly.tera) | Initial 328 | M, S, B | - |
| [Lean Baby](../src/openbook/l/lean_baby.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Leapfrog](../src/folk/leapfrog.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 20, 21; Endings: forward repeat assumed at 2 |
| [Learnin' The Blues](../src/openbook/l/learnin_the_blues.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 56; Notice; Page |
| [Learning To Lean](../src/gospel/learning_to_lean.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Leather Away The Wattle-O](../src/folk/leather_away_the_wattle_o.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Leave Me Alone](../src/pop/leave_me_alone.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Leavin' On My Mind](../src/gospel/leavin_on_my_mind.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 5, 14, 30, 38, 47, 63 |
| [Leaving Lismore](../src/folk/leaving_lismore.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Leaving on a Jet Plane](../src/country/leaving_on_a_jet_plane.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Lelkem Az Urat Dicsérd](../src/gospel/lelkem_az_urat_dicserd.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Lemon Tree](../src/folk/lemon_tree.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Lenn a délibábos Hortobágyon](../src/folk/lenn_a_delibabos_hortobagyon.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 2, "D.C. al Fine" at 6 |
| [Leo](../src/folk/leo.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 5, "Fine" at 20, "D.S. al Fine" at 36 |
| [Les Bicyclettes De Belsize](../src/pop/les_bicyclettes_de_belsize.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Les Bugnes](../src/pop/les_bugnes.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Les Champs-Élysées](../src/pop/les_champs_elysees.ly.tera) | Batch 11 (200) | M, S, B, E | Spacing: 18; Notice; Index |
| [Les Copains D'Abord](../src/folk/les_copains_dabord.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 12; Route: segno at 6, "D.S. al Coda" at 21, coda at 22 |
| [Les Lacs Du Connemara](../src/pop/les_lacs_du_connemara.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: segno at 21, "To Coda" at 44, "D.S. al Coda" at 73, coda at 74 |
| [Les Valseuses](../src/openbook/l/les_valseuses.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Les Vernes](../src/pop/les_vernes.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Leslie's March](../src/folk/leslies_march.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Lester Leaps In](../src/openbook/l/lester_leaps_in.ly.tera) | Initial 328 | M, S, B | Notice |
| [Lesz Maga Jusztis Az Enyém](../src/folk/lesz_maga_jusztis_az_enyem.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Let A Smile Be Your Umbrella](../src/openbook/l/let_a_smile_be_your_umbrella.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Let Every Day Be Christmas In Your Heart](../src/christmas/let_every_day_be_christmas_in_your_heart.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 71 |
| [Let Him Go, Let Him Tarry](../src/folk/let_him_go_let_him_tarry.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Let It Be](../src/rockbook/beatles/let_it_be.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 20; Notice; Index; Ties: 25; Route: segno at 5, "D.S. al Coda m. Wiederholung" at 25, coda at 26 |
| [Let It Be Me](../src/pop/let_it_be_me.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 21; Notice; Index |
| [Let Me Be There](../src/country/let_me_be_there.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: coda at 35 |
| [Let Me Call You Sweetheart](../src/openbook/l/let_me_call_you_sweetheart.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Let Me Entertain You](../src/openbook/l/let_me_entertain_you.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 7, 38; Notice; Page |
| [Let Me Go Lover](../src/openbook/l/let_me_go_lover.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Let Me Kiss You](../src/rockbook/morrissey/let_me_kiss_you.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 3, 6, 8, 12, 22, 29, 32 |
| [Let Me Sing and I'm Happy](../src/openbook/l/let_me_sing_and_im_happy.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14, 18, 19, 22, 23, 24, 25, 26, 27, 28, 29, 30; Notice; Page |
| [Let Me Touch Him](../src/gospel/let_me_touch_him.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 14, 46, 78 |
| [Let Me Try Again](../src/openbook/l/let_me_try_again.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 29 |
| [Let The Dew Of Heaven](../src/gospel/let_the_dew_of_heaven.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Let The People Sing](../src/openbook/l/let_the_people_sing.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Let The Rest Of The World Go By](../src/openbook/l/let_the_rest_of_the_world_go_by.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Let There Be Peace On Earth](../src/gospel/let_there_be_peace_on_earth.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Let Us Break Bread Together](../src/gospel/let_us_break_bread_together.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Let's Do It (Let's Fall in Love)](../src/openbook/l/lets_do_it_lets_fall_in_love.ly.tera) | Initial 328 | M, S, B | - |
| [Let's Face The Music And Dance](../src/openbook/l/lets_face_the_music_and_dance.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 13, 55, 56, 57; Notice; Page |
| [Let's Get Lost](../src/openbook/l/lets_get_lost.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 25, 42; Notice; Page |
| [Let's Go Fly A Kite](../src/openbook/l/lets_go_fly_a_kite.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Let's Have An Old Fashioned Christmas](../src/christmas/lets_have_an_old_fashioned_christmas.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 23, 31; Notice; Index; Endings: 31 |
| [Let's Just Praise The Lord](../src/gospel/lets_just_praise_the_lord.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Let's Misbehave](../src/openbook/l/lets_misbehave.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 16, 32, 34; Notice; Index |
| [Let's Take An Old Fashioned Walk](../src/openbook/l/lets_take_an_old_fashioned_walk.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Let's Take the Long Way Home](../src/openbook/l/lets_take_the_long_way_home.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Let's Twist Again](../src/rockbook/chubby_checker/lets_twist_again.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 7 |
| [Levantine's Barrel](../src/folk/levantines_barrel.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Leveles a május](../src/folk/leveles_a_majus.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Levi Jackson](../src/folk/levi_jackson.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Lewis Proudlock's](../src/folk/lewis_proudlocks.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Li'l Red Riding Hood](../src/pop/lil_red_riding_hood.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: "D.C." at 17 |
| [Liberty](../src/folk/liberty.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 1, forward repeat assumed at 9 |
| [Licorice](../src/rockbook/colbert/licorice.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 43 |
| [Liebe Ohne Leiden](../src/pop/liebe_ohne_leiden.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Liebestraum](../src/classical/liebestraum.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Lief Klein Konijntje](../src/folk/lief_klein_konijntje.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Lieutenant Maguire's](../src/folk/lieutenant_maguires.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Life Is All Chequered](../src/folk/life_is_all_chequered.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Life Is So Peculiar](../src/openbook/l/life_is_so_peculiar.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 2, 9, 18, 25; Notice; Index |
| [Life's Railway to Heaven](../src/gospel/lifes_railway_to_heaven.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Light And Airy](../src/folk/light_and_airy.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Light Music Work No. 1](../src/pop/light_music_work_no_1.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Light Music Work No. 2](../src/classical/light_music_work_no_2.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Light Music Work No. 3](../src/pop/light_music_work_no_3.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Light Music Work No. 4](../src/classical/light_music_work_no_4.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Lighters](../src/pop/lighters.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Lighthouse](../src/pop/lighthouse.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 9, 10; Endings: malformed repeat/ending markup flattened |
| [Like A Hobo](../src/pop/like_a_hobo.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Like A Lover](../src/openbook/l/like_a_lover.ly.tera) | Initial 328 | M, S, B | Notice |
| [Like A Sad Song](../src/country/like_a_sad_song.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Like A Shepherd](../src/gospel/like_a_shepherd.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Like I Do](../src/classical/like_i_do.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Lili Marleen](../src/folk/lili_marleen.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Lillibullero](../src/folk/lillibullero.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Lily Of Laguna](../src/openbook/l/lily_of_laguna.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Lily The Pink](../src/folk/lily_the_pink.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 17 |
| [Limehouse Blues](../src/openbook/l/limehouse_blues.ly.tera) | Initial 328 | M, S, B | - |
| [Linda](../src/openbook/l/linda.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Linhope Loup](../src/folk/linhope_loup.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Linus and Lucy](../src/openbook/l/linus_and_lucy.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 24, "To Coda" at 36, "D.S. al Coda" at 54, coda at 55 |
| [Lipstick On Your Collar](../src/pop/lipstick_on_your_collar.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Listen Here](../src/openbook/l/listen_here.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 30; Notice; Page |
| [Listen To The Mocking Bird](../src/folk/listen_to_the_mocking_bird.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 6 |
| [Little Annie Rooney](../src/openbook/l/little_annie_rooney.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Little April Shower](../src/openbook/l/little_april_shower.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Little Arrows](../src/pop/little_arrows.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "D.S.a.Coda" at 48; Endings: 45 |
| [Little B's Poem](../src/openbook/l/little_bs_poem.ly.tera) | Initial 328 | M, S, B | Notice |
| [Little Boxes](../src/folk/little_boxes.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 17, 38 |
| [Little Burnt Potato](../src/folk/little_burnt_potato.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Little Curly Hair In A High Chair](../src/openbook/l/little_curly_hair_in_a_high_chair.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 7 |
| [Little Devil](../src/pop/little_devil.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 46; Endings: 19 |
| [Little Donald In The Pigpen](../src/folk/little_donald_in_the_pigpen.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Little Donkey](../src/christmas/little_donkey.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "CODA (after final chorus)" at 25 |
| [Little Green Apples](../src/pop/little_green_apples.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Little Grey Home In The West](../src/openbook/l/little_grey_home_in_the_west.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 31 |
| [Little is Much When God is In It](../src/gospel/little_is_much_when_god_is_in_it.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Little Johnnie's Hame](../src/folk/little_johnnies_hame.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Little Ole Wine Drinker Me](../src/country/little_ole_wine_drinker_me.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 45, 49, 53, 57, 65 |
| [Little Red Waggon](../src/folk/little_red_waggon.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Little Rootie Tootie](../src/openbook/l/little_rootie_tootie.ly.tera) | Initial 328 | M, S, B | Notice |
| [Little Sir Echo](../src/openbook/l/little_sir_echo.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Little Things Mean A Lot](../src/pop/little_things_mean_a_lot.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 4, 8, 16, 40, 41; Notice; Index |
| [Little Town In The Ould County Down](../src/openbook/l/little_town_in_the_ould_county_down.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 45; Ties: 47 |
| [Little White Lies](../src/openbook/l/little_white_lies.ly.tera) | Initial 328 | M, S, B | Spacing: 33 |
| [Live Country](../src/folk/live_country.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Live For Life](../src/openbook/l/live_for_life.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: 15, 51 |
| [Lively Tim](../src/folk/lively_tim.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Liverpool Hornpipe](../src/folk/liverpool_hornpipe.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Livin' la Vida Loca](../src/pop/livin_la_vida_loca.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 29, coda at 57, segno at 67, coda at 68, "coda" at 68; Endings: malformed repeat/ending markup flattened |
| [Livin' On A Prayer](../src/rockbook/bon_jovi/livin_on_a_prayer.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Living Doll](../src/pop/living_doll.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 2, "Fine" at 15, "D.C. al Fine" at 25 |
| [Living for the City](../src/pop/living_for_the_city.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened; No chords |
| [Living Next Door To Alice](../src/pop/living_next_door_to_alice.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 29, "D.S. al Coda" at 46, coda at 47 |
| [Liza (All the Clouds'll Roll Away)](../src/openbook/l/liza_all_the_cloudsll_roll_away.ly.tera) | Initial 328 | M, S, B | Spacing: 15, 16, 18, 22, 26, 30, 34, 35, 38, 39, 46, 50 |
| [Llanover Reel](../src/folk/llanover_reel.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 1, forward repeat assumed at 9 |
| [Lloyd of Binghampton](../src/folk/lloyd_of_binghampton.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Lo, How A Rose E'er Blooming](../src/christmas/lo_how_a_rose_eer_blooming.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 3, 8, 9, 14, 16; Notice; Index |
| [Loch Earn](../src/folk/loch_earn.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Loch Lomond](../src/folk/loch_lomond.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Loch Tay Boat Song](../src/folk/loch_tay_boat_song.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Lochiel's Awa' Tae France](../src/folk/lochiels_awa_tae_france.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Loeende Klokken](../src/pop/loeende_klokken.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Loftus Jones](../src/folk/loftus_jones.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Log Cabin](../src/folk/log_cabin.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Logie O'Buchan](../src/folk/logie_obuchan.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Lollipop](../src/pop/lollipop.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 1, "Fine" at 26, "D.S. al Fine" at 34; Endings: forward repeat assumed at 1, backward repeat assumed at 24 |
| [Lollipops And Roses](../src/openbook/l/lollipops_and_roses.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 15, coda at 16, "D.C. al Coda" at 32, coda at 33, "Coda" at 33 |
| [Lomanach Cross](../src/folk/lomanach_cross.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [London](../src/folk/london.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 1, forward repeat assumed at 9 |
| [Londonban, Hej](../src/folk/londonban_hej.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Lonely Boy](../src/pop/lonely_boy.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 6, 10, 15, 24, 28, 42, 46; Notice; Index |
| [Lonely Street](../src/country/lonely_street.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Lonesome Town](../src/pop/lonesome_town.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 1, 2, 3, 4, 20, 24, 36, 48, 64; Notice; Index |
| [Long Cool Woman (In A Black Dress)](../src/rockbook/hollies/long_cool_woman_in_a_black_dress.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 35 |
| [Long Long Ago](../src/folk/long_long_ago.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Long Train Runnin'](../src/rockbook/doobie_brothers/long_train_runnin.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Long, Long And Lonely Nights](../src/pop/long_long_and_lonely_nights.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 6, 7, 30, 46, 48; Notice; Index |
| [Longer](../src/pop/longer.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Longfellow Serenade](../src/pop/longfellow_serenade.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Lonnie's Lament](../src/openbook/l/lonnies_lament.ly.tera) | Initial 328 | M, S, B, A, E | Notice |
| [Look Around](../src/pop/look_around.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 19, "To Coda" at 47, "D.S. al Coda" at 49, coda at 50; Endings: forward repeat assumed at 1 |
| [Look For Me](../src/gospel/look_for_me.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 6, 15, 21, 23, 27, 38, 47, 53, 55, 59 |
| [Look To The Rainbow](../src/openbook/l/look_to_the_rainbow.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Look To Your Heart](../src/openbook/l/look_to_your_heart.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 35; Notice; Index |
| [Look What You've Done](../src/pop/look_what_youve_done.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Lookin' For Love](../src/openbook/l/lookin_for_love.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Looking For A City](../src/gospel/looking_for_a_city.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Looking For Space](../src/country/looking_for_space.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Looking Through Your Eyes](../src/pop/looking_through_your_eyes.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 16, 28, 54; Notice; Index; Endings: 25, 27 |
| [Lord Gordon's](../src/folk/lord_gordons.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Lord Inchiquin](../src/folk/lord_inchiquin.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Lord Lovat's Lament](../src/folk/lord_lovats_lament.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Lord Mayo](../src/folk/lord_mayo.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Lord McDonald's](../src/folk/lord_mcdonalds.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Lord Moira](../src/folk/lord_moira.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Lord Seaforth](../src/folk/lord_seaforth.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Lord Wellington](../src/folk/lord_wellington.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Lord, I Lift Your Name on High](../src/gospel/lord_i_lift_your_name_on_high.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 3, 5, 7, 15; Notice; Index |
| [Lord, I'm Coming Home](../src/gospel/lord_im_coming_home.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Lord, Send Me](../src/gospel/lord_send_me.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Lord, We Praise You](../src/gospel/lord_we_praise_you.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Losing You](../src/pop/losing_you.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Lost](../src/openbook/l/lost.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: segno at 17, to coda at 24, D.S. at 39, coda at 40 |
| [Lost Indian](../src/folk/lost_indian.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Lost Woods](../src/pop/lost_woods.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 15, 16; No chords |
| [Lothian Scottish](../src/folk/lothian_scottish.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Lotus Blossom](../src/openbook/l/lotus_blossom.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Louis Waltz](../src/folk/louis_waltz.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Louisburg](../src/folk/louisburg.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Louise](../src/openbook/l/louise.ly.tera) | Initial 328 | M, S, B | Spacing: 16 |
| [Lovacska Polka](../src/folk/lovacska_polka.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Love (Can Make You Happy)](../src/pop/love_can_make_you_happy.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Love Affair](../src/pop/love_affair.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Love And Marriage](../src/openbook/l/love_and_marriage.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Love Changes Everything](../src/openbook/l/love_changes_everything.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 19 |
| [Love Crucified Arose](../src/gospel/love_crucified_arose.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 12, 30 |
| [Love Grew Where The Blood Fell](../src/gospel/love_grew_where_the_blood_fell.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Love Hurts](../src/rockbook/everly_brothers/love_hurts.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Love In Bloom](../src/openbook/l/love_in_bloom.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 31 |
| [Love Is A Beautiful Song](../src/pop/love_is_a_beautiful_song.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Love Is A Losing Game](../src/pop/love_is_a_losing_game.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Love Is A Many Splendored Thing](../src/openbook/l/love_is_a_many_splendored_thing.ly.tera) | Initial 328 | M, S, B | - |
| [Love Is All We Need](../src/openbook/l/love_is_all_we_need.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 16, 27; Notice; Index |
| [Love Is Blue](../src/openbook/l/love_is_blue.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Love Is In The Air](../src/pop/love_is_in_the_air.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Love Is Just Around The Corner](../src/openbook/l/love_is_just_around_the_corner.ly.tera) | Initial 328 | M, S, B | Spacing: 6, 14, 32; Notice |
| [Love Is My Reason](../src/pop/love_is_my_reason.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 34, "D.C. al Fine" at 66; Endings: malformed repeat/ending markup flattened |
| [Love Is Strange](../src/pop/love_is_strange.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Love Is The Drug](../src/rockbook/roxy_music/love_is_the_drug.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 38, 42 |
| [Love Is The Sweetest Thing](../src/openbook/l/love_is_the_sweetest_thing.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 24; Notice; Page |
| [Love Is The Tender Trap](../src/openbook/l/love_is_the_tender_trap.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 24; Notice; Index |
| [Love Letters](../src/openbook/l/love_letters.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 12, 16, 24, 31; Notice; Page |
| [Love Letters In The Sand](../src/openbook/l/love_letters_in_the_sand.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Love Look Away](../src/openbook/l/love_look_away.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Love Makes The World Go Round](../src/openbook/l/love_makes_the_world_go_round.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Love Me](../src/pop/love_me.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 41; Endings: malformed repeat/ending markup flattened |
| [Love Me Do](../src/rockbook/beatles/love_me_do.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Love Me Or Leave Me](../src/openbook/l/love_me_or_leave_me.ly.tera) | Initial 328 | M, S, B | Spacing: 15, 24, 32, 33 |
| [Love Me Tender](../src/openbook/l/love_me_tender.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Love Me Tonight](../src/pop/love_me_tonight.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 73 |
| [Love Me With All Of Your Heart](../src/pop/love_me_with_all_of_your_heart.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Love Of My Life](../src/openbook/l/love_of_my_life.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 24, 32; Notice; Index |
| [Love Potion Number Nine](../src/pop/love_potion_number_nine.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 11; Ties: 9 |
| [Love Sends A Little Gift Of Roses](../src/openbook/l/love_sends_a_little_gift_of_roses.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Love Song](../src/pop/love_song.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 19, 43; Notice; Index; Ties: 92; Route: segno at 29, coda at 38, coda at 39, coda at 71, coda at 96; Endings: forward repeat assumed at 1 |
| [Love Story](../src/openbook/l/love_story.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Love Will Find A Way](../src/openbook/l/love_will_find_a_way.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Love Will Keep Us Together](../src/pop/love_will_keep_us_together.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 16, "D.C. al Coda" at 32, coda at 34; Endings: forward repeat assumed at 1 |
| [Love With the Proper Stranger](../src/openbook/l/love_with_the_proper_stranger.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 18, 26; Notice; Index |
| [Love You Madly](../src/openbook/l/love_you_madly.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Love's Been Good To Me](../src/country/loves_been_good_to_me.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 29; Notice; Index; Route: "Fine" at 16, "D.C. al Fine" at 34; Endings: forward repeat assumed at 1 |
| [Love's Last Word Is Spoken](../src/openbook/l/loves_last_word_is_spoken.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Love's Old Sweet Song](../src/folk/loves_old_sweet_song.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 13; Notice; Index |
| [Love's Theme](../src/pop/loves_theme.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Love, Here Is My Heart](../src/openbook/l/love_here_is_my_heart.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Love, You Didn't Do Right By Me](../src/openbook/l/love_you_didnt_do_right_by_me.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 15, 29; Notice; Index |
| [Lovely Hula Hands](../src/openbook/l/lovely_hula_hands.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Lovely Lady](../src/openbook/l/lovely_lady.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Lovely To Look At](../src/openbook/l/lovely_to_look_at.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 15; Notice; Page |
| [Lover](../src/openbook/l/lover.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Lover, Come Back To Me](../src/openbook/l/lover_come_back_to_me.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Lovers In Japan](../src/rockbook/coldplay/lovers_in_japan.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 25, "To Coda" at 82, "D.S. al Coda" at 98, coda at 99; Endings: forward repeat assumed at 1 |
| [Lovesick Blues](../src/country/lovesick_blues.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 12 |
| [Loving You](../src/rockbook/elvis_presley/loving_you.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 32; Notice; Index; Endings: backward repeat assumed at 32 |
| [Lucille](../src/country/lucille.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "D.S.alCoda" at 57, "Coda" at 60; Endings: 30, 33 |
| [Luck Be A Lady](../src/openbook/l/luck_be_a_lady.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Luckenbach, Texas](../src/country/luckenbach_texas.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 14, "D.S." at 47 |
| [Lucky In Love](../src/folk/lucky_in_love.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Lucky Lips](../src/pop/lucky_lips.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; Ties: 15 |
| [Lucky to Be Me](../src/openbook/l/lucky_to_be_me.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Lucy Campbell](../src/folk/lucy_campbell.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Lucy Farr's](../src/folk/lucy_farrs.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Lucy's Fling](../src/folk/lucys_fling.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [Lullaby (Wiegenlied)](../src/classical/lullaby_wiegenlied.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Lullaby In Ragtime](../src/openbook/l/lullaby_in_ragtime.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 17; Notice; Index |
| [Lullabye (Goodnight, My Angel)](../src/rockbook/billy_joel/lullabye_goodnight_my_angel.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Ties: 38, 46 |
| [Lulu's Back in Town](../src/openbook/l/lulus_back_in_town.ly.tera) | Initial 328 | M, S, B | Spacing: 17; Notice |
| [Látod-E Babám](../src/folk/latod_e_babam.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 8, "D.C. al Fine" at 16; Endings: forward repeat assumed at 1 |
| [Láttál-E Már Valaha](../src/folk/lattal_e_mar_valaha.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [M-O-T-H-E-R](../src/openbook/m/m_o_t_h_e_r.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 11, 15, 23, 27; Notice; Index; Endings: 31 |
| [M.T.B.](../src/folk/m_t_b.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Ma Cherie](../src/pop/ma_cherie.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Ma Come Balli Bella Bimba](../src/folk/ma_come_balli_bella_bimba.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: segno at 2, "Fine" at 17, "D.S. al Fine" at 25 |
| [Ma he's making eyes at me](../src/openbook/m/ma_hes_making_eyes_at_me.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Ma première guitare](../src/openbook/m/ma_premiere_guitare.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Mabel](../src/openbook/m/mabel.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Mac Cabe](../src/folk/mac_cabe.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Mac's Fancy](../src/folk/macs_fancy.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [MacDonald's Jig](../src/folk/macdonalds_jig.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Macedonian Oro](../src/folk/macedonian_oro.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Macjo](../src/folk/macjo.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 3, 7; Notice; Index |
| [MacLaine Of Loch Buie](../src/folk/maclaine_of_loch_buie.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [MacNamara's Band](../src/openbook/m/macnamaras_band.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Macpherson's Rant](../src/folk/macphersons_rant.ly.tera) | Batch 24 (400) | M, S, B, E | Ties: 3, 4, 7, 8, 10, 11, 12, 14, 15, 16; No chords |
| [Mad World](../src/pop/mad_world.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Madame Maxwell](../src/folk/madame_maxwell.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Madame Neruda](../src/folk/madame_neruda.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Mademoiselle De Paris](../src/openbook/m/mademoiselle_de_paris.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Mademoiselle From Armentieres](../src/folk/mademoiselle_from_armentieres.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Maggie Cameron](../src/folk/maggie_cameron.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Maggie In The Woods](../src/folk/maggie_in_the_woods.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Maggie O' Ham](../src/folk/maggie_o_ham.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Maggie On The Shore](../src/folk/maggie_on_the_shore.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Maggie's Favourite](../src/folk/maggies_favourite.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Magic Is The Moonlight](../src/openbook/m/magic_is_the_moonlight.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 12, 24, 32, 34; Notice; Page |
| [Magic Moments](../src/pop/magic_moments.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Mai](../src/classical/mai.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 33 |
| [Maid of GlenConnel](../src/folk/maid_of_glenconnel.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Maidhc Dainín Ó Sé](../src/folk/maidhc_dainin_o_se.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Mairi Bhan Og](../src/folk/mairi_bhan_og.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Mairi's Wedding](../src/folk/mairis_wedding.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Mairzy Doats](../src/openbook/m/mairzy_doats.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Majesty](../src/gospel/majesty.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 20 |
| [Major Mackie](../src/folk/major_mackie.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Major Moran's](../src/folk/major_morans.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Major O'Flacherty](../src/folk/major_oflacherty.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Make Believe](../src/openbook/m/make_believe.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Make It Easy On Yourself](../src/openbook/m/make_it_easy_on_yourself.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Make Me A Channel Of Your Peace](../src/gospel/make_me_a_channel_of_your_peace.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 17, 25; Notice; Index; Endings: forward repeat assumed at 1 |
| [Make Me Your Baby](../src/pop/make_me_your_baby.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 5, 7, 9, 11, 18, 20, 23, 25, 27, 29 |
| [Make The World Go Away](../src/openbook/m/make_the_world_go_away.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Make The World Your Own](../src/openbook/m/make_the_world_your_own.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Makin' Whoopee](../src/openbook/m/makin_whoopee.ly.tera) | Initial 328 | M, S, B | Spacing: 19; Route: segno at 2 |
| [Mala Femmena](../src/openbook/m/mala_femmena.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 15; Notice; Page |
| [Malcolm Finlay](../src/folk/malcolm_finlay.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Maloney's Wife](../src/folk/maloneys_wife.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 10, forward repeat assumed at 20; No chords |
| [Mam'selle](../src/openbook/m/mamselle.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Mama From The Train](../src/country/mama_from_the_train.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Mama's Pet](../src/folk/mamas_pet.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Mamacita](../src/openbook/m/mamacita.ly.tera) | Initial 328 | M, S, B | - |
| [Mambo Inn](../src/openbook/m/mambo_inn.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Mambo Italiano](../src/pop/mambo_italiano.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Mame](../src/openbook/m/mame.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 7, 16, 35, 36; Notice; Page; Ties: 22 |
| [Mamma](../src/openbook/m/mamma.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Mamma El Bajon](../src/pop/mamma_el_bajon.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 1, "Fine" at 4, coda at 19, segno at 21, coda at 22, segno at 30 |
| [Mamma Mia](../src/pop/mamma_mia.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Mammy Blue](../src/pop/mammy_blue.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Man Of Constant Sorrow](../src/folk/man_of_constant_sorrow.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Man Of La Mancha](../src/openbook/m/man_of_la_mancha.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 40; Notice; Index; Endings: 34 |
| [Manana](../src/openbook/m/manana.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 24; Ties: 23 |
| [Manchester](../src/folk/manchester.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Mandolinen in Nicosia](../src/pop/mandolinen_in_nicosia.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: coda at 28, coda at 43 |
| [Mandolins In The Moonlight](../src/openbook/m/mandolins_in_the_moonlight.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Mandy](../src/openbook/m/mandy.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 5, to coda at 15, D.S. at 27, coda at 28 |
| [Manhattan Serenade](../src/openbook/m/manhattan_serenade.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 16, 28, 31, 32, 33; Notice; Index; Endings: 31 |
| [Manoir De Mes Rêves](../src/openbook/m/manoir_de_mes_reves.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Mansion Over the Hilltop](../src/gospel/mansion_over_the_hilltop.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 37, 69, 85 |
| [Manu Rere](../src/folk/manu_rere.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Many A Wild Night](../src/folk/many_a_wild_night.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Many Times](../src/openbook/m/many_times.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Maori Battalion](../src/folk/maori_battalion.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Maple Leaf Jig](../src/folk/maple_leaf_jig.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Maple Sugar](../src/folk/maple_sugar.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [March Of The Kings Of Laois](../src/folk/march_of_the_kings_of_laois.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [Marcheta](../src/openbook/m/marcheta.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Marching Through Georgia](../src/folk/marching_through_georgia.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Marco's](../src/folk/marcos.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Margaritaville](../src/rockbook/jimmy_buffett/margaritaville.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Maria](../src/openbook/m/maria.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Maria Elena](../src/openbook/m/maria_elena.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 24, 32; Notice; Page; Endings: 32 |
| [Marianne](../src/folk/marianne.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Endings: 31 |
| [Marie](../src/openbook/m/marie.ly.tera) | Initial 328 | M, S, B | - |
| [Marietje](../src/folk/marietje.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 5, segno at 38, "Fine" at 50, segno at 51 |
| [Marina](../src/pop/marina.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 2 |
| [Marmaduke's Hornpipe](../src/folk/marmadukes_hornpipe.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Marquis of Lorne](../src/folk/marquis_of_lorne.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Mars Needs Woman](../src/rockbook/novastar/mars_needs_woman.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 16, 32; Notice; Index |
| [Marta](../src/openbook/m/marta.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Martha Polka](../src/folk/martha_polka.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Martin Ansboro's](../src/folk/martin_ansboros.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [Martin O'Connor's](../src/folk/martin_oconnors.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Martin Rochford's](../src/folk/martin_rochfords.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Martin Wynne's](../src/folk/martin_wynnes.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Mary Brennan's Favourite](../src/folk/mary_brennans_favourite.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Mary Did You Know](../src/christmas/mary_did_you_know.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 5, "3rd Time To Coda" at 18, coda at 19, "D.S. al Coda" at 38, coda at 39; Endings: forward repeat assumed at 1 |
| [Mary Grace](../src/folk/mary_grace.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Mary in the Morning](../src/pop/mary_in_the_morning.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "D.C. al Fine" at 34; Endings: malformed repeat/ending markup flattened |
| [Mary Lou](../src/openbook/m/mary_lou.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Mary McMahon](../src/folk/mary_mcmahon.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Mary Morison](../src/folk/mary_morison.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Mary O' The Wisp](../src/folk/mary_o_the_wisp.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Mary O'Neill's](../src/folk/mary_oneills.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Mary O'Neill's Fancy](../src/folk/mary_oneills_fancy.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Mary Rose](../src/folk/mary_rose.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Mary Scott, Flower Of Yarrow](../src/folk/mary_scott_flower_of_yarrow.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Mary Young And Fair](../src/folk/mary_young_and_fair.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Mary's A Grand Old Name](../src/openbook/m/marys_a_grand_old_name.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Mary's Boy Child](../src/christmas/marys_boy_child.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 16, 24, 49, 57, 82, 90; Notice; Index |
| [Mas Que Nada](../src/openbook/m/mas_que_nada.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Mashiach](../src/gospel/mashiach.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 13; Route: segno at 17, coda at 43, "D.S. al Coda" at 43, coda at 44; Endings: malformed repeat/ending markup flattened |
| [Mason's Apron](../src/folk/masons_apron.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Massachusetts (The Lights Went Out)](../src/pop/massachusetts_the_lights_went_out.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Massacre of Glencoe](../src/folk/massacre_of_glencoe.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "Fine" at 16; Ties: 16 |
| [Master Crowley's](../src/folk/master_crowleys.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Master McDermott's](../src/folk/master_mcdermotts.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Master Of The Wind](../src/gospel/master_of_the_wind.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Matchmaker](../src/openbook/m/matchmaker.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Material Girl](../src/pop/material_girl.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 7, 8, 11 |
| [Matilda, Matilda](../src/folk/matilda_matilda.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "Fine" at 19 |
| [Matt Peoples'](../src/folk/matt_peoples.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Maud Millar](../src/folk/maud_millar.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Maxwell's Silver Hammer](../src/rockbook/beatles/maxwells_silver_hammer.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [May I Have The Next Dream With You](../src/openbook/m/may_i_have_the_next_dream_with_you.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 35 |
| [May It Be](../src/pop/may_it_be.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [May The Good Lord Bless And Keep You](../src/gospel/may_the_good_lord_bless_and_keep_you.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [May You Always](../src/openbook/m/may_you_always.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [May You Never Be Alone](../src/country/may_you_never_be_alone.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Maybe](../src/openbook/m/maybe.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 7, 23, 31; Notice; Index |
| [Maybe An Angel](../src/rockbook/heather_nova/maybe_an_angel.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 42; Notice; Index |
| [Maybe It's Because I'm A Londoner](../src/folk/maybe_its_because_im_a_londoner.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Maybe This Time](../src/openbook/m/maybe_this_time.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 32, 36, 49; Notice; Index |
| [Maybe You'll Be There](../src/openbook/m/maybe_youll_be_there.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 9, 11, 13, 15, 17, 19, 21, 23, 35, 37, 39, 41, 42; Notice; Index |
| [Maybellene](../src/rockbook/chuck_berry/maybellene.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 27; Notice; Index; Route: segno at 2, "Fine" at 15, "D.S. al Fine" at 27; Endings: malformed repeat/ending markup flattened |
| [Mazurka La Pleau](../src/folk/mazurka_la_pleau.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [McDonagh's](../src/folk/mcdonaghs.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [McElroy's Fancy](../src/folk/mcelroys_fancy.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 3, 4; Endings: forward repeat assumed at 1 |
| [McFadden's Handsome Daughter](../src/folk/mcfaddens_handsome_daughter.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [McGettrick's](../src/folk/mcgettricks.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [McGoldrick's](../src/folk/mcgoldricks.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [McGovern's Favourite](../src/folk/mcgoverns_favourite.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [McHugh's](../src/folk/mchughs.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [McMahon's Fancy](../src/folk/mcmahons_fancy.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [McNamara's](../src/folk/mcnamaras.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Me And Bobby McGee](../src/rockbook/janis_joplin/me_and_bobby_mcgee.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Me And God](../src/gospel/me_and_god.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 14, 16, 17, 19, 41, 47 |
| [Me And My Broken Heart](../src/country/me_and_my_broken_heart.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, forward repeat assumed at 2 |
| [Me And My Shadow](../src/openbook/m/me_and_my_shadow.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Mecca](../src/pop/mecca.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Meet Me At The Equinox](../src/rockbook/death_cab_for_cutie/meet_me_at_the_equinox.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 19, 23, 27, 47, 51, 55, 59, 61, 64, 68, 72; Endings: forward repeat assumed at 24, forward repeat assumed at 29 |
| [Meet Me In No Special Place](../src/openbook/m/meet_me_in_no_special_place.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 26; Route: coda at 35 |
| [Meet Me In St. Louis, Louis](../src/openbook/m/meet_me_in_st_louis_louis.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Meet Me Tonight In Dreamland](../src/openbook/m/meet_me_tonight_in_dreamland.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Meet The Flintstones](../src/openbook/m/meet_the_flintstones.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Meggy's Foot](../src/folk/meggys_foot.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Meghalt A Baro](../src/folk/meghalt_a_baro.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Megindult A Vonat](../src/folk/megindult_a_vonat.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1 |
| [Megjött Már A Fecskemadár](../src/folk/megjott_mar_a_fecskemadar.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1 |
| [Megkötöm Lovamat](../src/folk/megkotom_lovamat.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Megszentelt Kenyér](../src/gospel/megszentelt_kenyer.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Megy a gőzös](../src/folk/megy_a_gozos.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Megyen Mar A Hajnalcsillag](../src/folk/megyen_mar_a_hajnalcsillag.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "Fine" at 2, "D.C. al Fine" at 6 |
| [Mein Vater war ein Wandersmann (The Happy Wanderer)](../src/folk/mein_vater_war_ein_wandersmann_the_happy_wanderer.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 3, 4, 9, 14, 15, 26, 32; Notice; Index |
| [Melancholy Serenade](../src/openbook/m/melancholy_serenade.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Melange](../src/folk/melange.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Mele Kalikimaka](../src/christmas/mele_kalikimaka.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Mellow Yellow](../src/rockbook/donovan/mellow_yellow.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "To Coda" at 29, "D.S. al Coda" at 34, coda at 35; Endings: malformed repeat/ending markup flattened |
| [Melodia](../src/pop/melodia.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 20, 29, 31, 37, 38, 41, 42, 45, 46, 47, 48, 49, 50, 62; Endings: empty final ending after 68, 35 |
| [Melodie D'Amour](../src/openbook/m/melodie_damour.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: "fine" at 17 |
| [Melody For Two](../src/openbook/m/melody_for_two.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 7, 8, 11, 12, 16; Notice; Index; Ties: 6; Route: "fine" at 9, "D.C. al fine" at 17; Endings: forward repeat assumed at 1 |
| [Melody In F](../src/classical/melody_in_f.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 15 |
| [Melody Of Love](../src/openbook/m/melody_of_love.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Memories](../src/openbook/m/memories.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 4; Notice; Page |
| [Memories Are Made Of This](../src/openbook/m/memories_are_made_of_this.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Memories Of Ballymote](../src/folk/memories_of_ballymote.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Memory Lane](../src/openbook/m/memory_lane.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Memphis Blues](../src/openbook/m/memphis_blues.ly.tera) | Initial 328 | M, S, B | - |
| [Menjetek Be Kapuin](../src/gospel/menjetek_be_kapuin.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Mennybol Az Angyal](../src/christmas/mennybol_az_angyal.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Merrily Kiss The Quaker](../src/folk/merrily_kiss_the_quaker.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Merry Blacksmith](../src/folk/merry_blacksmith.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Merry Christmas Darling](../src/christmas/merry_christmas_darling.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 16, 42; Notice; Index; Route: segno at 25, "To Coda" at 38, "D.S. al Coda" at 40, coda at 41 |
| [Merry Month of May](../src/folk/merry_month_of_may.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Merry Widow Waltz](../src/classical/merry_widow_waltz.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 5, "Fine" at 37, "D.S. al Fine" at 92; Endings: malformed repeat/ending markup flattened |
| [Merry, Merry Christmas To You](../src/christmas/merry_merry_christmas_to_you.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 1, "To Coda" at 28, "D.S. al Coda" at 48, coda at 49 |
| [Message in a Bottle](../src/rockbook/sting/message_in_a_bottle.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 5, "To Coda" at 36, "D.S. al Coda" at 44, coda at 45; Endings: malformed repeat/ending markup flattened |
| [Mestereknek Mestere](../src/gospel/mestereknek_mestere.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 2, "D.C. al Fine" at 8 |
| [Mesék Mátyás Királyról](../src/folk/mesek_matyas_kiralyrol.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Met De Vlam In De Pijp](../src/country/met_de_vlam_in_de_pijp.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 2, "Fine" at 18, "D.S. al Fine" at 38 |
| [Meteor Shower](../src/pop/meteor_shower.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Metsäkukkia](../src/folk/metsakukkia.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Metti, una sera a cena](../src/pop/metti_una_sera_a_cena.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 53, 55, 57, 59, 61, 63, 65, 67 |
| [Mexicali Rose](../src/country/mexicali_rose.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Mexican Hat Dance](../src/folk/mexican_hat_dance.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 10, coda at 23, segno at 33, coda at 34 |
| [Mexican Waltz](../src/folk/mexican_waltz.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Mexico](../src/pop/mexico.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 9, 25, 55; Route: coda at 102, segno at 104, coda at 105 |
| [Mexico en la piel](../src/pop/mexico_en_la_piel.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Mi Casa, Su Casa](../src/openbook/m/mi_casa_su_casa.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Mi Compañera](../src/openbook/m/mi_companera.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "D.C." at 32 |
| [Mi Mi Mi Mi Mi Mi Mi](../src/folk/mi_mi_mi_mi_mi_mi_mi.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 5, "D.C. al Fine" at 13 |
| [Mi Piso](../src/openbook/m/mi_piso.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Michael](../src/pop/michael.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Michael Gorman's](../src/folk/michael_gormans.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Michael Russell's](../src/folk/michael_russells.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 6 |
| [Michael Turner's](../src/folk/michael_turners.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Michael's Theme](../src/pop/michaels_theme.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 4, 8, 12, 20, 24, 28, 32, 36; Notice; Index |
| [Michelle](../src/openbook/m/michelle.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 38; Notice; Page; Route: segno at 13, to coda at 22, coda at 28 |
| [Micimackó](../src/folk/micimacko.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Mick Duggan's](../src/folk/mick_duggans.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Mick Finn's](../src/folk/mick_finns.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Mickey](../src/openbook/m/mickey.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Mickey Callaghan's Fancy](../src/folk/mickey_callaghans_fancy.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Mickey Doherty's](../src/folk/mickey_dohertys.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Midnight Mood](../src/openbook/m/midnight_mood.ly.tera) | Initial 328 | M, S, B | Notice; Route: Fine at 23 |
| [Midnight Train to Georgia](../src/pop/midnight_train_to_georgia.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: segno at 16, "To Coda" at 31, "D.S. al Coda" at 47, coda at 48 |
| [Mien Sjoenste Kedooke](../src/folk/mien_sjoenste_kedooke.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 25, "Fine" at 40, segno at 48 |
| [Mike Flanagan's](../src/folk/mike_flanagans.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Mikor Mentem Gyergyo Fele](../src/folk/mikor_mentem_gyergyo_fele.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Millicent's Favourite](../src/folk/millicents_favourite.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Milord](../src/openbook/m/milord.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Mimi](../src/openbook/m/mimi.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Mind If I Make Love To You](../src/openbook/m/mind_if_i_make_love_to_you.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Minden, mi él](../src/folk/minden_mi_el.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 1, 2, 3, 4 |
| [Minnie Foster's](../src/folk/minnie_fosters.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [Minnie the Moocher](../src/openbook/m/minnie_the_moocher.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Minor B](../src/folk/minor_b.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Minority](../src/openbook/m/minority.ly.tera) | Initial 328 | M, S, B | Notice |
| [Mint Szarvas Hűs](../src/gospel/mint_szarvas_hus.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Minuano (Six Eight)](../src/openbook/m/minuano_six_eight.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "To Coda" at 25, coda at 27 |
| [Minute 5](../src/folk/minute_5.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Misirlou](../src/openbook/m/misirlou.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Miss Admiral Gordon's](../src/folk/miss_admiral_gordons.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Miss Annabelle Lee](../src/openbook/m/miss_annabelle_lee.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Miss Forbes' Farewell to Banff](../src/folk/miss_forbes_farewell_to_banff.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Miss Galvin's](../src/folk/miss_galvins.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Miss Girdle](../src/folk/miss_girdle.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Miss Johnson](../src/folk/miss_johnson.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Miss Lyall](../src/folk/miss_lyall.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Miss McDonald](../src/folk/miss_mcdonald.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Miss McGuinness](../src/folk/miss_mcguinness.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Miss McLeod's](../src/folk/miss_mcleods.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Miss Monaghan](../src/folk/miss_monaghan.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Miss Montgomery](../src/folk/miss_montgomery.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Miss Otis Regrets](../src/openbook/m/miss_otis_regrets.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Miss Ramsey](../src/folk/miss_ramsey.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Miss S. Campbell of Saddle](../src/folk/miss_s_campbell_of_saddle.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Miss Sarah Drummond Of Perth](../src/folk/miss_sarah_drummond_of_perth.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Miss Shepherd](../src/folk/miss_shepherd.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Miss Susan Cooper](../src/folk/miss_susan_cooper.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Miss Thompson's Hornpipe](../src/folk/miss_thompsons_hornpipe.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Miss Thornton's](../src/folk/miss_thorntons.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Miss You](../src/openbook/m/miss_you.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Missing You](../src/pop/missing_you.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 1, 9, 17, 25, 46; Notice; Index |
| [Mission Bell](../src/pop/mission_bell.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Mission: Impossible Theme](../src/openbook/m/mission_impossible_theme.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Mississipi Sawyer](../src/folk/mississipi_sawyer.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Missouri Waltz](../src/openbook/m/missouri_waltz.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Mister Ed](../src/pop/mister_ed.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: backward repeat assumed at 41 |
| [Mister Sandman](../src/openbook/m/mister_sandman.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Mister Santa](../src/christmas/mister_santa.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 32 |
| [Misterioso](../src/openbook/m/misterioso.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Mistletoe And Holly](../src/christmas/mistletoe_and_holly.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 8, 24; Notice; Index; Ties: 18 |
| [Mitton's Breakdown](../src/folk/mittons_breakdown.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Miyako](../src/openbook/m/miyako.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Mo Ghile Mear](../src/folk/mo_ghile_mear.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Mo' Better Blues](../src/openbook/m/mo_better_blues.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 6, 14; Notice; Index |
| [Mockingbird Hill](../src/country/mockingbird_hill.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Moll Roe](../src/folk/moll_roe.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Molly Bán](../src/folk/molly_ban.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Molly From Longford](../src/folk/molly_from_longford.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Molly Malone](../src/folk/molly_malone.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Molly On The Shore](../src/folk/molly_on_the_shore.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Molly-O](../src/openbook/m/molly_o.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Moment to Moment](../src/openbook/m/moment_to_moment.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Moments Like This](../src/openbook/m/moments_like_this.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Moments To Remember](../src/openbook/m/moments_to_remember.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Mon Amant De Saint-Jean](../src/folk/mon_amant_de_saint_jean.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Mona Lisa](../src/openbook/m/mona_lisa.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 5; Notice; Page |
| [Monday](../src/pop/monday.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Monday, Tuesday, Wednesday](../src/openbook/m/monday_tuesday_wednesday.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Money In Both Pockets](../src/folk/money_in_both_pockets.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Money, Money, Money](../src/pop/money_money_money.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Monica](../src/openbook/m/monica.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Monk's Dream](../src/openbook/m/monks_dream.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Monk's Mood](../src/openbook/m/monks_mood.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 22 |
| [Monster Banana](../src/pop/monster_banana.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Monsters' Holiday](../src/country/monsters_holiday.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 1, "Fine" at 17, "D.S. al Fine" at 34 |
| [Montauk](../src/openbook/m/montauk.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "D.C. al Fine" at 16; Endings: forward repeat assumed at 1 |
| [Montecarlo or Bust](../src/folk/montecarlo_or_bust.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Monymusk](../src/folk/monymusk.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Moody River](../src/pop/moody_river.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Mooi Was Die Tijd](../src/pop/mooi_was_die_tijd.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Moon and Sand](../src/openbook/m/moon_and_sand.ly.tera) | Initial 328 | M, S, B | Spacing: 1, 5, 7, 8, 15, 19, 29, 31, 32, 39, 40 |
| [Moon Over Miami](../src/openbook/m/moon_over_miami.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 20, 24; Notice; Page |
| [Moon Song](../src/openbook/m/moon_song.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Moondance](../src/openbook/m/moondance.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Moonlight And Shadows](../src/openbook/m/moonlight_and_shadows.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 31 |
| [Moonlight And Wine](../src/openbook/m/moonlight_and_wine.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Moonlight Becomes You](../src/openbook/m/moonlight_becomes_you.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 7, 8, 15, 33; Notice; Page |
| [Moonlight Savings Time](../src/openbook/m/moonlight_savings_time.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Moonlight Serenade](../src/openbook/m/moonlight_serenade.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 6, 7, 14, 18, 27, 28, 34; Notice; Page |
| [Moonlight Shadow](../src/pop/moonlight_shadow.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Moonlight Swim](../src/pop/moonlight_swim.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: 38 |
| [Moonraker](../src/openbook/m/moonraker.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Moran's Return](../src/folk/morans_return.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 11; No chords |
| [More Of You](../src/gospel/more_of_you.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [More Than A Woman](../src/pop/more_than_a_woman.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [More Than This](../src/rockbook/roxy_music/more_than_this.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 7, 8, 9, 12, 13, 17, 18, 20, 21, 26, 29, 33 |
| [Morfa'r Frenhines](../src/folk/morfar_frenhines.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Morgan Magan](../src/folk/morgan_magan.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Morgan Rattler](../src/folk/morgan_rattler.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Morgen (One More Sunrise)](../src/pop/morgen_one_more_sunrise.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: 40 |
| [Morgens um sieben (ist die Welt noch in Ordnung)](../src/pop/morgens_um_sieben_ist_die_welt_noch_in_ordnung.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Morning](../src/openbook/m/morning.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Morning Has Broken](../src/folk/morning_has_broken.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Morning In Cornwall](../src/pop/morning_in_cornwall.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Morning Star](../src/folk/morning_star.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 11; Endings: forward repeat assumed at 2, forward repeat assumed at 6 |
| [Mornings At Seven](../src/pop/mornings_at_seven.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Morningtown Ride](../src/folk/morningtown_ride.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Endings: 31 |
| [Morpeth Rant](../src/folk/morpeth_rant.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 15; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Morris Off](../src/folk/morris_off.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Morrison's](../src/folk/morrisons.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Morrison's Favourite](../src/folk/morrisons_favourite.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Moskau](../src/pop/moskau.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 29; Notice; Index; Endings: forward repeat assumed at 1 |
| [Mospel Gark](../src/pop/mospel_gark.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Most Múlik Pontosan](../src/rockbook/quimby/most_mulik_pontosan.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 16, "D.C. al Fine" at 28; No chords |
| [Mother Machree](../src/openbook/m/mother_machree.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Mother's Delight](../src/folk/mothers_delight.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Mount Hills](../src/folk/mount_hills.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Mountain Dew](../src/folk/mountain_dew.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Mountain Greenery](../src/openbook/m/mountain_greenery.ly.tera) | Initial 328 | M, S, B | - |
| [Mountain Madness](../src/folk/mountain_madness.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Moviestar](../src/pop/moviestar.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Moving In Old Decency](../src/folk/moving_in_old_decency.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Mr Beveridge's Maggot](../src/folk/mr_beveridges_maggot.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 1, forward repeat assumed at 5 |
| [Mr Tambourine Man](../src/rockbook/bob_dylan/mr_tambourine_man.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Mr Wonderful](../src/openbook/m/mr_wonderful.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Mr. Blue](../src/pop/mr_blue.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Mr. Bojangles](../src/country/mr_bojangles.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Mr. Brightside](../src/rockbook/killers/mr_brightside.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 1, 26, 33, 38, 41, 48, 49 |
| [Mr. Lonely](../src/pop/mr_lonely.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Mr. Lucky](../src/openbook/m/mr_lucky.ly.tera) | Initial 328 | M, S, B | - |
| [Mr. O'Connor](../src/folk/mr_oconnor.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Mrs Casey](../src/folk/mrs_casey.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Mrs Crehan's](../src/folk/mrs_crehans.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Mrs Crotty's](../src/folk/mrs_crottys.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Mrs Willis](../src/folk/mrs_willis.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Mrs. Crotty's Christening](../src/folk/mrs_crottys_christening.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Mrs. Crowley's](../src/folk/mrs_crowleys.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Mrs. Kinney's](../src/folk/mrs_kinneys.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Mucking of Geordie's Byre](../src/folk/mucking_of_geordies_byre.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 9, 13, 18; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Mueva Los Huesos](../src/openbook/m/mueva_los_huesos.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Muineira De Ourense](../src/folk/muineira_de_ourense.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Muineira De Poio](../src/folk/muineira_de_poio.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 11, forward repeat assumed at 22 |
| [Muirsheen Durkin](../src/folk/muirsheen_durkin.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Muiñeira De Cabana](../src/folk/muineira_de_cabana.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Muiñeira De Chantada](../src/folk/muineira_de_chantada.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Mujer Celosa](../src/openbook/m/mujer_celosa.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 70, coda at 81, "D.S. al Coda" at 111, coda at 112; Endings: malformed repeat/ending markup flattened |
| [Muliñeira De Santalla D'Ozcos](../src/folk/mulineira_de_santalla_dozcos.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Mull of Kintyre](../src/rockbook/paul_mccartney/mull_of_kintyre.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 12, "D.C. al Coda" at 29, coda at 30 |
| [Mulqueeney's](../src/folk/mulqueeneys.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Mulvihill's](../src/folk/mulvihills.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Munlochy Bridge](../src/folk/munlochy_bridge.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Munster Bacon](../src/folk/munster_bacon.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Munster Buttermilk](../src/folk/munster_buttermilk.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Murphy's](../src/folk/murphys.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Murphy's Hound](../src/folk/murphys_hound.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Music](../src/pop/music.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Music Box Dancer](../src/pop/music_box_dancer.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Music In The Glen](../src/folk/music_in_the_glen.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Music Makers](../src/openbook/m/music_makers.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Music To Watch Girls By](../src/pop/music_to_watch_girls_by.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Music! Music! Music!](../src/openbook/m/music_music_music.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Music, Maestro, Please](../src/openbook/m/music_maestro_please.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 16 |
| [Muskrat Ramble](../src/openbook/m/muskrat_ramble.ly.tera) | Initial 328 | M, S, B | - |
| [Mussels In The Corner](../src/folk/mussels_in_the_corner.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Mustármag](../src/gospel/mustarmag.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Mutt](../src/rockbook/blink_182/mutt.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Muñeira De Casu](../src/folk/muneira_de_casu.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [My Baby Just Cares For Me](../src/openbook/m/my_baby_just_cares_for_me.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 23, 28, 31 |
| [My Blue Heaven](../src/openbook/m/my_blue_heaven.ly.tera) | Initial 328 | M, S, B | - |
| [My Bonnie Lies over the Ocean](../src/folk/my_bonnie_lies_over_the_ocean.ly.tera) | Initial 328 | M, S, B | - |
| [My Boy Lollipop](../src/pop/my_boy_lollipop.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [My Buddy](../src/openbook/m/my_buddy.ly.tera) | Initial 328 | M, S, B | - |
| [My Cherie Amour](../src/pop/my_cherie_amour.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 19, "D.S. al Coda" at 24, coda at 25 |
| [My Cup Runneth Over](../src/openbook/m/my_cup_runneth_over.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [My Darling Asleep](../src/folk/my_darling_asleep.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [My Darling, My Darling](../src/openbook/m/my_darling_my_darling.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [My Defenses Are Down](../src/openbook/m/my_defenses_are_down.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 38 |
| [My Devotion](../src/openbook/m/my_devotion.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: 7 |
| [My Dream](../src/openbook/m/my_dream.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [My Dreams Are Getting Better All The Time](../src/openbook/m/my_dreams_are_getting_better_all_the_time.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [My Elusive Dreams](../src/country/my_elusive_dreams.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 8 |
| [My Eyes Adored You](../src/pop/my_eyes_adored_you.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 14; Notice; Index; Ties: 5, 22 |
| [My Favorite Song](../src/openbook/m/my_favorite_song.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: 40 |
| [My Former Wife](../src/folk/my_former_wife.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [My Future Just Passed](../src/openbook/m/my_future_just_passed.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 16, 20, 24; Notice; Index |
| [My Gal Sal](../src/openbook/m/my_gal_sal.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 30; Notice; Index |
| [My Girl](../src/openbook/m/my_girl.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 45; Notice; Page |
| [My Guy](../src/pop/my_guy.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 9, "To Coda" at 9, coda at 10, "D.C. al Coda" at 25, coda at 27, "Coda" at 27; Endings: 15 |
| [My Hang-Up Is You](../src/country/my_hang_up_is_you.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [My Happiness](../src/pop/my_happiness.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [My Heart At Thy Sweet Voice](../src/classical/my_heart_at_thy_sweet_voice.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [My Heart Belongs To Only You](../src/pop/my_heart_belongs_to_only_you.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 25, 37; Notice; Index |
| [My Heart Cries For You](../src/openbook/m/my_heart_cries_for_you.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [My Heart Stood Still](../src/openbook/m/my_heart_stood_still.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 15, 24, 31, 32 |
| [My Heart Tells Me](../src/openbook/m/my_heart_tells_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [My Heart Will Go On](../src/pop/my_heart_will_go_on.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 73; Notice; Index |
| [My Hero](../src/openbook/m/my_hero.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [My Heroes Have Always Been Cowboys](../src/country/my_heroes_have_always_been_cowboys.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [My Home](../src/folk/my_home.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [My Ideal](../src/openbook/m/my_ideal.ly.tera) | Initial 328 | M, S, B | Spacing: 6, 12, 28 |
| [My Immortal](../src/rockbook/evanescence/my_immortal.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: segno at 13, coda at 26, "D.S. al Coda" at 39, coda at 40 |
| [My Kind Of Girl](../src/openbook/m/my_kind_of_girl.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 62, 66; Notice; Index |
| [My Kind of Town](../src/openbook/m/my_kind_of_town.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [My Kindly Sweetheart](../src/folk/my_kindly_sweetheart.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [My Lagan Love](../src/folk/my_lagan_love.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [My Life](../src/openbook/m/my_life.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [My Life Would Suck Without You](../src/pop/my_life_would_suck_without_you.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [My Lily](../src/folk/my_lily.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [My Little Brown Book](../src/openbook/m/my_little_brown_book.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [My Little Grass Shack In Kealakekua, Hawaii](../src/folk/my_little_grass_shack_in_kealakekua_hawaii.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 18; Notice; Index |
| [My Little Lady](../src/pop/my_little_lady.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [My Love](../src/rockbook/paul_mccartney/my_love.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: "D.C. al Coda" at 24; Endings: forward repeat assumed at 1 |
| [My Love is but a Lassie Yet](../src/folk/my_love_is_but_a_lassie_yet.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [My Love Is Fair And Handsome](../src/folk/my_love_is_fair_and_handsome.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [My Love Is In America](../src/folk/my_love_is_in_america.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [My Love Is Like A Red, Red Rose](../src/folk/my_love_is_like_a_red_red_rose.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [My Love Life](../src/rockbook/morrissey/my_love_life.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 20 |
| [My Love, Forgive Me](../src/openbook/m/my_love_forgive_me.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 16, 24, 32, 40, 48, 50; Notice; Page |
| [My Love, My Love](../src/pop/my_love_my_love.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [My Mammy](../src/openbook/m/my_mammy.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [My Man](../src/openbook/m/my_man.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 30 |
| [My Maryanne](../src/folk/my_maryanne.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [My Melody Of Love](../src/pop/my_melody_of_love.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 38, 88, 120, 128; Notice; Index |
| [My Mind Will Never Be Easy](../src/folk/my_mind_will_never_be_easy.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [My Mom](../src/openbook/m/my_mom.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 27, "To Coda" at 38, "D.S. al Coda" at 46, coda at 47 |
| [My Mother's Eyes](../src/openbook/m/my_mothers_eyes.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 7, 15, 16, 20, 24; Notice; Index |
| [My Old Dutch](../src/openbook/m/my_old_dutch.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [My Old Flame](../src/openbook/m/my_old_flame.ly.tera) | Initial 328 | M, S, B | Notice |
| [My Old Kentucky Home](../src/folk/my_old_kentucky_home.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Endings: 8 |
| [My Old Man](../src/folk/my_old_man.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [My One And Only Highland Fling](../src/openbook/m/my_one_and_only_highland_fling.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 50; Notice; Index; Endings: backward repeat assumed at 49 |
| [My Own True Love](../src/openbook/m/my_own_true_love.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 2, 4, 6, 8, 10, 12, 14, 16, 26, 28, 30, 32, 33; Notice; Page |
| [My Ramblin' Boy](../src/folk/my_ramblin_boy.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [My Reverie](../src/openbook/m/my_reverie.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 36; Notice; Index; Endings: 35 |
| [My Rifle, My Pony, And Me](../src/openbook/m/my_rifle_my_pony_and_me.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [My Shoes Keep Walking Back To You](../src/country/my_shoes_keep_walking_back_to_you.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [My Silent Love](../src/openbook/m/my_silent_love.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 7, 8, 16, 20, 24, 31, 32, 33; Notice; Page |
| [My Skin](../src/pop/my_skin.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 2, 3, 6, 7, 10, 11, 14, 15, 27, 28, 31, 32, 48, 49, 52, 53; Notice; Index; Endings: backward repeat assumed at 63 |
| [My Son's A Prawn](../src/folk/my_sons_a_prawn.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [My Son, My Son](../src/pop/my_son_my_son.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [My Spanish Rose](../src/pop/my_spanish_rose.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 9, "Fine" at 28, segno at 38, "D.S. al Fine" at 47 |
| [My Special Angel](../src/pop/my_special_angel.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "Fine" at 17, "D.C.alfine" at 32 |
| [My Sweet Lady](../src/country/my_sweet_lady.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: "ToCoda" at 21, "D.C.alCoda" at 31, "Coda" at 35; Endings: forward repeat assumed at 1 |
| [My Town, My Guy And Me](../src/pop/my_town_my_guy_and_me.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [My Tribute](../src/gospel/my_tribute.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 19, 35, 44, 59 |
| [My Truly, Truly Fair](../src/pop/my_truly_truly_fair.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [My Way](../src/openbook/m/my_way.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [My Wife's A Drunkard](../src/folk/my_wifes_a_drunkard.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [My Wife's a Wanton Wee Thing](../src/folk/my_wifes_a_wanton_wee_thing.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [My Wild Irish Rose](../src/openbook/m/my_wild_irish_rose.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Még Az Utcán Lefelé Se Mehetek](../src/folk/meg_az_utcan_lefele_se_mehetek.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Még azt mondják, nem illik](../src/folk/meg_azt_mondjak_nem_illik.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Még Azt Mondják, Nem Merek](../src/folk/meg_azt_mondjak_nem_merek.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 10; Endings: forward repeat assumed at 1 |
| [Ménilmontant](../src/openbook/m/menilmontant.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 4, 8, 32, 36 |
| [Na Ceannabháin Bhána](../src/folk/na_ceannabhain_bhana.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Na Regen Komt Altijd Zonneschijn](../src/folk/na_regen_komt_altijd_zonneschijn.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 2, "Fine" at 18, segno at 35; Endings: repeat end assumed at 35 |
| [Naar De Kermis](../src/folk/naar_de_kermis.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 18, "D.C." at 18, "D.C. al Fine" at 37 |
| [Naar De Speeltuin](../src/folk/naar_de_speeltuin.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 12 |
| [Nada Sousou](../src/folk/nada_sousou.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 14, 15, 16, 17, 18, 19; Notice; Index |
| [Nae Luck Aboot the Hoose (For Thady U Gander)](../src/folk/nae_luck_aboot_the_hoose_for_thady_u_gander.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Nagasaki](../src/openbook/n/nagasaki.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Nagy Úr](../src/gospel/nagy_ur.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 22 |
| [Nagytáborba Indulnék](../src/folk/nagytaborba_indulnek.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Naive](../src/rockbook/kooks/naive.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Nana para Alicia](../src/pop/nana_para_alicia.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Nancy](../src/openbook/n/nancy.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Nancy Dawson](../src/folk/nancy_dawson.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Nancy's Fancy](../src/folk/nancys_fancy.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Nantwich Fair](../src/folk/nantwich_fair.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Napfivér, Holdnővér](../src/gospel/napfiver_holdnover.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 3, 15, 26, 35 |
| [Napule Ve Salute](../src/folk/napule_ve_salute.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Narcissus](../src/classical/narcissus.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 2, "Fine" at 17, "D.S. al Fine" at 32 |
| [Nata De Coco](../src/openbook/n/nata_de_coco.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 7 |
| [National Front Disco](../src/rockbook/morrissey/national_front_disco.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 8, 9, 10, 13; Endings: forward repeat assumed at 19 |
| [Naughton's](../src/folk/naughtons.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Navvie on the Line](../src/folk/navvie_on_the_line.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Ne Me Quitte Pas](../src/openbook/n/ne_me_quitte_pas.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Ne Nézzen Úgy Rám](../src/folk/ne_nezzen_ugy_ram.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Neapolitan Love Song](../src/openbook/n/neapolitan_love_song.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: segno at 4, "To Coda" at 32, coda at 33, "D.S. al Coda" at 62, "Coda" at 63 |
| [Near You](../src/openbook/n/near_you.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Nearer My God To Thee](../src/gospel/nearer_my_god_to_thee.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Neckbelly](../src/folk/neckbelly.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Ned Coleman's](../src/folk/ned_colemans.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Ned Of The Hill](../src/folk/ned_of_the_hill.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Need You Now](../src/country/need_you_now.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 39; Notice; Index; Ties: 63 |
| [Needle Case](../src/folk/needle_case.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Negyvenhatos Sárga Villamoson](../src/folk/negyvenhatos_sarga_villamoson.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1 |
| [Neil Gow's Wife](../src/folk/neil_gows_wife.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Neilly O'Boyle's](../src/folk/neilly_oboyles.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Neilly O'Boyle's Highland](../src/folk/neilly_oboyles_highland.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Neilí's](../src/folk/neilis.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Nellie Kelly, I Love You](../src/openbook/n/nellie_kelly_i_love_you.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Ties: 24 |
| [Nellie The Elephant](../src/folk/nellie_the_elephant.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: "ToCoda" at 24, "alCoda" at 34, "D.S." at 34; Endings: forward repeat assumed at 1 |
| [Nellie Your Favour I'm Afraid I'll Not Gain](../src/folk/nellie_your_favour_im_afraid_ill_not_gain.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Nem Lesz Egyedül A Szívem](../src/gospel/nem_lesz_egyedul_a_szivem.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Nem Loptam En Eletembe](../src/folk/nem_loptam_en_eletembe.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Nem Látlak Téged Soha](../src/folk/nem_latlak_teged_soha.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Nereidas](../src/openbook/n/nereidas.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 75, coda at 82, "D.S. al Coda" at 85, coda at 86 |
| [Nervous Little Thing](../src/rockbook/sioen/nervous_little_thing.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Nessun Dorma](../src/classical/nessun_dorma.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Never Again](../src/pop/never_again.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Never Gonna Fall In Love Again](../src/pop/never_gonna_fall_in_love_again.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: segno at 20; Endings: 34 |
| [Never Let Me Go](../src/openbook/n/never_let_me_go.ly.tera) | Initial 328 | M, S, B | Spacing: 27; Notice |
| [Never Love Thee More](../src/folk/never_love_thee_more.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Never Never Will I Marry](../src/openbook/n/never_never_will_i_marry.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Route: segno at 9, coda at 24, "To Coda last time" at 24, "D.S." at 32, coda at 33, "Coda" at 33 |
| [Never On Sunday](../src/openbook/n/never_on_sunday.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: Fine at 19, D.S. at 35 |
| [Never Smile At A Crocodile](../src/openbook/n/never_smile_at_a_crocodile.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 1, "Fine" at 16, "D.S. al Fine" at 24 |
| [Never Turn Your Back On Mother Earth](../src/rockbook/sparks/never_turn_your_back_on_mother_earth.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 5, 6, 7, 9, 10, 14, 17, 18, 32, 33, 37, 38, 40, 41 |
| [Never, Never, Never](../src/pop/never_never_never.ly.tera) | Batch 11 (200) | M, S, B, E | Spacing: 4, 23; Notice; Index |
| [New Friends](../src/openbook/n/new_friends.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [New High Level](../src/folk/new_high_level.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [New Rigged Ship](../src/folk/new_rigged_ship.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [New Road To Alston](../src/folk/new_road_to_alston.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [New World In The Morning](../src/folk/new_world_in_the_morning.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [New York State Of Mind](../src/rockbook/billy_joel/new_york_state_of_mind.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 9, 25 |
| [Newcastle](../src/folk/newcastle.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Newcastle Station](../src/folk/newcastle_station.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Newmarket](../src/folk/newmarket.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Nice 'N' Easy](../src/openbook/n/nice_n_easy.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 15, 16, 24, 31, 35, 36, 37; Notice |
| [Nicholas And Alexandra](../src/pop/nicholas_and_alexandra.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Nick Nack Paddy Whack](../src/folk/nick_nack_paddy_whack.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 6, 7; Endings: forward repeat assumed at 1 |
| [Niel Gow's Lament For His Second Wife](../src/folk/niel_gows_lament_for_his_second_wife.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Night Life](../src/country/night_life.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 44; Notice; Index |
| [Night Mist Blues](../src/openbook/n/night_mist_blues.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Night Train](../src/openbook/n/night_train.ly.tera) | Initial 328 | M, S, B | Notice; Route: D.C. at 32, Fine at 44 |
| [Nightmare](../src/openbook/n/nightmare.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 36; Notice; Page |
| [Nights In White Satin](../src/rockbook/moody_blues/nights_in_white_satin.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Ties: 27; Endings: forward repeat assumed at 1 |
| [Nikita](../src/rockbook/elton_john/nikita.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 26, coda at 42, segno at 59, coda at 60; Endings: repeat end assumed at 64 |
| [Nina Never Knew](../src/openbook/n/nina_never_knew.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 12, 16; Notice; Index |
| [Nina, Pretty Ballerina](../src/pop/nina_pretty_ballerina.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Nincs Szentesen Olyan Asszony](../src/folk/nincs_szentesen_olyan_asszony.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Nincsen Kenyer, Nincsen So](../src/folk/nincsen_kenyer_nincsen_so.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Nincsen Rozsa, Mert Lehullott A Foldre](../src/folk/nincsen_rozsa_mert_lehullott_a_foldre.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Nine Million Bicycles](../src/pop/nine_million_bicycles.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Nine Pint Cloggie](../src/folk/nine_pint_cloggie.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Ninepins](../src/folk/ninepins.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Ninety-Eight](../src/folk/ninety_eight.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Ninety-Nine Ways](../src/pop/ninety_nine_ways.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: 31 |
| [No Arms Can Ever Hold You](../src/openbook/n/no_arms_can_ever_hold_you.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [No Can Do](../src/openbook/n/no_can_do.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "To Coda" at 7, "alCoda" at 17, "D.C." at 17, "Coda" at 18; Endings: forward repeat assumed at 1, forward repeat assumed at 10 |
| [No Love No Nothin'](../src/openbook/n/no_love_no_nothin.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [No Matter What](../src/openbook/n/no_matter_what.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [No Moe](../src/openbook/n/no_moe.ly.tera) | Initial 328 | M, S, B | Notice |
| [No Name Has Meant So Much to Me](../src/gospel/no_name_has_meant_so_much_to_me.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [No One](../src/pop/no_one.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 13, coda at 24, segno at 40, coda at 41 |
| [No One But You](../src/openbook/n/no_one_but_you.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 32; Ties: 25 |
| [No One Ever Tells You](../src/openbook/n/no_one_ever_tells_you.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 18, 22, 34; Notice; Index |
| [No Other Love](../src/openbook/n/no_other_love.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [No Regrets](../src/openbook/n/no_regrets.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 16; Notice; Index |
| [No Surprise](../src/rockbook/daughtry/no_surprise.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 19, "To Coda" at 24, "D.S. al Coda" at 40, coda at 41 |
| [No Two People](../src/openbook/n/no_two_people.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [No, It Isn't](../src/rockbook/plus_44/no_it_isnt.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [No, Not Much!](../src/pop/no_not_much.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 4, 8, 20, 24; Notice; Index |
| [No. 1 Green Street](../src/openbook/n/no_1_green_street.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 3, 5, 13; Notice; Index |
| [Nobody But You](../src/openbook/n/nobody_but_you.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 5, 7, 10, 12, 13, 20, 25, 26, 27, 28; Notice; Index; Endings: 59 |
| [Nobody Does It Better](../src/openbook/n/nobody_does_it_better.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 18, to coda at 23, D.S. at 27, coda at 28 |
| [Nobody Else but Me](../src/openbook/n/nobody_else_but_me.ly.tera) | Initial 328 | M, S, B | Notice |
| [Nobody Knows TheTrouble I've Seen](../src/openbook/n/nobody_knows_thetrouble_ive_seen.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Nobody Knows You When You're Down and Out](../src/openbook/n/nobody_knows_you_when_youre_down_and_out.ly.tera) | Initial 328 | M, S, B | - |
| [Nobody's Child](../src/country/nobodys_child.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Nobody's Darlin' But Mine](../src/country/nobodys_darlin_but_mine.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Nobody's Heart](../src/openbook/n/nobodys_heart.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 1, Fine at 34, D.S. at 66 |
| [Nobody's Perfect](../src/pop/nobodys_perfect.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Nobody's Sweetheart](../src/openbook/n/nobodys_sweetheart.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Nocturne (Secret Garden)](../src/pop/nocturne_secret_garden.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Nog Eentje Tot Besluit](../src/folk/nog_eentje_tot_besluit.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 7, segno at 39 |
| [Nola](../src/openbook/n/nola.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Non Dimenticar](../src/openbook/n/non_dimenticar.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 6 |
| [Non, Je Ne Regrette Rien](../src/pop/non_je_ne_regrette_rien.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: coda at 15, "D.C. al Coda" at 24, coda at 25 |
| [Nonesuch](../src/folk/nonesuch.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Norman](../src/pop/norman.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [North Skelton 1, v 1](../src/folk/north_skelton_1_v_1.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [North Skelton 2, v 1](../src/folk/north_skelton_2_v_1.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [North Skelton 3, v 1](../src/folk/north_skelton_3_v_1.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [North To Alaska](../src/country/north_to_alaska.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Norwegian Wood](../src/openbook/n/norwegian_wood.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Nostalgia in Times Square](../src/openbook/n/nostalgia_in_times_square.ly.tera) | Initial 328 | M, S, B | Notice; Endings: 13 |
| [Nothing Else Matters](../src/rockbook/metallica/nothing_else_matters.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Al Coda" at 40, "D.S. al Coda" at 50 |
| [Nothing's Gonna Change My Love For You](../src/pop/nothings_gonna_change_my_love_for_you.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Notre Dame Victory March](../src/folk/notre_dame_victory_march.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Now Is The Hour](../src/folk/now_is_the_hour.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Now It Can Be Told](../src/openbook/n/now_it_can_be_told.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Now She's Purring](../src/folk/now_shes_purring.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Nuages](../src/openbook/n/nuages.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Nueve Puntos](../src/openbook/n/nueve_puntos.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Nutting Girl](../src/folk/nutting_girl.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Nyan Cat](../src/pop/nyan_cat.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Nyolc Óra Munka](../src/rockbook/beatrice/nyolc_ora_munka.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Nyth Y Gog](../src/folk/nyth_y_gog.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Nyth Y Gwcw](../src/folk/nyth_y_gwcw.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Nád A Házam Teteje](../src/folk/nad_a_hazam_teteje.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1 |
| [Níl Sé Ina Lá](../src/folk/nil_se_ina_la.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Nóra Críona](../src/folk/nora_criona.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [O Cabalo Azul](../src/folk/o_cabalo_azul.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [O Canada](../src/folk/o_canada.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [O Christmas Tree](../src/christmas/o_christmas_tree.ly.tera) | Initial 328 | M, S, B | - |
| [O Come All Ye Faithful](../src/christmas/o_come_all_ye_faithful.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 2 |
| [O for a Thousand Tongues](../src/gospel/o_for_a_thousand_tongues.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [O Holy Night](../src/christmas/o_holy_night.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [O Kom Er Eens Kijken](../src/christmas/o_kom_er_eens_kijken.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [O Little Town Of Bethlehem](../src/christmas/o_little_town_of_bethlehem.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [O Lord, I Am Not Worthy](../src/gospel/o_lord_i_am_not_worthy.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [O Love Divine, What Hast Thou Done](../src/gospel/o_love_divine_what_hast_thou_done.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [O Mio Babbino Caro](../src/classical/o_mio_babbino_caro.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Ties: 8 |
| [O Sacred Head Now Wounded](../src/gospel/o_sacred_head_now_wounded.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [O Sole Mio](../src/openbook/o/o_sole_mio.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [O To Be Like Thee](../src/gospel/o_to_be_like_thee.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [O'Callaghan's](../src/folk/ocallaghans.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [O'Carolan's Lament](../src/folk/ocarolans_lament.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [O'Carolan's Ramble To Cashel](../src/folk/ocarolans_ramble_to_cashel.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [O'Connell's Farewell To Dublin](../src/folk/oconnells_farewell_to_dublin.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [O'Connell's Trip To Parliament](../src/folk/oconnells_trip_to_parliament.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [O'Connor Donn's](../src/folk/oconnor_donns.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [O'Connor's](../src/folk/oconnors.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [O'Donnell Abu](../src/folk/odonnell_abu.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [O'Donnell's](../src/folk/odonnells.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [O'Keeffe's](../src/folk/okeeffes.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [O'Mahony's](../src/folk/omahonys.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [O'Neill's](../src/folk/oneills.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [O'Rourke's](../src/folk/orourkes.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [O'Sullivan's March](../src/folk/osullivans_march.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [O, My Papa](../src/openbook/o/o_my_papa.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 16, "D.C. al Fine" at 24 |
| [Ob-La-Di Ob-La-Da](../src/rockbook/beatles/ob_la_di_ob_la_da.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Oblivion](../src/openbook/o/oblivion.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 3, 6, 7, 8, 11, 13, 15, 19, 21, 26, 27, 29, 31, 34, 35, 37, 45, 47, 48; Route: coda at 21, segno at 50, coda at 51; Endings: forward repeat assumed at 1; No chords |
| [Ochi Chornye](../src/folk/ochi_chornye.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Ode To Joy](../src/classical/ode_to_joy.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Off She Goes](../src/folk/off_she_goes.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 8, 17; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Oh Dear, What Can The Matter Be](../src/folk/oh_dear_what_can_the_matter_be.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Oh Hanukkah](../src/folk/oh_hanukkah.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Oh Heideroosje](../src/folk/oh_heideroosje.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 42 |
| [Oh How I Miss You Tonight](../src/openbook/o/oh_how_i_miss_you_tonight.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Oh Love, Hast Thou Forsaken Me](../src/folk/oh_love_hast_thou_forsaken_me.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: empty final ending after 9 |
| [Oh Marie](../src/folk/oh_marie.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Oh Mr. Sun](../src/pop/oh_mr_sun.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Oh My Darling, Clementine](../src/folk/oh_my_darling_clementine.ly.tera) | Initial 328 | M, S, B | - |
| [Oh My Pa-Pa](../src/openbook/o/oh_my_pa_pa.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Oh Promise Me](../src/openbook/o/oh_promise_me.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 16 |
| [Oh! Darling](../src/rockbook/beatles/oh_darling.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 1, 5, 8, 9, 12, 14, 18, 27; Endings: forward repeat assumed at 2 |
| [Oh! Susanna](../src/folk/oh_susanna.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Oh! What A Pal Was Mary](../src/openbook/o/oh_what_a_pal_was_mary.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Oh, Better Far To Live And Die](../src/openbook/o/oh_better_far_to_live_and_die.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: segno at 4, segno at 50 |
| [Oh, Boy!](../src/rockbook/buddy_holly/oh_boy.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 44; Notice; Index |
| [Oh, Dem Golden Slippers](../src/folk/oh_dem_golden_slippers.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Oh, Johnny! Oh, Johnny! Oh!](../src/openbook/o/oh_johnny_oh_johnny_oh.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Oh, Lady Be Good!](../src/openbook/o/oh_lady_be_good.ly.tera) | Initial 328 | M, S, B | Spacing: 31, 33 |
| [Oh, Lonesome Me](../src/country/oh_lonesome_me.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Oh, Pretty Woman](../src/rockbook/roy_orbison/oh_pretty_woman.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 10, "To Coda" at 20, "D.S. al Coda" at 50, coda at 51 |
| [Oh, You Crazy Moon](../src/openbook/o/oh_you_crazy_moon.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 12, 28; Notice; Page |
| [Okie from Muskogee](../src/openbook/o/okie_from_muskogee.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Oklahoma](../src/openbook/o/oklahoma.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 39, 47, 51, 56; Notice; Page |
| [Oktobernak, Oktobernak Elsejen](../src/folk/oktobernak_oktobernak_elsejen.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Old As The Hills](../src/folk/old_as_the_hills.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Old Bush Mates Of Mine](../src/country/old_bush_mates_of_mine.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Old Cape Cod](../src/openbook/o/old_cape_cod.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Old Cuffe Street](../src/folk/old_cuffe_street.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Old Flames Can't Hold A Candle To You](../src/country/old_flames_cant_hold_a_candle_to_you.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Old Folks At Home](../src/folk/old_folks_at_home.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Old French](../src/folk/old_french.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Old Grey Cat](../src/folk/old_grey_cat.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Old Hag, You Have Killed Me](../src/folk/old_hag_you_have_killed_me.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 11; No chords |
| [Old Joe Clark 1](../src/folk/old_joe_clark_1.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Old Joe's](../src/folk/old_joes.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Old Joe's Wife](../src/folk/old_joes_wife.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Old John's](../src/folk/old_johns.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Old MacDonald Had A Farm](../src/folk/old_macdonald_had_a_farm.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Old Man And The Old Woman](../src/folk/old_man_and_the_old_woman.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Old Man Dillon](../src/folk/old_man_dillon.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Old Man Emu](../src/country/old_man_emu.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Old Man of Mow](../src/folk/old_man_of_mow.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Old Man Time](../src/openbook/o/old_man_time.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Old Micky McKiernan's](../src/folk/old_micky_mckiernans.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Old Molly Oxford](../src/folk/old_molly_oxford.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Old Scotch Mother Mine](../src/folk/old_scotch_mother_mine.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 48 |
| [Old Shep](../src/country/old_shep.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; Ties: 16, 32, 50 |
| [Old Time Rock And Roll](../src/rockbook/bob_seger/old_time_rock_and_roll.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Old Tom Of Oxford](../src/folk/old_tom_of_oxford.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Old Toy Trains](../src/christmas/old_toy_trains.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 25 |
| [Old Woman Of The Milldust](../src/folk/old_woman_of_the_milldust.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Old-Time Religion](../src/gospel/old_time_religion.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 8 |
| [Ole Buttermilk Sky](../src/openbook/o/ole_buttermilk_sky.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; Ties: 12 |
| [Olsen-Banden](../src/pop/olsen_banden.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: 15, 28; No chords |
| [On A Misty Night](../src/openbook/o/on_a_misty_night.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 7, 15, 30, 31; Notice; Page; Route: segno at 1, to coda at 28, D.S. at 32, coda at 33 |
| [On A Snowy Christmas Night](../src/christmas/on_a_snowy_christmas_night.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [On An Evening In Roma](../src/openbook/o/on_an_evening_in_roma.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [On and On](../src/pop/on_and_on.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [On Broadway](../src/openbook/o/on_broadway.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 4; Notice; Page |
| [On Christmas Night (Sussex Carol)](../src/christmas/on_christmas_night_sussex_carol.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [On Eagle's Wings](../src/gospel/on_eagles_wings.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [On My Own](../src/openbook/o/on_my_own.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [On the Alamo](../src/openbook/o/on_the_alamo.ly.tera) | Initial 328 | M, S, B | - |
| [On The Atchison, Topeka And The Santa Fe](../src/openbook/o/on_the_atchison_topeka_and_the_santa_fe.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 37 |
| [On The Banks Of The Wabash, Far Away](../src/openbook/o/on_the_banks_of_the_wabash_far_away.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [On the Hills of Manchuria (Valse de Manchourie)](../src/folk/on_the_hills_of_manchuria_valse_de_manchourie.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened; No chords |
| [On The Manchurian Hills](../src/folk/on_the_manchurian_hills.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, repeat end assumed at 42 |
| [On The Road Again](../src/openbook/o/on_the_road_again.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [On The Road To Boston](../src/folk/on_the_road_to_boston.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [On The Road To Mandalay](../src/openbook/o/on_the_road_to_mandalay.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 40; Ties: 10 |
| [On The Street Of Dreams](../src/openbook/o/on_the_street_of_dreams.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 16, 20, 24, 32; Notice; Index |
| [On The Top Of Cork Road](../src/folk/on_the_top_of_cork_road.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [On the Trail of the Lonesome Pine](../src/folk/on_the_trail_of_the_lonesome_pine.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [On Top Of Old Smokey](../src/folk/on_top_of_old_smokey.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 31 |
| [On Tourne](../src/folk/on_tourne.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 6, "Fine" at 37, segno at 55, segno at 90 |
| [Once in a Lifetime](../src/openbook/o/once_in_a_lifetime.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Once In A While](../src/openbook/o/once_in_a_while.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 7, 8, 12, 15, 24, 28, 31; Notice |
| [Once In Love With Amy](../src/openbook/o/once_in_love_with_amy.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Once In Royal David's City](../src/christmas/once_in_royal_davids_city.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Once Upon A Dream](../src/openbook/o/once_upon_a_dream.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Once Upon A Time](../src/openbook/o/once_upon_a_time.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 12, 13, 14; Notice; Index; Endings: 11 |
| [Once Upon A Time In America](../src/pop/once_upon_a_time_in_america.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Once Upon A Time In The West](../src/pop/once_upon_a_time_in_the_west.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Onder Je Balustrade](../src/folk/onder_je_balustrade.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 9, "Fine" at 40, "D.S. al Fine" at 60 |
| [One](../src/openbook/o/one.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 16; Notice; Page |
| [One Alone](../src/openbook/o/one_alone.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [One At A Time](../src/openbook/o/one_at_a_time.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [One Day At A Time](../src/country/one_day_at_a_time.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [One Day When We Were Young](../src/openbook/o/one_day_when_we_were_young.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [One Dozen Roses](../src/openbook/o/one_dozen_roses.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 32 |
| [One For My Baby](../src/openbook/o/one_for_my_baby.ly.tera) | Initial 328 | M, S, B | Spacing: 5, 13, 21, 25, 29, 37, 45, 49, 53, 56, 59; Notice |
| [One God](../src/gospel/one_god.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [One Hand, One Heart](../src/openbook/o/one_hand_one_heart.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 17; Notice; Index; Endings: forward repeat assumed at 1 |
| [One Has My Name, The Other Has My Heart](../src/country/one_has_my_name_the_other_has_my_heart.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [One In A Million](../src/openbook/o/one_in_a_million.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 56; Notice; Page |
| [One Kiss](../src/openbook/o/one_kiss.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [One Last Kiss](../src/openbook/o/one_last_kiss.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [One Less Bell to Answer](../src/pop/one_less_bell_to_answer.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [One Moment Worth Years](../src/openbook/o/one_moment_worth_years.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [One More Dance & Then](../src/folk/one_more_dance_then.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [One Morning in May](../src/openbook/o/one_morning_in_may.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 16; Notice; Index; Route: "Fine" at 19, "D.C. al Fine" at 34; Endings: malformed repeat/ending markup flattened |
| [One Night Of Love](../src/openbook/o/one_night_of_love.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [One Night With You](../src/rockbook/elvis_presley/one_night_with_you.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 1, 4, 9, 12, 17, 18, 20, 22, 28, 33, 38, 42, 44, 46, 52, 55, 58; Notice; Index |
| [One Paddle, Two Paddle](../src/folk/one_paddle_two_paddle.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [One Pair Of Hands](../src/gospel/one_pair_of_hands.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 11, 13, 14, 27, 29, 30 |
| [One Small Photograph](../src/country/one_small_photograph.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [One Sweet Kiss](../src/pop/one_sweet_kiss.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [One Tin Soldier](../src/pop/one_tin_soldier.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 9, 19, 20, 22, 23, 25, 26; Notice; Index; Endings: 18, 21 |
| [One Way Glass](../src/rockbook/manfred_mann/one_way_glass.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Only A Shadow](../src/gospel/only_a_shadow.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 20, "Fine" at 35, "D.S. al Fine" at 53; Endings: 50 |
| [Only Because](../src/pop/only_because.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 8, 24, 36; Notice; Index |
| [Only five minutes more](../src/openbook/o/only_five_minutes_more.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Ties: 28, 29, 30 |
| [Only Forever](../src/openbook/o/only_forever.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Ties: 24, 25 |
| [Only Love Can Break A Heart](../src/pop/only_love_can_break_a_heart.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 39; Notice; Index |
| [Only Sixteen](../src/pop/only_sixteen.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Only Teardrops](../src/pop/only_teardrops.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Only The Good Die Young](../src/rockbook/billy_joel/only_the_good_die_young.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, backward repeat assumed at 8 |
| [Only The Lonely](../src/pop/only_the_lonely.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Only This I Want](../src/gospel/only_this_i_want.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Only Trust Your Heart](../src/openbook/o/only_trust_your_heart.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Only You](../src/pop/only_you.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 2, 13, 18, 32; Notice; Page |
| [Onward, Christian Soldiers](../src/gospel/onward_christian_soldiers.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Onze Ouwe Sint Jan](../src/folk/onze_ouwe_sint_jan.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 9, coda at 39, segno at 67, coda at 68 |
| [Oot Be Est Da Vong](../src/folk/oot_be_est_da_vong.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Op Woensdagmorgen](../src/folk/op_woensdagmorgen.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 4, coda at 35, segno at 72, coda at 73 |
| [Open Arms](../src/rockbook/journey/open_arms.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "D.C." at 34 |
| [Open The Door For Three](../src/folk/open_the_door_for_three.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Open Up Your Heart (And Let the Sunshine In)](../src/gospel/open_up_your_heart_and_let_the_sunshine_in.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Orange and Blue](../src/folk/orange_and_blue.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Orange in Bloom](../src/folk/orange_in_bloom.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Orcadian](../src/folk/orcadian.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Országúton Hosszú A Jegenyesor](../src/folk/orszaguton_hosszu_a_jegenyesor.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Oró Sé Do Bheath Abhaile](../src/folk/oro_se_do_bheath_abhaile.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Ott Ahol Már Nem Szól](../src/folk/ott_ahol_mar_nem_szol.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Ott Fogsz Majd Sírni](../src/folk/ott_fogsz_majd_sirni.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Our Day Will Come](../src/openbook/o/our_day_will_come.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Our Delight](../src/openbook/o/our_delight.ly.tera) | Initial 328 | M, S, B | Notice |
| [Our House](../src/pop/our_house.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Our House At Home](../src/folk/our_house_at_home.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [Our Lips Are Sealed](../src/rockbook/go_gos/our_lips_are_sealed.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 6, 8, 17, 22, 25, 26, 33, 40, 44, 45, 59; Route: "2nd Time to CODA" at 15, "CODA" at 54 |
| [Our Love](../src/openbook/o/our_love.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 13 |
| [Our Love Affair](../src/openbook/o/our_love_affair.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 52 |
| [Our love is like a roundabout](../src/pop/our_love_is_like_a_roundabout.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Our Magic Night](../src/pop/our_magic_night.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Our Own Love](../src/rockbook/anouk/our_own_love.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Out Of My Dreams](../src/openbook/o/out_of_my_dreams.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: Fine at 44, D.C. at 78 |
| [Out of This World](../src/openbook/o/out_of_this_world.ly.tera) | Initial 328 | M, S, B | - |
| [Out On The Ocean](../src/folk/out_on_the_ocean.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [Over The Hills](../src/folk/over_the_hills.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Over The Hills And Far Away](../src/folk/over_the_hills_and_far_away.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 10 |
| [Over The Moor To Maggie](../src/folk/over_the_moor_to_maggie.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Over The Moor To Peggy](../src/folk/over_the_moor_to_peggy.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Over The Moor, Among The Heather](../src/folk/over_the_moor_among_the_heather.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 5, forward repeat assumed at 9, forward repeat assumed at 13; No chords |
| [Over The River And Through The Woods](../src/folk/over_the_river_and_through_the_woods.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Over The Water To Bessie](../src/folk/over_the_water_to_bessie.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Over The Water To Charlie](../src/folk/over_the_water_to_charlie.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Over The Waterfall](../src/folk/over_the_waterfall.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Over There](../src/openbook/o/over_there.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Overjoyed](../src/pop/overjoyed.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 20, 35, 40, 69; Notice; Index |
| [Overprotected](../src/pop/overprotected.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Oye!](../src/openbook/o/oye.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 32, 33; Notice; Index; Route: segno at 23, "D.S." at 95, "Fine" at 95; Endings: forward repeat assumed at 1, forward repeat assumed at 13, forward repeat assumed at 35, forward repeat assumed at 45, 75, 90 |
| [Oyster Girl](../src/folk/oyster_girl.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [P. S. I Love You](../src/openbook/p/p_s_i_love_you.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 28; Notice; Page |
| [P.O. Box 117](../src/pop/p_o_box_117.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 36, 40, 44, 48, 72 |
| [Pachelbel's Frolics](../src/folk/pachelbels_frolics.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Pack Up Your Troubles In Your Old Kit-Bag](../src/openbook/p/pack_up_your_troubles_in_your_old_kit_bag.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Paddy Breen's](../src/folk/paddy_breens.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Paddy Carey](../src/folk/paddy_carey.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Paddy Clancy's](../src/folk/paddy_clancys.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Paddy Cronin's](../src/folk/paddy_cronins.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Paddy From Portlaw](../src/folk/paddy_from_portlaw.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Paddy in Flow](../src/folk/paddy_in_flow.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Paddy In London](../src/folk/paddy_in_london.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Paddy Jim Frank's](../src/folk/paddy_jim_franks.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Paddy Keenan's](../src/folk/paddy_keenans.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Paddy O'Rafferty](../src/folk/paddy_orafferty.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Paddy O'Snap's](../src/folk/paddy_osnaps.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Paddy Ryan's Dream](../src/folk/paddy_ryans_dream.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Paddy Ryan's Nightmare](../src/folk/paddy_ryans_nightmare.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Paddy Sean Nancy's](../src/folk/paddy_sean_nancys.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Paddy Taylor's](../src/folk/paddy_taylors.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Paddy Whack](../src/folk/paddy_whack.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Paddy's](../src/folk/paddys.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Paddy's Green Shamrock Shore](../src/folk/paddys_green_shamrock_shore.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Paddy's Leather Breeches](../src/folk/paddys_leather_breeches.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Paddy's Rambles Through The Park](../src/folk/paddys_rambles_through_the_park.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Paddy's Resource](../src/folk/paddys_resource.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Paddy's Trip To Scotland](../src/folk/paddys_trip_to_scotland.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Padraig O'Keeffe's](../src/folk/padraig_okeeffes.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Padre](../src/openbook/p/padre.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: 29 |
| [Pagan Love Song](../src/openbook/p/pagan_love_song.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Paint America Love](../src/pop/paint_america_love.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 57, 65, 83, 87 |
| [Paint It Black](../src/rockbook/rolling_stones/paint_it_black.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Pal Of My Cradle Days](../src/openbook/p/pal_of_my_cradle_days.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 3, 4, 7, 8, 12, 16, 19, 20, 23, 28, 30, 31, 32, 33; Notice; Index |
| [Palm Sunday](../src/folk/palm_sunday.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Paloma Blanca](../src/pop/paloma_blanca.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 17, "Fine" at 46, "D.S. al Fine" at 52 |
| [Pamela Brown](../src/country/pamela_brown.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 5, coda at 36, "To Coda" at 36, "D.S. al Coda" at 42, "Coda" at 43; Endings: 37 |
| [Pan De Vida](../src/gospel/pan_de_vida.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "4. To CODA" at 30, coda at 53; Endings: empty final ending after 52, 31 |
| [Pania Of The Reef](../src/folk/pania_of_the_reef.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Panis Angelicus](../src/classical/panis_angelicus.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 20; Notice; Index |
| [Pannonica](../src/openbook/p/pannonica.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Papa Loves Mambo](../src/openbook/p/papa_loves_mambo.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Paper Roses](../src/pop/paper_roses.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: coda at 38 |
| [Paperback Writer](../src/rockbook/beatles/paperback_writer.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Parade Of The Tin Soldiers](../src/classical/parade_of_the_tin_soldiers.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "D.S.alCoda" at 73, "Coda" at 75 |
| [Paradise](../src/openbook/p/paradise.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 15; Notice; Index |
| [Paradiso](../src/folk/paradiso.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Pardon Me If I Break Your Heart](../src/pop/pardon_me_if_i_break_your_heart.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Parfum Des Îles](../src/pop/parfum_des_iles.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 1, segno at 35, coda at 36 |
| [Paris is a Lonely Town](../src/openbook/p/paris_is_a_lonely_town.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 24, 43; Notice; Index |
| [Paris Je T'Aime](../src/folk/paris_je_taime.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Paris Loves Lovers](../src/openbook/p/paris_loves_lovers.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Paris Without You](../src/pop/paris_without_you.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 97; Notice; Index |
| [Park Your Troubles Here](../src/openbook/p/park_your_troubles_here.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 13, "To Coda" at 18, "D.S. al Coda" at 46, coda at 47 |
| [Parking Lot Blues](../src/openbook/p/parking_lot_blues.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Pasadena](../src/rockbook/easybeats/pasadena.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 2, coda at 8, "To Coda" at 8, "D.S. al Coda" at 27, coda at 28, "CODA" at 28 |
| [Pass Me By](../src/openbook/p/pass_me_by.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Pass Me Not](../src/gospel/pass_me_not.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 10 |
| [Passie](../src/pop/passie.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 5, "Al Coda" at 27, "D.S. al Coda" at 28, coda at 29 |
| [Passion Flower](../src/openbook/p/passion_flower.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Pasztorok, Pasztorok](../src/christmas/pasztorok_pasztorok.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Pat Ward's](../src/folk/pat_wards.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Pat's Parlour](../src/folk/pats_parlour.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Patricia](../src/openbook/p/patricia.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Patrick Kelly's](../src/folk/patrick_kellys.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Patrick O'Connor's](../src/folk/patrick_oconnors.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Patsy](../src/folk/patsy.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 1, segno at 32, "Fine" at 32 |
| [Patsy Geary's](../src/folk/patsy_gearys.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Patsy Touhey's](../src/folk/patsy_touheys.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Paudeen O'Rafferty](../src/folk/paudeen_orafferty.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Paudy Scully's](../src/folk/paudy_scullys.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Pawky Adam Glen](../src/folk/pawky_adam_glen.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Pay The Girl Her Fourpence](../src/folk/pay_the_girl_her_fourpence.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 11; No chords |
| [Pay The Reckoning](../src/folk/pay_the_reckoning.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Peach Blossoms](../src/folk/peach_blossoms.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Peacock Follow The Hen](../src/folk/peacock_follow_the_hen.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Peacock Rag](../src/folk/peacock_rag.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Pearl O'Shaughnessy's](../src/folk/pearl_oshaughnessys.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Pearly Shells](../src/pop/pearly_shells.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "Coda" at 26 |
| [Peat Fire Flame](../src/folk/peat_fire_flame.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Peata Geal Mo Mhathair](../src/folk/peata_geal_mo_mhathair.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Peeler Creek](../src/folk/peeler_creek.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Peerie Hoose Ahint Da Burn](../src/folk/peerie_hoose_ahint_da_burn.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Peg O' My Heart](../src/openbook/p/peg_o_my_heart.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Peggy Lettermore](../src/folk/peggy_lettermore.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Peggy O'Neil](../src/openbook/p/peggy_oneil.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Peggy On The Settle](../src/folk/peggy_on_the_settle.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Pencil Thin Mustache](../src/rockbook/jimmy_buffett/pencil_thin_mustache.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Pennies Op Die Spoor](../src/folk/pennies_op_die_spoor.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Pennsylvania 6-5000](../src/openbook/p/pennsylvania_6_5000.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Pennsylvania Polka](../src/openbook/p/pennsylvania_polka.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Penny Arcade](../src/openbook/p/penny_arcade.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 8 |
| [Penny Lane](../src/rockbook/beatles/penny_lane.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 23, "D.S. al Coda" at 24, coda at 25 |
| [Penny on the H2O](../src/folk/penny_on_the_h2o.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Pensons À L'Avenir Babe](../src/rockbook/cali/pensons_a_lavenir_babe.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Pent-Up House](../src/openbook/p/pent_up_house.ly.tera) | Initial 328 | M, S, B | Notice |
| [Penthouse Serenade](../src/openbook/p/penthouse_serenade.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [People Get Ready](../src/pop/people_get_ready.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12; Notice; Index |
| [Pepito](../src/pop/pepito.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 6, coda at 36, segno at 45, coda at 46 |
| [Perfect Day](../src/rockbook/lou_reed/perfect_day.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Perfidia](../src/openbook/p/perfidia.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Perhaps Love](../src/country/perhaps_love.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 8, "D.S. al Coda" at 19, coda at 20 |
| [Pet of the Pipers](../src/folk/pet_of_the_pipers.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Peter Byrne's Fancy](../src/folk/peter_byrnes_fancy.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Peter Piper](../src/pop/peter_piper.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Peter Wyper's](../src/folk/peter_wypers.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Petit Papa Noel](../src/christmas/petit_papa_noel.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 16, 24, 29, 40, 54, 65; Notice; Index |
| [Petite Fleur](../src/openbook/p/petite_fleur.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 17, 33, 35, 37, 39; Notice; Page |
| [Petronella](../src/folk/petronella.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Petticoats Of Portugal](../src/openbook/p/petticoats_of_portugal.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Phase Dance](../src/openbook/p/phase_dance.ly.tera) | Initial 328 | M, S, B | Notice |
| [Phillibelula](../src/folk/phillibelula.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Piano Concerto In A Minor](../src/classical/piano_concerto_in_a_minor.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Piano Concerto No. 1](../src/classical/piano_concerto_no_1.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Piano Man](../src/rockbook/billy_joel/piano_man.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 89; Notice; Page |
| [Pibroch Of Donald Dhu](../src/folk/pibroch_of_donald_dhu.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Pickin' A Chicken](../src/pop/pickin_a_chicken.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 16, "D.C. al Fine" at 32; Endings: repeat end assumed at 32 |
| [Picnic](../src/openbook/p/picnic.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 2, 3, 10, 11, 16, 26, 27; Notice; Page; Endings: 32 |
| [Pie Jesu](../src/classical/pie_jesu.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Pieces](../src/rockbook/sum_41/pieces.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 15, 18 |
| [Pieces Of Dreams](../src/openbook/p/pieces_of_dreams.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 8, 43; Notice; Index; Endings: repeat end assumed at 44 |
| [Piel Canela](../src/openbook/p/piel_canela.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 6, "Fine" at 34, "D.S. al Fine" at 34; Endings: malformed repeat/ending markup flattened |
| [Pig Ankle Rag](../src/folk/pig_ankle_rag.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Pigalle](../src/openbook/p/pigalle.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Pikapolonica](../src/folk/pikapolonica.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Pilgarlic](../src/folk/pilgarlic.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Pine Cones](../src/folk/pine_cones.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Pine Tree, Pine Over Me](../src/country/pine_tree_pine_over_me.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Pingvin](../src/folk/pingvin.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Pint Of Reference](../src/folk/pint_of_reference.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Piros Alma, Ha Leesik A Sarba](../src/folk/piros_alma_ha_leesik_a_sarba.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Pirrie Wirrie](../src/folk/pirrie_wirrie.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Pistol Packin' Mama](../src/country/pistol_packin_mama.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 6, "D.S." at 22; Endings: forward repeat assumed at 1, backward repeat assumed at 22 |
| [Pittsburgh, Pennsylvania](../src/pop/pittsburgh_pennsylvania.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 2, "Fine" at 17, "D.S. al Fine" at 34; Endings: 16 |
| [Pizzicato Polka](../src/classical/pizzicato_polka.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Plaisir D'Amour](../src/folk/plaisir_damour.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Planxty Burke](../src/folk/planxty_burke.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Planxty Drew](../src/folk/planxty_drew.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Planxty Drury](../src/folk/planxty_drury.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Planxty George Brabazon](../src/folk/planxty_george_brabazon.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Planxty Hewlett](../src/folk/planxty_hewlett.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Planxty Hugh O'Donnell](../src/folk/planxty_hugh_odonnell.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Planxty Irwin](../src/folk/planxty_irwin.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Planxty Johnston](../src/folk/planxty_johnston.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Play A Simple Melody](../src/openbook/p/play_a_simple_melody.ly.tera) | Initial 328 | M, S, B | - |
| [Play Me](../src/pop/play_me.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 17, "To Coda" at 36, "D.S. al Coda" at 56, coda at 57 |
| [Play, Fiddle, Play](../src/openbook/p/play_fiddle_play.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Playground Love](../src/pop/playground_love.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Playmates](../src/openbook/p/playmates.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 6, 25 |
| [Pleasant Valley Sunday](../src/pop/pleasant_valley_sunday.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Please](../src/openbook/p/please.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 7, 15; Notice; Page |
| [Please Be Kind](../src/openbook/p/please_be_kind.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Please Come Home For Christmas](../src/christmas/please_come_home_for_christmas.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Please Don't Say 'No'](../src/openbook/p/please_dont_say_no.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Please Don't Talk About Me When I'm Gone](../src/openbook/p/please_dont_talk_about_me_when_im_gone.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 15, 31, 33; Notice; Page |
| [Please Don't Tease](../src/pop/please_dont_tease.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Please Go Away](../src/pop/please_go_away.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, backward repeat assumed at 23 |
| [Please Help Me, I'm Falling](../src/country/please_help_me_im_falling.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Please Love Me Forever](../src/pop/please_love_me_forever.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 10, 12, 18, 20, 34, 36; Notice; Index |
| [Please Mr. Sun](../src/openbook/p/please_mr_sun.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 5 |
| [Please Please Me](../src/rockbook/beatles/please_please_me.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Pleasures of the Town](../src/folk/pleasures_of_the_town.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Plodder Seam](../src/folk/plodder_seam.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Pnt ur y Bys](../src/folk/pnt_ur_y_bys.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 10 |
| [Pocketful of Miracles](../src/openbook/p/pocketful_of_miracles.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Poema](../src/openbook/p/poema.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Poeme](../src/classical/poeme.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Poems, Prayers And Promises](../src/country/poems_prayers_and_promises.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Poetry in Motion](../src/pop/poetry_in_motion.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Poi E](../src/folk/poi_e.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "ToCoda" at 34, "alCoda" at 37, "Coda" at 39; Endings: 31, 46 |
| [Pointe Au Pic](../src/folk/pointe_au_pic.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 19; No chords |
| [Poison Ivy](../src/rockbook/coasters/poison_ivy.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 19 |
| [Pokarekare](../src/folk/pokarekare.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 30 |
| [Poker Face](../src/pop/poker_face.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 21, 22, 25, 26, 30, 34, 55, 59 |
| [Poker with Amy](../src/openbook/p/poker_with_amy.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Polish Lullaby](../src/christmas/polish_lullaby.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Poll Ha'Penny](../src/folk/poll_hapenny.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Polly Put the Kettle on](../src/folk/polly_put_the_kettle_on.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Polly Wolly Doodle](../src/folk/polly_wolly_doodle.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Polska Från Hälleforsnäs](../src/folk/polska_fran_halleforsnas.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Pom-pom, pom-pom-pom](../src/folk/pom_pom_pom_pom_pom.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Pomp and Circumstance March No. 1](../src/classical/pomp_and_circumstance_march_no_1.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Poor Little Angeline](../src/openbook/p/poor_little_angeline.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Poor Little Fool](../src/rockbook/ricky_nelson/poor_little_fool.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Pop Goes the Weasel](../src/folk/pop_goes_the_weasel.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Pop Waltz](../src/pop/pop_waltz.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 11 |
| [Poppa Piccolino](../src/pop/poppa_piccolino.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Por Una Cabeza](../src/openbook/p/por_una_cabeza.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 4, 14, 15, 16, 17, 25, 32; Notice; Index; Endings: 32 |
| [Port Na bPúcaí](../src/folk/port_na_bpucai.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Portland Fancy](../src/folk/portland_fancy.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Portsmouth](../src/folk/portsmouth.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Pourquoi Pas](../src/pop/pourquoi_pas.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Powder Your Face With Sunshine](../src/openbook/p/powder_your_face_with_sunshine.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Endings: 47 |
| [Praise The Lord And Pass The Ammunition](../src/openbook/p/praise_the_lord_and_pass_the_ammunition.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Praise The Lord, Ye Heavens Adore Him](../src/gospel/praise_the_lord_ye_heavens_adore_him.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Praise Ye the Lord, the Almighty](../src/gospel/praise_ye_the_lord_the_almighty.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Precession of the Equinoxes](../src/openbook/p/precession_of_the_equinoxes.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 27; Notice; Index |
| [Precious Lord, Take My Hand](../src/gospel/precious_lord_take_my_hand.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Precious Memories](../src/gospel/precious_memories.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [President Garfield's](../src/folk/president_garfields.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Press On](../src/gospel/press_on.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 5, 6, 7, 9, 11, 35, 36, 60, 61, 62 |
| [Pretend](../src/openbook/p/pretend.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Pretend You Don't See Her](../src/openbook/p/pretend_you_dont_see_her.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 7, 39 |
| [Pretty Baby](../src/openbook/p/pretty_baby.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Pretty Blue Eyes](../src/pop/pretty_blue_eyes.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Pretty Girl](../src/pop/pretty_girl.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Pretty Paper](../src/christmas/pretty_paper.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 50; Notice; Index; Route: segno at 2, "To Coda" at 15, "D.S. al Coda" at 49, coda at 50 |
| [Primrose Lane](../src/pop/primrose_lane.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Primrose Polka](../src/folk/primrose_polka.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Prince Ali](../src/pop/prince_ali.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 2, 4, 6, 26, 32, 49, 50, 53, 54, 61, 68, 71, 72, 73, 75; No chords |
| [Prince Charlie](../src/folk/prince_charlie.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Princess Beatrice](../src/folk/princess_beatrice.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Princess Leia's Theme](../src/pop/princess_leias_theme.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Princess Margaret](../src/folk/princess_margaret.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Princess Royal](../src/folk/princess_royal.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Priscilla](../src/pop/priscilla.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 40 |
| [Prisoner Of Love](../src/openbook/p/prisoner_of_love.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 24; Notice; Index |
| [Private Ass And Cart](../src/folk/private_ass_and_cart.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Prière Scout](../src/gospel/priere_scout.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Promise Me You'll Remember](../src/openbook/p/promise_me_youll_remember.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 1, 1, 2, 3, 3, 4, 4, 5, 5, 6, 7, 7, 8, 8, 9, 9, 10, 11, 11, 12, 13, 14, 14, 14, 15, 15, 15, 16, 16, 17, 17, 17, 18, 19, 19, 19, 20, 21, 21, 21, 22, 22, 23, 24, 24, 25, 25, 26, 27, 27, 28, 28, 29, 29, 30, 31, 31, 32, 32, 49; Notice; Page; Route: segno at 25, "To Coda" at 39, "D.S. al Coda" at 49, coda at 50 |
| [Propaganda](../src/rockbook/sparks/propaganda.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Proud Mary](../src/rockbook/creedence_clearwater_revival/proud_mary.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Providence](../src/folk/providence.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Puanani](../src/folk/puanani.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Puff, The Magic Dragon](../src/folk/puff_the_magic_dragon.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Pull The Knife And Stick It Again](../src/folk/pull_the_knife_and_stick_it_again.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Puppet On A String](../src/pop/puppet_on_a_string.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Puppy Love](../src/pop/puppy_love.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Pussy Cat Dues](../src/openbook/p/pussy_cat_dues.ly.tera) | Initial 328 | M, S, B | Notice |
| [Put A Little Love In Your Heart](../src/pop/put_a_little_love_in_your_heart.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: repeat end assumed at 38 |
| [Put Another Log On The Fire](../src/country/put_another_log_on_the_fire.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 31, "D.C. al Fine" at 64 |
| [Put Me In The Big Chest](../src/folk/put_me_in_the_big_chest.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Put on Your Old Grey Bonnet](../src/openbook/p/put_on_your_old_grey_bonnet.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 36, "D.S. al Fine" at 53, "Fine" at 55; Endings: malformed repeat/ending markup flattened |
| [Put The Blame On Mame](../src/openbook/p/put_the_blame_on_mame.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 15, 23, 26; Notice; Index; Endings: forward repeat assumed at 1; Ties: 15 |
| [Put Your Arms Around Me, Honey](../src/openbook/p/put_your_arms_around_me_honey.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Put Your Dreams Away](../src/openbook/p/put_your_dreams_away.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 4, 41; Notice; Page |
| [Put Your Head on My Shoulder](../src/pop/put_your_head_on_my_shoulder.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 16; Notice; Index; Endings: 33 |
| [Puttin' on the Ritz](../src/openbook/p/puttin_on_the_ritz.ly.tera) | Initial 328 | M, S, B | Spacing: 16, 23, 31, 48, 49 |
| [Páidín Ó Raifeartaigh](../src/folk/paidin_o_raifeartaigh.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Pál, Kata, Péter, jó reggelt](../src/folk/pal_kata_peter_jo_reggelt.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Quando me'n vo' (Musetta's Waltz)](../src/classical/quando_men_vo_musettas_waltz.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 7, 23, 27, 39, 46; Notice; Index |
| [Quando, Quando, Quando (Tell Me When)](../src/openbook/q/quando_quando_quando_tell_me_when.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Quartermaster's Store](../src/openbook/q/quartermasters_store.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Quattro anni luce](../src/openbook/q/quattro_anni_luce.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Que Sera, Sera](../src/openbook/q/que_sera_sera.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Queen Of The Fairies](../src/folk/queen_of_the_fairies.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Queen Victoria](../src/folk/queen_victoria.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Queen's Fancy](../src/folk/queens_fancy.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Question Mark](../src/openbook/q/question_mark.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: segno at 2, Fine at 5, D.S. at 14 |
| [Qui peut faire de la voile sans vent?](../src/folk/qui_peut_faire_de_la_voile_sans_vent.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Quietly](../src/pop/quietly.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 11, 40 |
| [Quigley's Reel](../src/folk/quigleys_reel.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Quinn's](../src/folk/quinns.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Quizas, Quizas, Quizas](../src/openbook/q/quizas_quizas_quizas.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 1, 3, 6, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 21, 24, 25, 28, 30, 32, 33, 34, 35, 37; Notice; Index |
| [Racoon Reel](../src/folk/racoon_reel.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Raggety Anne](../src/folk/raggety_anne.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Rags To Riches](../src/openbook/r/rags_to_riches.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 4, 8, 12, 16, 28; Notice; Index |
| [Ragtime Annie](../src/folk/ragtime_annie.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Ragtime Cowboy Joe](../src/openbook/r/ragtime_cowboy_joe.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Rain Until September](../src/pop/rain_until_september.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Rainbow Connection](../src/openbook/r/rainbow_connection.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Raindrops](../src/openbook/r/raindrops.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 13, 28; Notice; Page |
| [Raindrops Keep Fallin' On My Head](../src/pop/raindrops_keep_fallin_on_my_head.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Raining In My Heart](../src/rockbook/buddy_holly/raining_in_my_heart.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Rainy Days And Mondays](../src/pop/rainy_days_and_mondays.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 6, "To Coda" at 23, coda at 24, "D.S. al Coda" at 24, coda at 25, "coda" at 25; Endings: 32 |
| [Rainy Night in Georgia](../src/pop/rainy_night_in_georgia.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 4, 8, 23, 24, 36, 44, 52, 64, 68; Notice; Index |
| [Rakes of Kildare](../src/folk/rakes_of_kildare.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 9, 26 |
| [Rakish Paddy](../src/folk/rakish_paddy.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 17; No chords |
| [Ramblin' Rose](../src/openbook/r/ramblin_rose.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Rambling Rose](../src/openbook/r/rambling_rose.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Ramona](../src/openbook/r/ramona.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: backward repeat assumed at 32, empty final ending after 33 |
| [Range Expansion And Chorale](../src/pop/range_expansion_and_chorale.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 9; No chords |
| [Rattigan's](../src/folk/rattigans.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Rattlebones](../src/folk/rattlebones.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Rattlin' Roarin' Willie](../src/folk/rattlin_roarin_willie.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Rawhide](../src/pop/rawhide.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Endings: 39 |
| [Razzle Dazzle](../src/pop/razzle_dazzle.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: segno at 37, "To Coda" at 47, "D.S. al Coda" at 60, "Coda" at 62 |
| [Ready To Take A Chance Again](../src/pop/ready_to_take_a_chance_again.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 9, 10, 48, 49; Notice; Page; Route: segno at 19, "To Coda" at 27, "D.S. al Coda" at 39, coda at 40 |
| [Real Live Girl](../src/openbook/r/real_live_girl.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 38, 42, 43; Notice; Index; Route: "Fine" at 44, "D.C. al Fine" at 52; Endings: forward repeat assumed at 1, backward repeat assumed at 40 |
| [Real Men](../src/rockbook/joe_jackson/real_men.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 4, 12, 16, 21, 23, 24, 25, 27, 28, 30, 31 |
| [Reality](../src/pop/reality.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 3, 8, 12, 17, 18, 20, 25, 26, 27; Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Reaping The Rye](../src/folk/reaping_the_rye.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Recado Bossa](../src/openbook/r/recado_bossa.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Recorda-Me](../src/openbook/r/recorda_me.ly.tera) | Initial 328 | M, S, B | Notice |
| [Rector At The Feis](../src/folk/rector_at_the_feis.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Red Haired Boy](../src/folk/red_haired_boy.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Red Haired Mary](../src/folk/red_haired_mary.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Red Prairie Dawn](../src/folk/red_prairie_dawn.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Red Red Wine](../src/pop/red_red_wine.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 3, 23; Notice; Index |
| [Red River Jig](../src/folk/red_river_jig.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Red River Valley](../src/folk/red_river_valley.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Red Roses for a Blue Lady](../src/openbook/r/red_roses_for_a_blue_lady.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Red Wing](../src/openbook/r/red_wing.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Redesdale Hornpipe](../src/folk/redesdale_hornpipe.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Redican's](../src/folk/redicans.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [Redican's Mother](../src/folk/redicans_mother.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [Reel Around The Fountain](../src/rockbook/smiths/reel_around_the_fountain.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 15, 21, 37, 53 |
| [Reel Béatrice](../src/folk/reel_beatrice.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Reel de Mattawa](../src/folk/reel_de_mattawa.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Reel De Montreal](../src/folk/reel_de_montreal.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Reel Des Voyageurs](../src/folk/reel_des_voyageurs.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Reel Du Pendu](../src/folk/reel_du_pendu.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Reel Eboulement](../src/folk/reel_eboulement.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Reel Eugène](../src/folk/reel_eugene.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Reel Saint-Antoine](../src/folk/reel_saint_antoine.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Reel à Ti-Mé](../src/folk/reel_a_ti_me.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Rejoice, the Lord Is King](../src/gospel/rejoice_the_lord_is_king.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Release Me](../src/openbook/r/release_me.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Remember](../src/openbook/r/remember.ly.tera) | Initial 328 | M, S, B | - |
| [Remember Pearl Harbor](../src/openbook/r/remember_pearl_harbor.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Remember When](../src/pop/remember_when.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Remembering](../src/openbook/r/remembering.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Remind Me](../src/openbook/r/remind_me.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 2, to coda at 23, D.S. at 41, coda at 42 |
| [Reminiscing](../src/pop/reminiscing.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 64 |
| [Repasz Band](../src/classical/repasz_band.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "Fine" at 134 |
| [Rest My Chemistry](../src/rockbook/interpol/rest_my_chemistry.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Retirés](../src/folk/retires.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Return From Fingal](../src/folk/return_from_fingal.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Return To Me](../src/openbook/r/return_to_me.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 16, 32, 34; Notice; Index; Endings: 32 |
| [Return To Sender](../src/rockbook/elvis_presley/return_to_sender.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 16 |
| [Revelation Song](../src/gospel/revelation_song.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 25, 26, 27, 29, 39, 42, 45, 46, 49, 61, 62, 63, 65, 74, 75, 76, 78 |
| [Reverie](../src/openbook/r/reverie.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Reën](../src/pop/reen.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Rhapsody In The Rain](../src/pop/rhapsody_in_the_rain.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 27, 29, 33, 35; Endings: forward repeat assumed at 40 |
| [Rheinlandmädel](../src/folk/rheinlandmadel.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 4, 16, 20, 28; Notice; Index; Route: segno at 22, "D.S." at 38, "Fine" at 39 |
| [Rhinestone Cowboy](../src/openbook/r/rhinestone_cowboy.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Rhubarb Sandwich](../src/folk/rhubarb_sandwich.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Rhymes And Reasons](../src/country/rhymes_and_reasons.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 27 |
| [Rhythm of the Rain](../src/pop/rhythm_of_the_rain.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 8, 16, 32; Notice; Index; Endings: forward repeat assumed at 1 |
| [Rhythm-a-Ning](../src/openbook/r/rhythm_a_ning.ly.tera) | Initial 328 | M, S, B | Notice |
| [Ribbon of Darkness](../src/rockbook/gordon_lightfoot/ribbon_of_darkness.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 11, 14, 17; Notice; Index; Route: segno at 5, segno at 36, "D.S." at 36; Endings: malformed repeat/ending markup flattened |
| [Richard Brennan's](../src/folk/richard_brennans.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Richard Dwyer's](../src/folk/richard_dwyers.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Rico Vacilon](../src/openbook/r/rico_vacilon.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Ricochet](../src/openbook/r/ricochet.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Ride A Mile](../src/folk/ride_a_mile.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Riding On A Load Of Hay](../src/folk/riding_on_a_load_of_hay.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Right Here Waiting](../src/pop/right_here_waiting.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Rights of Man](../src/folk/rights_of_man.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Rigs O' Mallow](../src/folk/rigs_o_mallow.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 15; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Ring Of Fire](../src/country/ring_of_fire.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 35; Endings: forward repeat assumed at 35, backward repeat assumed at 39 |
| [Ring Ring](../src/pop/ring_ring.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Ring, Telephone, Ring](../src/openbook/r/ring_telephone_ring.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Rip The Calico](../src/folk/rip_the_calico.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Rise Ye Lazy Fellow](../src/folk/rise_ye_lazy_fellow.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [River John Sunset](../src/folk/river_john_sunset.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [River Road](../src/country/river_road.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Rivers of Babylon](../src/pop/rivers_of_babylon.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Road to Dundee](../src/folk/road_to_dundee.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Road To Lisdoonvarna](../src/folk/road_to_lisdoonvarna.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Road To The Isles](../src/folk/road_to_the_isles.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Roamin' In The Gloamin'](../src/folk/roamin_in_the_gloamin.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Roaring Mary](../src/folk/roaring_mary.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Roaring Water](../src/folk/roaring_water.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 9, forward repeat assumed at 17; No chords |
| [Rob Roy](../src/folk/rob_roy.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Rob Roy MacGregor](../src/folk/rob_roy_macgregor.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Rochdale Coconut Dance](../src/folk/rochdale_coconut_dance.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Rock Around The Clock](../src/rockbook/bill_haley/rock_around_the_clock.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Rock of Ages](../src/gospel/rock_of_ages.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Rock-A-Billy](../src/rockbook/guy_mitchell/rock_a_billy.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Rockin' Around The Christmas Tree](../src/christmas/rockin_around_the_christmas_tree.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Rockin' Robin](../src/pop/rockin_robin.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: segno at 2, "D.S. al Coda" at 27, coda at 28 |
| [Rocky Mountain High](../src/country/rocky_mountain_high.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "D.S. al Coda" at 57, coda at 58 |
| [Rocky Top](../src/country/rocky_top.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Roddy McCorley](../src/folk/roddy_mccorley.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Rodney's Glory](../src/folk/rodneys_glory.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Rogha An Ghabha](../src/folk/rogha_an_ghabha.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Roisin Dubh](../src/folk/roisin_dubh.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Rollin' In](../src/folk/rollin_in.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Rolling In The Barrel](../src/folk/rolling_in_the_barrel.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Rolling In The Deep](../src/pop/rolling_in_the_deep.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, repeat end assumed at 24 |
| [Rolling In The Ryegrass](../src/folk/rolling_in_the_ryegrass.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Rolling Off A Log](../src/folk/rolling_off_a_log.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Rollstone Mountain](../src/folk/rollstone_mountain.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Roma nun fa' la stupida stasera](../src/pop/roma_nun_fa_la_stupida_stasera.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Roman Reel](../src/folk/roman_reel.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Romance](../src/classical/romance.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Romanza D'Amour](../src/classical/romanza_damour.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Romeo And Juliet](../src/rockbook/mark_knopfler/romeo_and_juliet.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 13, "To Coda" at 20, "D.S. al Coda" at 41, coda at 42 |
| [Rond De Loudéac](../src/folk/rond_de_loudeac.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Room Full Of Roses](../src/country/room_full_of_roses.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Rory O'More](../src/folk/rory_omore.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Rosalie](../src/openbook/r/rosalie.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 34, 36, 38; Notice; Page; Endings: 31 |
| [Rosc Catha Na Mumhan](../src/folk/rosc_catha_na_mumhan.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Rose Of England](../src/openbook/r/rose_of_england.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 16, 28; Notice; Index |
| [Rose of Washington Square](../src/openbook/r/rose_of_washington_square.ly.tera) | Initial 328 | M, S, B | - |
| [Rose Tree](../src/folk/rose_tree.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Rose, Rose, I Love You](../src/folk/rose_rose_i_love_you.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, forward repeat assumed at 18 |
| [Roses Are Red (My Love)](../src/pop/roses_are_red_my_love.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 19; Notice; Index; Route: segno at 2, "Fine" at 20, "D.S. al Fine" at 36; Endings: malformed repeat/ending markup flattened |
| [Roses et papillons](../src/folk/roses_et_papillons.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "FINE" at 24, "D.C." at 32; No chords |
| [Roses Of Picardy](../src/openbook/r/roses_of_picardy.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 21; Notice; Page |
| [Rosie Finn's Favourite](../src/folk/rosie_finns_favourite.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Rosin The Beau](../src/folk/rosin_the_beau.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Roslyn Castle](../src/folk/roslyn_castle.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 10 |
| [Ross's Reel](../src/folk/rosss_reel.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Rothbury Hills](../src/folk/rothbury_hills.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Rothiemurchus Rant](../src/folk/rothiemurchus_rant.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Round And Round](../src/pop/round_and_round.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Round Her Neck She Wears A Yeller Ribbon](../src/openbook/r/round_her_neck_she_wears_a_yeller_ribbon.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Round The Horn](../src/folk/round_the_horn.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Row, Row, Row](../src/openbook/r/row_row_row.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Rowing From Isla To Uist](../src/folk/rowing_from_isla_to_uist.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Rowsome's](../src/folk/rowsomes.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Roxanne](../src/rockbook/sting/roxanne.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 34, 36, 38, 40, 42; Endings: forward repeat assumed at 41 |
| [Roxburgh Castle](../src/folk/roxburgh_castle.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Royal Telephone](../src/gospel/royal_telephone.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 31 |
| [Rub-A-Dub-Dub](../src/country/rub_a_dub_dub.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Ruby](../src/openbook/r/ruby.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Rudolph The Red-Nosed Reindeer](../src/christmas/rudolph_the_red_nosed_reindeer.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Rufty Tufty](../src/folk/rufty_tufty.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Ruidhle Mo Nighean Donn](../src/folk/ruidhle_mo_nighean_donn.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Rule, Britannia!](../src/folk/rule_britannia.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Rum And Coca-Cola](../src/pop/rum_and_coca_cola.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Run for Cover](../src/openbook/r/run_for_cover.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Run, Rabbit, Run](../src/folk/run_rabbit_run.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Runaway](../src/rockbook/del_shannon/runaway.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Runnin' Wild](../src/openbook/r/runnin_wild.ly.tera) | Initial 328 | M, S, B | - |
| [Running Bear](../src/pop/running_bear.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Rural Life](../src/folk/rural_life.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 5, 74; Route: segno at 8, "Fine" at 23, "D.S. al Fine" at 87 |
| [Russ Allen](../src/folk/russ_allen.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Russian Dance](../src/folk/russian_dance.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Russian Lullaby](../src/openbook/r/russian_lullaby.ly.tera) | Initial 328 | M, S, B | - |
| [Rustan's Dream](../src/folk/rustans_dream.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Ryan's Rant](../src/folk/ryans_rant.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 6, forward repeat assumed at 10, forward repeat assumed at 14 |
| [Ryestraw](../src/folk/ryestraw.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Rád Bízom](../src/gospel/rad_bizom.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 8, "D.C. al Fine" at 14 |
| [Rámás Csizmát Visel A Babám](../src/folk/ramas_csizmat_visel_a_babam.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1 |
| [Részeg Vagyok, Rózsám](../src/folk/reszeg_vagyok_rozsam.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Róla Beszél Fű, Virág](../src/gospel/rola_beszel_fu_virag.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [S'posin'](../src/openbook/s/sposin.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Sabor A Mi](../src/openbook/s/sabor_a_mi.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Sackett's Harbor](../src/folk/sacketts_harbor.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Sad](../src/rockbook/maroon_5/sad.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Sad Movies (Make Me Cry)](../src/pop/sad_movies_make_me_cry.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Sad Songs And Waltzes](../src/country/sad_songs_and_waltzes.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Saddle The Pony](../src/folk/saddle_the_pony.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Sadie (The Cleaning Lady)](../src/pop/sadie_the_cleaning_lady.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "D.S." at 32; Endings: repeat end assumed at 33 |
| [Sadlers Wells](../src/folk/sadlers_wells.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Saginaw, Michigan](../src/country/saginaw_michigan.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Sail Along, Silv'ry Moon](../src/openbook/s/sail_along_silvry_moon.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Sail Away Ladies](../src/folk/sail_away_ladies.ly.tera) | Batch 26 (400) | M, S, B, E | Ties: 18; No chords |
| [Sailing](../src/rockbook/rod_stewart/sailing.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Sailing Into Walpole's Marsh](../src/folk/sailing_into_walpoles_marsh.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Sailor](../src/pop/sailor.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Sailor's Wife](../src/folk/sailors_wife.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Saint Anne's](../src/folk/saint_annes.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [Saint Patrick's Day in the Morning](../src/folk/saint_patricks_day_in_the_morning.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Saint Vincent Branle Des Vignerons](../src/folk/saint_vincent_branle_des_vignerons.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: 8, 18; No chords |
| [Saints Will Rise](../src/gospel/saints_will_rise.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Sally](../src/openbook/s/sally.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Sally Gardens](../src/folk/sally_gardens.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 11 |
| [Sally Hunter](../src/folk/sally_hunter.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Sally In The Garden](../src/folk/sally_in_the_garden.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Sally Picker](../src/folk/sally_picker.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Sallylun Jig](../src/folk/sallylun_jig.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Salmon Tails](../src/folk/salmon_tails.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Salto Mortale](../src/pop/salto_mortale.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Salut D'Amour](../src/classical/salut_damour.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Samba De Janeiro (Celebration Suite)](../src/openbook/s/samba_de_janeiro_celebration_suite.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Samba for Carmen](../src/openbook/s/samba_for_carmen.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: coda at 46, coda at 49; Endings: malformed repeat/ending markup flattened |
| [Samba Pa Ti](../src/rockbook/santana/samba_pa_ti.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Samba triste](../src/openbook/s/samba_triste.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 13 |
| [Sambinha](../src/openbook/s/sambinha.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Sambroso](../src/openbook/s/sambroso.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 36, "D.C. al Fine" at 38 |
| [Same Old Saturday Night](../src/openbook/s/same_old_saturday_night.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [San Antonio Rose](../src/openbook/s/san_antonio_rose.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [San Fernando Valley](../src/openbook/s/san_fernando_valley.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [San Francisco](../src/openbook/s/san_francisco.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 15, 20, 24; Notice; Page |
| [San Francisco Bay Blues](../src/openbook/s/san_francisco_bay_blues.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Sand In My Shoes](../src/openbook/s/sand_in_my_shoes.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 1, 2, 4, 11, 26, 37, 38; Notice; Index |
| [Sandu](../src/openbook/s/sandu.ly.tera) | Initial 328 | M, S, B | Notice; Route: to coda at 10, coda at 28 |
| [Sandy Cameron](../src/folk/sandy_cameron.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Sandy River Belle](../src/folk/sandy_river_belle.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Santa Baby](../src/christmas/santa_baby.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 11, 19, 35, 37, 38; Notice; Index |
| [Santa Claus Is Coming To Town](../src/openbook/s/santa_claus_is_coming_to_town.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Santa Lucia](../src/openbook/s/santa_lucia.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Santa, Bring My Baby Back (To Me)](../src/christmas/santa_bring_my_baby_back_to_me.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Santeria](../src/rockbook/sublime/santeria.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 23 |
| [Sarah Hobbs](../src/folk/sarah_hobbs.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Saratoga](../src/folk/saratoga.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Sarga Csiko, Selyem Nyereg](../src/folk/sarga_csiko_selyem_nyereg.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Satan Your Kingdom Must Come Down](../src/rockbook/robert_plant/satan_your_kingdom_must_come_down.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Satin Sheets](../src/country/satin_sheets.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "D.C. al Fine" at 33; Endings: forward repeat assumed at 1 |
| [Saturday Night](../src/openbook/s/saturday_night.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 3, 7, 19, 23, 28; Notice; Index |
| [Save the Last Dance for Me](../src/pop/save_the_last_dance_for_me.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 66; Notice; Page |
| [Save Tonight](../src/rockbook/eagle_eye_cherry/save_tonight.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 43; Notice; Index; Endings: forward repeat assumed at 1 |
| [Save Your Love For Me](../src/openbook/s/save_your_love_for_me.ly.tera) | Initial 328 | M, S, B | - |
| [Say 'Si, Si'](../src/openbook/s/say_si_si.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Say It Isn't So](../src/openbook/s/say_it_isnt_so.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 31; Notice; Page; Endings: 31; Ties: 15 |
| [Say It Over And Over Again](../src/openbook/s/say_it_over_and_over_again.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Say It With Music](../src/openbook/s/say_it_with_music.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Say Say Say](../src/pop/say_say_say.ly.tera) | Batch 11 (200) | M, S, B, E | Spacing: 97; Notice; Index |
| [Say Something Sweet To Your Sweetheart](../src/openbook/s/say_something_sweet_to_your_sweetheart.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Say, Has Anybody Seen My Sweet Gypsy Rose](../src/pop/say_has_anybody_seen_my_sweet_gypsy_rose.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 9, "To Coda" at 23, "D.S. al Coda" at 35, coda at 36, "Coda" at 36 |
| [Sayonara](../src/openbook/s/sayonara.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Scarborough Fair](../src/folk/scarborough_fair.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 22; Notice; Index; Endings: forward repeat assumed at 17, backward repeat assumed at 32 |
| [Scarlet Ribbons](../src/folk/scarlet_ribbons.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Scatter The Mud](../src/folk/scatter_the_mud.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Scatter-Brain](../src/openbook/s/scatter_brain.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Scattery Island](../src/folk/scattery_island.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Schenkt Man Sich Rosen In Tirol](../src/classical/schenkt_man_sich_rosen_in_tirol.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Schlaflied Für Anne](../src/folk/schlaflied_fur_anne.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [School Days](../src/openbook/s/school_days.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Schottis Från Norrbotten](../src/folk/schottis_fran_norrbotten.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Scions, Scions, Scions Du Bois](../src/folk/scions_scions_scions_du_bois.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Scollys](../src/folk/scollys.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Scotch and Soda](../src/openbook/s/scotch_and_soda.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Scotch Mary](../src/folk/scotch_mary.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Scotland The Brave](../src/folk/scotland_the_brave.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Scots Wha Hae](../src/folk/scots_wha_hae.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Scottish Caddie](../src/folk/scottish_caddie.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Scottish Circassian Circle](../src/folk/scottish_circassian_circle.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Scottish Reform](../src/folk/scottish_reform.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Scully Casey's](../src/folk/scully_caseys.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Sea Of Love](../src/pop/sea_of_love.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 7, "D.C. al Coda" at 15, coda at 16; Endings: forward repeat assumed at 1 |
| [Sealed With a Kiss](../src/pop/sealed_with_a_kiss.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Seamus Cooley's](../src/folk/seamus_cooleys.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Seamus Ennis'](../src/folk/seamus_ennis.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Seamus O'Brien](../src/folk/seamus_obrien.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Sean Hayes'](../src/folk/sean_hayes.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Sean Reid's](../src/folk/sean_reids.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Sean Tiobrad Arann](../src/folk/sean_tiobrad_arann.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [Seasick, Yet Still Docked](../src/rockbook/morrissey/seasick_yet_still_docked.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 6, 7, 12, 24, 31, 41, 43, 45, 58, 59, 66, 72, 94, 95 |
| [Seasons In The Sun](../src/pop/seasons_in_the_sun.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 8, "D.S. al Coda" at 48, coda at 49 |
| [Secret Agent Man](../src/pop/secret_agent_man.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 1, 2, 3, 4, 28, 29, 30, 31; Notice; Index |
| [Secret Love](../src/openbook/s/secret_love.ly.tera) | Initial 328 | M, S, B | Notice |
| [Security Joan](../src/rockbook/donald_fagen/security_joan.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [See Amid The Winter's Snow](../src/christmas/see_amid_the_winters_snow.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [See You Later, Alligator](../src/rockbook/bill_haley/see_you_later_alligator.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Seeing Other People](../src/rockbook/belle_and_sebastian/seeing_other_people.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 68; Endings: forward repeat assumed at 1, 34 |
| [Seems Like Old Times](../src/openbook/s/seems_like_old_times.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 9, 16, 48, 50; Notice; Page |
| [Sej, a tari réten](../src/folk/sej_a_tari_reten.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Self-Portrait in Three Colors](../src/openbook/s/self_portrait_in_three_colors.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 2, 4, 5, 16, 17; Notice; Page; Ties: 11 |
| [Semper Fidelis](../src/classical/semper_fidelis.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Send In The Clowns](../src/openbook/s/send_in_the_clowns.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 18; Notice; Page |
| [Send Me The Pillow That You Dream On](../src/country/send_me_the_pillow_that_you_dream_on.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Sent For You Yesterday](../src/openbook/s/sent_for_you_yesterday.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 12; Notice; Index |
| [Sentimental Me](../src/openbook/s/sentimental_me.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Senza Fine](../src/openbook/s/senza_fine.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Senza Mamma](../src/folk/senza_mamma.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [September in the Rain](../src/openbook/s/september_in_the_rain.ly.tera) | Initial 328 | M, S, B, V, E, P | Spacing: 8, 20 |
| [September Morn](../src/pop/september_morn.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Serenade (From The Student Prince)](../src/openbook/s/serenade_from_the_student_prince.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Serenade In Blue](../src/openbook/s/serenade_in_blue.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 7, 8, 15, 30; Notice; Page |
| [Serenade In The Night](../src/openbook/s/serenade_in_the_night.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Serenade Of The Bells](../src/openbook/s/serenade_of_the_bells.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Serenade to Spring](../src/pop/serenade_to_spring.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Serenata](../src/openbook/s/serenata.ly.tera) | Initial 328 | M, S, B | - |
| [Sergeant Cahill](../src/folk/sergeant_cahill.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Sergeant Early's Dream](../src/folk/sergeant_earlys_dream.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Sesame Street Theme](../src/pop/sesame_street_theme.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Set Américain](../src/folk/set_americain.ly.tera) | Batch 25 (400) | M, S, B, E | Ties: 9; Endings: forward repeat assumed at 10; No chords |
| [Set De La Baie St Paul](../src/folk/set_de_la_baie_st_paul.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Set Fire To The Rain](../src/pop/set_fire_to_the_rain.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Sevemedim Kara Gözlüm](../src/pop/sevemedim_kara_gozlum.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 22, segno at 47; No chords |
| [Seven Lonely Days](../src/pop/seven_lonely_days.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Seven Of Eight](../src/folk/seven_of_eight.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Seven Spanish Angels](../src/country/seven_spanish_angels.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Seven Stars](../src/folk/seven_stars.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Seventy Second's Farewell](../src/folk/seventy_seconds_farewell.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Seventy Six Trombones](../src/openbook/s/seventy_six_trombones.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Sex Is On Fire](../src/rockbook/kings_of_leon/sex_is_on_fire.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 3, 11, 18, 27, 36, 52, 60; Endings: forward repeat assumed at 25 |
| [Seán Buí](../src/folk/sean_bui.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Seán Coughlin's](../src/folk/sean_coughlins.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Seán Sa Cheo](../src/folk/sean_sa_cheo.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [Sgiandubh](../src/folk/sgiandubh.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Sh-Boom (Life Could Be A Dream)](../src/rockbook/chords/sh_boom_life_could_be_a_dream.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Shadow Waltz](../src/openbook/s/shadow_waltz.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Shadows In The Moonlight](../src/openbook/s/shadows_in_the_moonlight.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Shadows Of The Night](../src/pop/shadows_of_the_night.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 63 |
| [Shady Grove](../src/folk/shady_grove.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Shake Me, I Rattle](../src/pop/shake_me_i_rattle.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Shall we Dance](../src/openbook/s/shall_we_dance.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Shandon Bells](../src/folk/shandon_bells.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Shane O'Neill's March](../src/folk/shane_oneills_march.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Shane's Fancy](../src/folk/shanes_fancy.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Shangri-La](../src/openbook/s/shangri_la.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 4, 22, 35; Notice; Index |
| [Shchedryk](../src/christmas/shchedryk.ly.tera) | Initial 328 | M, S, B | - |
| [She](../src/openbook/s/she.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 9; Notice; Page; Route: segno at 1, "To Coda" at 7, "D.S. al Coda" at 19, coda at 20; Endings: 8 |
| [She Believes In Me](../src/pop/she_believes_in_me.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [She Caught the Katy and Left Me a Mule to Ride](../src/rockbook/taj_mahal/she_caught_the_katy_and_left_me_a_mule_to_ride.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 10, 11, 14, 15, 19, 23, 29, 40, 41, 44, 45, 49; Endings: malformed repeat/ending markup flattened; No chords |
| [She Hasn't The Thing She Thought She Had](../src/folk/she_hasnt_the_thing_she_thought_she_had.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [She Loves Me](../src/openbook/s/she_loves_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [She Moved Through The Fair](../src/folk/she_moved_through_the_fair.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [She Reminds Me Of You](../src/openbook/s/she_reminds_me_of_you.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [She said la la la](../src/pop/she_said_la_la_la.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "FINE" at 33; Endings: malformed repeat/ending markup flattened |
| [She Said She Couldn't Dance](../src/folk/she_said_she_couldnt_dance.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [She Thinks I Still Care](../src/country/she_thinks_i_still_care.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "D.S.alCoda" at 37, "Coda" at 38 |
| [She Wears My Ring](../src/country/she_wears_my_ring.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [She Wears Red Feathers](../src/pop/she_wears_red_feathers.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [She Will Be Loved](../src/rockbook/maroon_5/she_will_be_loved.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 14, 40; Route: segno at 17, coda at 35, "D.S. al Coda" at 48 |
| [She'll Always Remember](../src/openbook/s/shell_always_remember.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [She'll Be Coming Round The Mountain](../src/folk/shell_be_coming_round_the_mountain.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [She's A Fool](../src/pop/shes_a_fool.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 6, 8, 22, 24, 38 |
| [She's A Lassie From Lancashire](../src/openbook/s/shes_a_lassie_from_lancashire.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [She's Always A Woman](../src/rockbook/billy_joel/shes_always_a_woman.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 17, "To Coda" at 29, "D.S. al Coda" at 34, coda at 35 |
| [She's Like the Wind](../src/pop/shes_like_the_wind.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 39 |
| [She's Not You](../src/rockbook/elvis_presley/shes_not_you.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Sheards of Foula](../src/folk/sheards_of_foula.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Sheepskins And Beeswax](../src/folk/sheepskins_and_beeswax.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Sheffield Hornpipe](../src/folk/sheffield_hornpipe.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Sheila](../src/pop/sheila.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Sheila Coyle's](../src/folk/sheila_coyles.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Sheila Take A Bow](../src/rockbook/smiths/sheila_take_a_bow.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 13, 19, 33, 36, 43 |
| [Sheltered In The Arms Of God](../src/gospel/sheltered_in_the_arms_of_god.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Ties: 38 |
| [Shenandoah](../src/folk/shenandoah.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Shepherd's Hey](../src/folk/shepherds_hey.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Shepton Reel](../src/folk/shepton_reel.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 6; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Sherlock's](../src/folk/sherlocks.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Shetland Boston](../src/folk/shetland_boston.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Shilo](../src/pop/shilo.ly.tera) | Batch 11 (200) | M, S, B, E | Spacing: 26; Notice; Index |
| [Shine On Harvest Moon](../src/openbook/s/shine_on_harvest_moon.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Shine On You Crazy Diamond](../src/rockbook/pink_floyd/shine_on_you_crazy_diamond.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Shine Through My Dreams](../src/openbook/s/shine_through_my_dreams.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 12; Notice; Index |
| [Ship Ahoy!](../src/folk/ship_ahoy.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Shoe Shine Boy](../src/openbook/s/shoe_shine_boy.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Shoe The Donkey](../src/folk/shoe_the_donkey.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Shoes With Wings On](../src/openbook/s/shoes_with_wings_on.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Should I](../src/openbook/s/should_i.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Shove The Pig's Foot A Little Closer To The Fire](../src/folk/shove_the_pigs_foot_a_little_closer_to_the_fire.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Show Me The Way To Go Home](../src/openbook/s/show_me_the_way_to_go_home.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Si tu savais](../src/openbook/s/si_tu_savais.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Siboney](../src/openbook/s/siboney.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Sierra Sue](../src/openbook/s/sierra_sue.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 16; Notice; Index |
| [Silence is Golden](../src/pop/silence_is_golden.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Silent Night](../src/christmas/silent_night.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Silhouettes](../src/pop/silhouettes.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Silly Love Songs](../src/rockbook/paul_mccartney/silly_love_songs.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Silver Bells](../src/openbook/s/silver_bells.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 36 |
| [Silver Dollar](../src/openbook/s/silver_dollar.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Silver Threads Among The Gold](../src/folk/silver_threads_among_the_gold.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Silver Threads And Golden Needles](../src/country/silver_threads_and_golden_needles.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 23, 26, 30, 38, 41; Notice; Index; Endings: 39 |
| [Silver Wings In The Moonlight](../src/openbook/s/silver_wings_in_the_moonlight.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 14; Endings: 7 |
| [Simone](../src/openbook/s/simone.ly.tera) | Initial 328 | M, S, B | Notice |
| [Simple Gifts](../src/folk/simple_gifts.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Sin Sentimiento](../src/openbook/s/sin_sentimiento.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 22, 50 |
| [Since I Don't Have You](../src/pop/since_i_dont_have_you.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 32; Notice; Index |
| [Since I Fell For You](../src/openbook/s/since_i_fell_for_you.ly.tera) | Initial 328 | M, S, B | Spacing: 1, 3, 5, 7, 9, 11, 13, 26, 28, 30, 33 |
| [Since I Met You Baby](../src/pop/since_i_met_you_baby.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Sincerely](../src/pop/sincerely.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 8, 16, 32, 34, 35; Notice; Index; Endings: 32 |
| [Sing](../src/openbook/s/sing.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Sing As We Go](../src/folk/sing_as_we_go.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Sing Me A Song Of The Islands](../src/folk/sing_me_a_song_of_the_islands.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Sing We Now Of Christmas](../src/christmas/sing_we_now_of_christmas.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Sing You Sinners](../src/openbook/s/sing_you_sinners.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Sing, Sing, Sing](../src/openbook/s/sing_sing_sing.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Singing Bamboo](../src/folk/singing_bamboo.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Singing In The Rain](../src/openbook/s/singing_in_the_rain.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 32; Notice; Index |
| [Singing of the Travels](../src/folk/singing_of_the_travels.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Singing The Blues](../src/openbook/s/singing_the_blues.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 29 |
| [Single Girl](../src/pop/single_girl.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Sinner Man](../src/folk/sinner_man.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Sinterklaas Is Jarig](../src/christmas/sinterklaas_is_jarig.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Sinterklaas Kapoentje](../src/christmas/sinterklaas_kapoentje.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Sinterklaasje Bonne Bonne Bonne](../src/christmas/sinterklaasje_bonne_bonne_bonne.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Sinterklaasje Kom Maar Binnen Met Je Knecht](../src/christmas/sinterklaasje_kom_maar_binnen_met_je_knecht.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Siobhán Ní Dhuibhir](../src/folk/siobhan_ni_dhuibhir.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Sioux City Sue](../src/country/sioux_city_sue.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 37 |
| [Sir Duke](../src/pop/sir_duke.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 12, "D.C. al Coda" at 28, coda at 33 |
| [Sir Phillip McHugh](../src/folk/sir_phillip_mchugh.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Sir Roger de Coverley](../src/folk/sir_roger_de_coverley.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 6 |
| [Sir Sidney Smith](../src/folk/sir_sidney_smith.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Siuil A Ruin](../src/folk/siuil_a_ruin.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Sixpenny Money](../src/folk/sixpenny_money.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Sixteen Candles](../src/pop/sixteen_candles.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 5, 6, 12, 13, 19, 29, 43, 45, 46; Notice; Index; Ties: 52 |
| [Sixteen Going On Seventeen](../src/openbook/s/sixteen_going_on_seventeen.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 4, 18; Notice; Page |
| [Sixteen Tons](../src/country/sixteen_tons.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Skelton's](../src/folk/skeltons.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Skibbereen](../src/folk/skibbereen.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Skid Row (Downtown)](../src/pop/skid_row_downtown.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 77; Endings: malformed repeat/ending markup flattened |
| [Skip To My Lou](../src/folk/skip_to_my_lou.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Endings: 33 |
| [Skokiaan](../src/openbook/s/skokiaan.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Sky's The Limit!](../src/pop/skys_the_limit.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Skye Air](../src/folk/skye_air.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Skye Boat Song](../src/folk/skye_boat_song.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "Fine" at 16, "3 repeats then D.C.al fine" at 32 |
| [Skyfall](../src/pop/skyfall.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 3, 8, 9, 15, 38; Endings: forward repeat assumed at 39 |
| [Slan Le Maigh](../src/folk/slan_le_maigh.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Sleep Soond Ida Mornin'](../src/folk/sleep_soond_ida_mornin.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Sleep Walk](../src/pop/sleep_walk.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Sleep, My Little Jesus](../src/christmas/sleep_my_little_jesus.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Sleeping Single In A Double Bed](../src/country/sleeping_single_in_a_double_bed.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 16, "D.C. al Fine" at 33 |
| [Sleepy Lagoon](../src/openbook/s/sleepy_lagoon.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Sleepy Maggie](../src/folk/sleepy_maggie.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Sleepy Time Gal](../src/openbook/s/sleepy_time_gal.ly.tera) | Initial 328 | M, S, B | Spacing: 32 |
| [Sleigh Ride](../src/openbook/s/sleigh_ride.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Sliabh Na mBan](../src/folk/sliabh_na_mban.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Sliabh Russell](../src/folk/sliabh_russell.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Slipping Away](../src/pop/slipping_away.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Sloop John B](../src/rockbook/beach_boys/sloop_john_b.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Slow Hand](../src/pop/slow_hand.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Slow Hot Wind](../src/openbook/s/slow_hot_wind.ly.tera) | Initial 328 | M, S, B | Notice |
| [Slow March for Pipers](../src/folk/slow_march_for_pipers.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Slow Motion](../src/openbook/s/slow_motion.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Slow Poke](../src/country/slow_poke.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 4, 8, 14, 16, 20; Notice; Index; Endings: 31 |
| [Slowly](../src/country/slowly.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Slängpolska Efter Byss-Kalle](../src/folk/slangpolska_efter_byss_kalle.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Slängpolska Efter Juringius](../src/folk/slangpolska_efter_juringius.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Small Fry](../src/openbook/s/small_fry.ly.tera) | Initial 328 | M, S, B | Notice |
| [Smash the Windows](../src/folk/smash_the_windows.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Smile](../src/openbook/s/smile.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 16, 33; Notice; Page |
| [Smiles](../src/openbook/s/smiles.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 16, 32; Notice; Page; Endings: 32 |
| [Smilin' Through](../src/openbook/s/smilin_through.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: segno at 6, "Fine" at 20, "D.S. al Fine" at 37 |
| [Smoke On The Water](../src/rockbook/deep_purple/smoke_on_the_water.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 6, "3rd time to Coda" at 35, "D.S. al Coda" at 48, coda at 49; Endings: forward repeat assumed at 41 |
| [Smoky Mokes](../src/openbook/s/smoky_mokes.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 19 |
| [Smooch](../src/openbook/s/smooch.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Smooth Operator](../src/pop/smooth_operator.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: segno at 33 |
| [Smooth Talk](../src/openbook/s/smooth_talk.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 18, 26; No chords |
| [Snake River](../src/folk/snake_river.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Snowbird](../src/country/snowbird.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 18 |
| [Snowflake](../src/country/snowflake.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Snug In The Blanket](../src/folk/snug_in_the_blanket.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 9, forward repeat assumed at 17; No chords |
| [Snuggled On Your Shoulder](../src/openbook/s/snuggled_on_your_shoulder.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [So Blue](../src/openbook/s/so_blue.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [So Danco Samba](../src/openbook/s/so_danco_samba.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [So Deep Is The Night (aka Tristesse)](../src/openbook/s/so_deep_is_the_night_aka_tristesse.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [So Do I](../src/openbook/s/so_do_i.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [So ein Pony (Immenhof)](../src/pop/so_ein_pony_immenhof.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [So Far Away](../src/rockbook/carole_king/so_far_away.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [So In Love](../src/openbook/s/so_in_love.ly.tera) | Initial 328 | M, S, B | - |
| [So Long, Big Time](../src/openbook/s/so_long_big_time.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 2, 4, 19, 35, 36, 37, 38, 94; Notice; Index; Endings: repeat end assumed at 95 |
| [So Long, It's Been Good To Know You](../src/folk/so_long_its_been_good_to_know_you.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [So Many Stars](../src/openbook/s/so_many_stars.ly.tera) | Initial 328 | M, S, B | Spacing: 36; Notice |
| [So Much](../src/pop/so_much.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [So Much In Love](../src/pop/so_much_in_love.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 9, 17, 19, 23, 35, 37, 39, 40; Notice; Index |
| [So Rare](../src/openbook/s/so_rare.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 36; Notice; Page |
| [So Round, So Firm, So Fully Packed](../src/country/so_round_so_firm_so_fully_packed.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [So Small](../src/country/so_small.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 17, "To Coda" at 40, "D.S. al Coda" at 60, coda at 61; No chords |
| [So Tired](../src/openbook/s/so_tired.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 7 |
| [So What's New](../src/openbook/s/so_whats_new.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 10; Ties: 18 |
| [So-so Polka](../src/folk/so_so_polka.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 1, forward repeat assumed at 17 |
| [Social Call](../src/openbook/s/social_call.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Soft Lights And Sweet Music](../src/openbook/s/soft_lights_and_sweet_music.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 17, 31, 32, 35, 36, 51, 52; Notice; Page |
| [Soft Shoe Song](../src/openbook/s/soft_shoe_song.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Route: segno at 2, "D.S. al Coda" at 17, coda at 18 |
| [Softly Yes](../src/openbook/s/softly_yes.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Softly, As I Leave You](../src/openbook/s/softly_as_i_leave_you.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 15, 32; Notice; Page; Endings: 24 |
| [Softly, Softly](../src/pop/softly_softly.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Sohase Mondd](../src/pop/sohase_mondd.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Sok számos esztendőket](../src/folk/sok_szamos_esztendoket.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Solamente una Vez](../src/openbook/s/solamente_una_vez.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 9; Notice; Page; Route: coda at 29, coda at 34 |
| [Soldier's Joy](../src/folk/soldiers_joy.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 2, forward repeat assumed at 10; No chords |
| [Soldiers Dance](../src/folk/soldiers_dance.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Soldiers' Chorus](../src/classical/soldiers_chorus.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Solitaire](../src/pop/solitaire.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Solitary Man](../src/pop/solitary_man.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Solomon Levi](../src/folk/solomon_levi.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Some Day](../src/openbook/s/some_day.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 24; Notice; Index |
| [Some Day My Heart Will Awake](../src/openbook/s/some_day_my_heart_will_awake.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 8, "Fine" at 39, "D.S. al Fine" at 51 |
| [Some Days Are Diamonds](../src/country/some_days_are_diamonds.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Some Girls Are Bigger Than Others](../src/rockbook/smiths/some_girls_are_bigger_than_others.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Some Other Blues](../src/openbook/s/some_other_blues.ly.tera) | Initial 328 | M, S, B | Notice |
| [Some Other Time](../src/openbook/s/some_other_time.ly.tera) | Initial 328 | M, S, B | Spacing: 32, 40 |
| [Some Sunday Morning](../src/openbook/s/some_sunday_morning.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 9; Notice; Index; Route: "To Coda" at 12, "D.C. al Coda" at 24, coda at 25 |
| [Some Sunny Day](../src/openbook/s/some_sunny_day.ly.tera) | Initial 328 | M, S, B | - |
| [Some Velvet Morning](../src/pop/some_velvet_morning.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Somebody Bad Stole De Wedding Bell](../src/openbook/s/somebody_bad_stole_de_wedding_bell.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Somebody Bigger Than You And I](../src/gospel/somebody_bigger_than_you_and_i.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 2, 8, 11, 13, 17, 19, 26; Notice; Index |
| [Somebody Else Is Taking My Place](../src/openbook/s/somebody_else_is_taking_my_place.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Somebody Loves Me](../src/openbook/s/somebody_loves_me.ly.tera) | Initial 328 | M, S, B | Spacing: 29 |
| [Somebody Prayed for Me](../src/gospel/somebody_prayed_for_me.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 5, 9, 24, 26, 28; Route: "To Coda" at 21, "Coda" at 23; No chords |
| [Somebody Stole My Gal](../src/openbook/s/somebody_stole_my_gal.ly.tera) | Initial 328 | M, S, B | - |
| [Somebody's Prayin'](../src/gospel/somebodys_prayin.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Someday](../src/openbook/s/someday.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Someday At Christmas](../src/christmas/someday_at_christmas.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: backward repeat assumed at 7, empty final ending after 8 |
| [Someday I'll Find You](../src/openbook/s/someday_ill_find_you.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Someone Like You](../src/pop/someone_like_you.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 8, 14, 15, 22, 24, 26, 27, 30, 45, 47, 49, 50, 53, 58, 60, 62, 64, 65, 68, 69; Endings: repeat end assumed at 69 |
| [Someone to Light up My Life](../src/openbook/s/someone_to_light_up_my_life.ly.tera) | Initial 328 | M, S, B | - |
| [Someone's Rocking My Dreamboat](../src/openbook/s/someones_rocking_my_dreamboat.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Someplace Green](../src/pop/someplace_green.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Somethin' Stupid](../src/pop/somethin_stupid.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 15, "D.C. al Coda" at 25, coda at 26 |
| [Something](../src/rockbook/beatles/something.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Something Beautiful](../src/gospel/something_beautiful.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Something Good](../src/openbook/s/something_good.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Something I Dreamed Last Night](../src/openbook/s/something_i_dreamed_last_night.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 16, 18, 20; Notice; Page |
| [Something Is Squeezing My Skull](../src/rockbook/morrissey/something_is_squeezing_my_skull.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 10 |
| [Something To Live For](../src/openbook/s/something_to_live_for.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Something To Remember You By](../src/openbook/s/something_to_remember_you_by.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 4, 8, 12, 18, 23, 28, 32, 33; Notice; Index; Endings: 31 |
| [Something Wonderful](../src/openbook/s/something_wonderful.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 41; Notice; Page |
| [Something's Got A Hold On Me](../src/pop/somethings_got_a_hold_on_me.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Something's Gotta Give](../src/openbook/s/somethings_gotta_give.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Sometimes](../src/openbook/s/sometimes.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Sometimes I Feel Like a Motherless Child](../src/openbook/s/sometimes_i_feel_like_a_motherless_child.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Sometimes I Wish I Were A Boy](../src/pop/sometimes_i_wish_i_were_a_boy.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Sometimes When We Touch](../src/pop/sometimes_when_we_touch.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 19, "Fine" at 35, "D.S. al Fine" at 47; Ties: 27, 31 |
| [Somewhere](../src/openbook/s/somewhere.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 35 |
| [Somewhere Along The Way](../src/openbook/s/somewhere_along_the_way.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Somewhere Between](../src/country/somewhere_between.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Somewhere In My Memory](../src/christmas/somewhere_in_my_memory.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Endings: 23 |
| [Somewhere In The Night](../src/openbook/s/somewhere_in_the_night.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Somewhere In Time](../src/pop/somewhere_in_time.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Somewhere Out There](../src/pop/somewhere_out_there.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 26, "D.C. al Coda" at 34, "Coda" at 36 |
| [Somewhere, My Love](../src/openbook/s/somewhere_my_love.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 23 |
| [Song And Dance Man](../src/openbook/s/song_and_dance_man.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Song For A Winter's Night](../src/country/song_for_a_winters_night.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 1; Notice; Index; Endings: forward repeat assumed at 1, 29 |
| [Song For Anna](../src/pop/song_for_anna.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 10, 37 |
| [Song for Guy](../src/rockbook/elton_john/song_for_guy.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "3rd time to coda" at 15, coda at 16, "D.C. al Coda" at 48, coda at 49, "Coda" at 49; Endings: malformed repeat/ending markup flattened |
| [Song For Ireland](../src/folk/song_for_ireland.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 12, 15, 20, 24, 27 |
| [Song For The Mira](../src/folk/song_for_the_mira.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Song from a Secret Garden](../src/pop/song_from_a_secret_garden.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Song of India](../src/openbook/s/song_of_india.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 6; Notice; Index |
| [Song of the Lonely Mountain](../src/pop/song_of_the_lonely_mountain.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 44, 48, 53, 55, 57, 58, 59, 63, 67, 69, 96, 98, 109, 113, 116, 120 |
| [Song Sung Blue](../src/openbook/s/song_sung_blue.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: "To Coda" at 10, "D.C. al Coda" at 20, coda at 21 |
| [Sonny Brogan's](../src/folk/sonny_brogans.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Sonny Murray's](../src/folk/sonny_murrays.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Sonny's](../src/folk/sonnys.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Sonnymoon for Two](../src/openbook/s/sonnymoon_for_two.ly.tera) | Initial 328 | M, S, B | Notice |
| [Soon](../src/openbook/s/soon.ly.tera) | Initial 328 | M, S, B | - |
| [Soon It's Gonna Rain](../src/openbook/s/soon_its_gonna_rain.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 24; Notice; Page |
| [Soprik A Papai Utcat](../src/folk/soprik_a_papai_utcat.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 14 |
| [Sorry Seems to Be the Hardest Word](../src/rockbook/elton_john/sorry_seems_to_be_the_hardest_word.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Al Coda" at 28, "D.S. al Coda" at 36 |
| [Soul and Inspiration](../src/pop/soul_and_inspiration.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 36, 38; Notice; Index |
| [Souvenir De Paris](../src/openbook/s/souvenir_de_paris.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 6 |
| [Spailpin Fanach](../src/folk/spailpin_fanach.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Spanish Dance](../src/folk/spanish_dance.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Spanish Eyes](../src/openbook/s/spanish_eyes.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Spanish Flea](../src/pop/spanish_flea.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Spanish Harlem](../src/pop/spanish_harlem.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Spanish Lady](../src/folk/spanish_lady.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Sparks Fly](../src/pop/sparks_fly.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 19, 55; Notice; Index; Endings: 44 |
| [Speak No Evil](../src/openbook/s/speak_no_evil.ly.tera) | Initial 328 | M, S, B | Notice |
| [Speak Now](../src/pop/speak_now.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Speak Softly Love (Godfather Love Theme)](../src/openbook/s/speak_softly_love_godfather_love_theme.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Speak To Me Of Love](../src/openbook/s/speak_to_me_of_love.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Speed The Plough](../src/folk/speed_the_plough.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Speedball](../src/openbook/s/speedball.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Speedway](../src/rockbook/morrissey/speedway.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 5, 21, 31 |
| [Spellan The Fiddler](../src/folk/spellan_the_fiddler.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Spicks and Specks](../src/pop/spicks_and_specks.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Spirit Of The Dance](../src/folk/spirit_of_the_dance.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Spirit Of The Living God](../src/gospel/spirit_of_the_living_god.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 16 |
| [Spoil The Dance](../src/folk/spoil_the_dance.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Spooky](../src/rockbook/classics_iv/spooky.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Sporting Molly](../src/folk/sporting_molly.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Sporting Nell](../src/folk/sporting_nell.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Sporting Paddy](../src/folk/sporting_paddy.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [Sprig of Shillelah](../src/folk/sprig_of_shillelah.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 8 |
| [Spring Is Here](../src/openbook/s/spring_is_here.ly.tera) | Initial 328 | M, S, B | Spacing: 33 |
| [Sprokie Vir 'n Stadskind](../src/folk/sprokie_vir_n_stadskind.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Squire of Bensham](../src/folk/squire_of_bensham.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Squire Woods Lamentation On Refusal Of His Halfpence](../src/folk/squire_woods_lamentation_on_refusal_of_his_halfpence.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [St Hugh's Jig](../src/folk/st_hughs_jig.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [St James Infirmary Blues](../src/openbook/s/st_james_infirmary_blues.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [St. Kilda Wedding](../src/folk/st_kilda_wedding.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [St. Lawrence Jig](../src/folk/st_lawrence_jig.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [St. Louis Blues](../src/openbook/s/st_louis_blues.ly.tera) | Initial 328 | M, S, B | Spacing: 52, 53, 56, 57 |
| [St. Patrick's An Dro](../src/folk/st_patricks_an_dro.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 6 |
| [Staines Morris](../src/folk/staines_morris.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 5, forward repeat assumed at 7 |
| [Stairway To The Stars](../src/openbook/s/stairway_to_the_stars.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 8, 16, 20, 24 |
| [Stand By Me](../src/pop/stand_by_me.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 48 |
| [Stand By Your Man](../src/country/stand_by_your_man.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Standing On The Corner](../src/openbook/s/standing_on_the_corner.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 20, "Fine" at 30; Endings: forward repeat assumed at 1, backward repeat assumed at 18 |
| [Star Spangled Banner](../src/openbook/s/star_spangled_banner.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Star Trek: The Next Generation Theme](../src/pop/star_trek_the_next_generation_theme.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 5, coda at 8, "D.S. al Coda -- play repeat" at 30, coda at 31 |
| [Star Wars](../src/pop/star_wars.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Endings: 9 |
| [Stardreams](../src/openbook/s/stardreams.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Starry Nights of Shetland](../src/folk/starry_nights_of_shetland.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Stars Are The Windows Of Heaven](../src/openbook/s/stars_are_the_windows_of_heaven.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 63 |
| [Stars Fell On Alabama](../src/openbook/s/stars_fell_on_alabama.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 8, 9, 32 |
| [Start A Revival](../src/gospel/start_a_revival.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Starting With You](../src/openbook/s/starting_with_you.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 3 |
| [Staten Island](../src/folk/staten_island.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Statia Donnelly](../src/folk/statia_donnelly.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Stay](../src/pop/stay.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Stay With Me](../src/openbook/s/stay_with_me.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Stayin' Alive](../src/pop/stayin_alive.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 19 |
| [Steam](../src/rockbook/peter_gabriel/steam.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Steam-boat Hornpipe](../src/folk/steam_boat_hornpipe.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Steamboat Quickstep](../src/folk/steamboat_quickstep.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Steamroller Blues](../src/rockbook/james_taylor/steamroller_blues.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Steh Ich In Finstrer Mitternacht](../src/folk/steh_ich_in_finstrer_mitternacht.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Step Into The Water](../src/gospel/step_into_the_water.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Steppin' Out With My Baby](../src/openbook/s/steppin_out_with_my_baby.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Stepping Stone](../src/folk/stepping_stone.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Sticks](../src/openbook/s/sticks.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Still Got The Blues](../src/rockbook/gary_moore/still_got_the_blues.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 58; Notice; Index |
| [Still, Still, Still](../src/christmas/still_still_still.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Stirling Castle](../src/folk/stirling_castle.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Stool of Repentance](../src/folk/stool_of_repentance.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 10 |
| [Stop And Stare](../src/pop/stop_and_stare.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 21, 35, 57 |
| [Stormy](../src/rockbook/classics_iv/stormy.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Storrers](../src/folk/storrers.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Storytelling](../src/rockbook/belle_and_sebastian/storytelling.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: segno at 25, "To Coda" at 32, "D.S." at 60, coda at 61 |
| [Straight, No Chaser](../src/openbook/s/straight_no_chaser.ly.tera) | Initial 328 | M, S, B | Notice |
| [Straighten Up And Fly Right](../src/openbook/s/straighten_up_and_fly_right.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Strange Journey](../src/folk/strange_journey.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Strange Meadowlark](../src/openbook/s/strange_meadowlark.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Strange Meeting](../src/openbook/s/strange_meeting.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Strange Music (from Song Of Norway)](../src/openbook/s/strange_music_from_song_of_norway.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 21 |
| [Stranger In Paradise](../src/openbook/s/stranger_in_paradise.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Stranger On The Shore](../src/openbook/s/stranger_on_the_shore.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 4, 6, 8, 16, 20, 28, 36, 37; Notice; Page; Ties: 7 |
| [Strasbourg / St. Denis](../src/openbook/s/strasbourg_st_denis.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Streets of Laredo](../src/folk/streets_of_laredo.ly.tera) | Initial 328 | M, S, B | - |
| [Streets Of London](../src/folk/streets_of_london.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Strode Rode](../src/openbook/s/strode_rode.ly.tera) | Initial 328 | M, S, B | Notice |
| [Strollin'](../src/openbook/s/strollin.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 1, to coda at 30, D.S. at 33, coda at 34 |
| [Strop The Razor](../src/folk/strop_the_razor.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 9, forward repeat assumed at 17; No chords |
| [Stumbling](../src/openbook/s/stumbling.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Stumpie](../src/folk/stumpie.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Stupid Cupid](../src/pop/stupid_cupid.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Subway Harry](../src/openbook/s/subway_harry.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 14 |
| [Such A Little Thing Makes Such A Big Difference](../src/rockbook/morrissey/such_a_little_thing_makes_such_a_big_difference.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 34, 61, 64 |
| [Suddenly It's Spring](../src/openbook/s/suddenly_its_spring.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Suddenly There's A Valley](../src/pop/suddenly_theres_a_valley.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Suedehead](../src/rockbook/morrissey/suedehead.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 9, 10, 13, 16, 19, 51, 52 |
| [Sugar Blues](../src/openbook/s/sugar_blues.ly.tera) | Initial 328 | M, S, B | - |
| [Sugar Bush](../src/folk/sugar_bush.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Sugar Moon](../src/country/sugar_moon.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Sugartime](../src/pop/sugartime.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Suicide is Painless](../src/openbook/s/suicide_is_painless.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Sukiyaki](../src/pop/sukiyaki.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Endings: 19 |
| [Sultans of Swing](../src/rockbook/mark_knopfler/sultans_of_swing.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 35; Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Sultry Serenade](../src/openbook/s/sultry_serenade.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Summer Holiday](../src/pop/summer_holiday.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 30; Notice; Index |
| [Summer Nights](../src/pop/summer_nights.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 18; Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Summer Of '69](../src/rockbook/bryan_adams/summer_of_69.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 11, "To Coda" at 31, "D.S. al Coda" at 53, coda at 54 |
| [Summer Of Love](../src/rockbook/b52s/summer_of_love.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 10, 21, 33, 38, 39, 40, 58 |
| [Summer Paradise](../src/pop/summer_paradise.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Summer Romance](../src/pop/summer_romance.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Summer Set](../src/openbook/s/summer_set.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 20, 46, 58, 62, 64, 89; Notice; Index |
| [Summer song](../src/openbook/s/summer_song.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8; Notice; Index |
| [Summer Wind](../src/openbook/s/summer_wind.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 31, 47; Notice; Page |
| [Summertime Blues](../src/rockbook/eddie_cochran/summertime_blues.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: repeat end assumed at 37 |
| [Sunday](../src/openbook/s/sunday.ly.tera) | Initial 328 | M, S, B | - |
| [Sunday in New York](../src/openbook/s/sunday_in_new_york.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 24; Notice; Page |
| [Sunday Mornin' Comin' Down](../src/country/sunday_mornin_comin_down.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "D.S." at 38; Endings: malformed repeat/ending markup flattened; No chords |
| [Sunday, Monday or Always](../src/openbook/s/sunday_monday_or_always.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Sundown](../src/rockbook/gordon_lightfoot/sundown.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: backward repeat assumed at 31 |
| [Sunny](../src/openbook/s/sunny.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 8; Notice; Page |
| [Sunny Afternoon](../src/rockbook/kinks/sunny_afternoon.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Sunrise, Sunset](../src/openbook/s/sunrise_sunset.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Sunshine Lollipops And Rainbows](../src/pop/sunshine_lollipops_and_rainbows.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 6, "D.C. al Coda" at 28, coda at 29 |
| [Sunshine on My Shoulders](../src/country/sunshine_on_my_shoulders.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Sunshower](../src/openbook/s/sunshower.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Suo Gan](../src/folk/suo_gan.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Super Duper Love](../src/pop/super_duper_love.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 29, 31, 32; Notice; Index; Route: "Fine" at 21, "D.C. al Fine" at 38 |
| [Super Trouper](../src/pop/super_trouper.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: segno at 32, "D.S." at 58 |
| [Supercalifragilisticexpialidocious](../src/openbook/s/supercalifragilisticexpialidocious.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Superman (It's Not Easy)](../src/rockbook/five_for_fighting/superman_its_not_easy.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Superstar](../src/pop/superstar.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 17, to coda at 23, segno at 35, D.S. at 35, coda at 36 |
| [Sure As You're Born](../src/openbook/s/sure_as_youre_born.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 5, 9, 11, 13, 15, 17, 19, 23, 24, 26, 28, 29, 39, 41; Notice; Index; Endings: empty final ending after 16 |
| [Surf's Up](../src/rockbook/beach_boys/surfs_up.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 17, 54, 55, 56 |
| [Surfer Girl](../src/rockbook/beach_boys/surfer_girl.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 3, 5; Notice; Index |
| [Surrender](../src/rockbook/elvis_presley/surrender.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Susie Darlin'](../src/pop/susie_darlin.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Suspicion](../src/rockbook/elvis_presley/suspicion.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 78; Notice; Page |
| [Suspicious Minds](../src/rockbook/elvis_presley/suspicious_minds.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 11; Notice; Index |
| [Suzy Snowflake](../src/christmas/suzy_snowflake.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Swanee](../src/openbook/s/swanee.ly.tera) | Initial 328 | M, S, B | - |
| [Sway](../src/openbook/s/sway.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Swedish Masquerade](../src/folk/swedish_masquerade.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Sweeney's](../src/folk/sweeneys.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Sweeney's Dream](../src/folk/sweeneys_dream.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Sweet Adeline](../src/openbook/s/sweet_adeline.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Sweet Beulah Land](../src/gospel/sweet_beulah_land.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 12, 44, 52, 76 |
| [Sweet Biddy Of Ballyvourney](../src/folk/sweet_biddy_of_ballyvourney.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Sweet Caroline](../src/pop/sweet_caroline.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "To Coda" at 32, "D.S. al Coda" at 42, coda at 43; Endings: forward repeat assumed at 2, empty final ending after 10 |
| [Sweet Dreams (Are Made Of This)](../src/rockbook/eurythmics/sweet_dreams_are_made_of_this.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: "D.C." at 36; Endings: forward repeat assumed at 1 |
| [Sweet Ellen](../src/folk/sweet_ellen.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Sweet Georgia Bright](../src/openbook/s/sweet_georgia_bright.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "D.C. al Coda" at 14, "Repeat head in/out After solos, D.C. al coda" at 18, coda at 19 |
| [Sweet Gingerbread Man](../src/openbook/s/sweet_gingerbread_man.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 20, "D.C. al Fine, no repeat" at 30; Ties: 14 |
| [Sweet Goodbyes](../src/pop/sweet_goodbyes.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Sweet Home Alabama](../src/rockbook/lynyrd_skynyrd/sweet_home_alabama.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 9; Notice; Page; Route: segno at 27, "D.S." at 42 |
| [Sweet Hour Of Prayer](../src/gospel/sweet_hour_of_prayer.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Sweet Lorraine](../src/openbook/s/sweet_lorraine.ly.tera) | Initial 328 | M, S, B | - |
| [Sweet Mama](../src/openbook/s/sweet_mama.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Sweet Nothin's](../src/pop/sweet_nothins.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Sweet Rosie O'Grady](../src/openbook/s/sweet_rosie_ogrady.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 40 |
| [Sweet Violets](../src/country/sweet_violets.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: 45 |
| [Sweetheart Of All My Dreams](../src/openbook/s/sweetheart_of_all_my_dreams.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Sweethearts In The Spring](../src/folk/sweethearts_in_the_spring.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Sweets of May](../src/folk/sweets_of_may.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Swimming In The Gutter](../src/folk/swimming_in_the_gutter.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Swine Jig](../src/folk/swine_jig.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Swing 39](../src/openbook/s/swing_39.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Swing Low Sweet Chariot](../src/gospel/swing_low_sweet_chariot.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Swingin' Down The Lane](../src/openbook/s/swingin_down_the_lane.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 24; Notice; Index; Endings: 32 |
| [Swingin' On Nothin'](../src/openbook/s/swingin_on_nothin.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 3, 4, 5, 6, 17, 18, 19, 20, 21, 22, 23, 24; Notice; Index; Endings: forward repeat assumed at 1 |
| [Swinging On A Star](../src/openbook/s/swinging_on_a_star.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 9, 19, 27, 29, 30, 32; Notice; Page |
| [Sympathy](../src/openbook/s/sympathy.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 39 |
| [Symphony](../src/openbook/s/symphony.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 7 |
| [Syncope](../src/openbook/s/syncope.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Szant A Babam, Csireg-Csorog](../src/folk/szant_a_babam_csireg_csorog.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "Fine" at 5, "D.C. al Fine" at 10 |
| [Szekely Himnusz](../src/folk/szekely_himnusz.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Szent, Szent A Neve](../src/gospel/szent_szent_a_neve.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 6, 14, 22; Route: "Fine" at 7, "D.C. al Fine" at 24 |
| [Szent, Szent, Szent Az Isten](../src/gospel/szent_szent_szent_az_isten.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Szentlélek](../src/gospel/szentlelek.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Szomoru vasarnap (Gloomy Sunday)](../src/openbook/s/szomoru_vasarnap_gloomy_sunday.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Szájbergyerek](../src/pop/szajbergyerek.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Szállj, Dalom](../src/gospel/szallj_dalom.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Szálljatok Le](../src/folk/szalljatok_le.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Száz Forintnak Ötven A Fele](../src/folk/szaz_forintnak_otven_a_fele.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Százados úr, sejehaj](../src/folk/szazados_ur_sejehaj.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 3, "Fine" at 3, "D.C. al Fine" at 6; Endings: forward repeat assumed at 1 |
| [Szél Viszi Messze](../src/folk/szel_viszi_messze.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 8, "D.C. al Fine" at 24 |
| [Szép Asszonynak Kurizálok](../src/folk/szep_asszonynak_kurizalok.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Szép Szivárvány](../src/folk/szep_szivarvany.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 2 |
| [Szózat](../src/folk/szozat.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Szőr A Szitába](../src/folk/szor_a_szitaba.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 6, "D.C. al Fine" at 20 |
| [Sárgul Már A Kukoricaszár](../src/folk/sargul_mar_a_kukoricaszar.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8; Endings: forward repeat assumed at 1 |
| [Sí Bheag Sí Mhór](../src/folk/si_bheag_si_mhor.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Taboo](../src/openbook/t/taboo.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Tage Wie Diese](../src/rockbook/die_toten_hosen/tage_wie_diese.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Take A Letter, Miss Jones](../src/country/take_a_letter_miss_jones.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Take Good Care Of My Baby](../src/pop/take_good_care_of_my_baby.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Take Love Easy](../src/openbook/t/take_love_easy.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 4, 12, 28; Notice; Index |
| [Take Me Home, Country Roads](../src/country/take_me_home_country_roads.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 32, coda at 52 |
| [Take Me In Your Arms](../src/openbook/t/take_me_in_your_arms.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Take Me Out to the Ball Game](../src/openbook/t/take_me_out_to_the_ball_game.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 31, forward repeat assumed at 1 |
| [Take Me With U](../src/pop/take_me_with_u.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Take My Breath Away](../src/pop/take_my_breath_away.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: segno at 6, "To Coda" at 23, "D.S. al Coda" at 51, "Coda" at 52 |
| [Take On Me](../src/pop/take_on_me.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Take These Chains](../src/country/take_these_chains.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 32 |
| [Takes Two To Tango](../src/openbook/t/takes_two_to_tango.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Route: segno at 2, "Fine" at 9, "repeat 4 times, thenD.S. al fine" at 17 |
| [Takin' Care Of Business](../src/rockbook/bachman_turner_overdrive/takin_care_of_business.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Taking A Chance On Love](../src/openbook/t/taking_a_chance_on_love.ly.tera) | Initial 328 | M, S, B | Spacing: 8 |
| [Tales From The Vienna Woods](../src/openbook/t/tales_from_the_vienna_woods.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Tam's Hunting Horn](../src/folk/tams_hunting_horn.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Tame Her When Da Snaw Comes](../src/folk/tame_her_when_da_snaw_comes.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 5, forward repeat assumed at 13; No chords |
| [Tammy](../src/openbook/t/tammy.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Tangerine](../src/openbook/t/tangerine.ly.tera) | Initial 328 | M, S, B | Notice |
| [Tania](../src/pop/tania.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Tansey's Fancy](../src/folk/tanseys_fancy.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Taps](../src/folk/taps.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Tarantella](../src/openbook/t/tarantella.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Tarbolton Reel](../src/folk/tarbolton_reel.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 2 |
| [Tatter Jack Walsh](../src/folk/tatter_jack_walsh.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Tavaszi Szel Vizet Araszt](../src/folk/tavaszi_szel_vizet_araszt.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Taxi Chase Theme](../src/pop/taxi_chase_theme.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Te Harinui](../src/christmas/te_harinui.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Te Vagy Az Út, Az Igazság](../src/gospel/te_vagy_az_ut_az_igazsag.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Te álomszuszék ébredj](../src/folk/te_alomszuszek_ebredj.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Tea for Two](../src/openbook/t/tea_for_two.ly.tera) | Initial 328 | M, S, B | - |
| [Teach Me Tonight](../src/openbook/t/teach_me_tonight.ly.tera) | Initial 328 | M, S, B | Spacing: 16, 32, 34 |
| [Teacher's Pet](../src/pop/teachers_pet.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: 35 |
| [Teampall An Ghleanntáin](../src/folk/teampall_an_ghleanntain.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Teardrops](../src/pop/teardrops.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Tears (For Souvenirs)](../src/openbook/t/tears_for_souvenirs.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Tears in Heaven](../src/rockbook/eric_clapton/tears_in_heaven.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Tears on My Pillow](../src/pop/tears_on_my_pillow.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 7, 8, 10; Notice; Page |
| [Tears Will Never Stain The Streets Of That City](../src/gospel/tears_will_never_stain_the_streets_of_that_city.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Teddy Bear](../src/rockbook/elvis_presley/teddy_bear.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 34, 35; Notice; Page |
| [Teen Angel](../src/pop/teen_angel.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Teetotaller's Reel](../src/folk/teetotallers_reel.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 15, 16, 17; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Tell Her I Am](../src/folk/tell_her_i_am.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Tell It On The Mountain](../src/gospel/tell_it_on_the_mountain.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "D.C.al.coda" at 25, "Coda" at 29; Endings: forward repeat assumed at 1 |
| [Tell Me](../src/pop/tell_me.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 17; Notice; Index |
| [Tell Me a Story](../src/pop/tell_me_a_story.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Tell Me Why](../src/pop/tell_me_why.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Telstar](../src/pop/telstar.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Tema per pianoforte](../src/classical/tema_per_pianoforte.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 7; No chords |
| [Temperley Hornpipe](../src/folk/temperley_hornpipe.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Temple Hill](../src/folk/temple_hill.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Temptation](../src/openbook/t/temptation.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 47 |
| [Ten Cents A Dance](../src/openbook/t/ten_cents_a_dance.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 16, 20; Notice; Page |
| [Ten Guitars](../src/pop/ten_guitars.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Ten Pretty Girls](../src/openbook/t/ten_pretty_girls.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Ten Thousand Angels](../src/gospel/ten_thousand_angels.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Tender Is The Night](../src/openbook/t/tender_is_the_night.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Tending The Steer With A Heavy Heart](../src/folk/tending_the_steer_with_a_heavy_heart.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Tennessee Christmas](../src/christmas/tennessee_christmas.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 25, "To Coda" at 31, "D.S. al Coda" at 36, coda at 37; Endings: forward repeat assumed at 1 |
| [Tennessee Waltz](../src/openbook/t/tennessee_waltz.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 32 |
| [Tenpenny Bit](../src/folk/tenpenny_bit.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 8, 9, 13, 17, 18; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Tequila](../src/rockbook/champs/tequila.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 4, 19, 20, 21, 22, 23; Notice; Index |
| [Teremts Bennem](../src/gospel/teremts_bennem.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 2, 3; Endings: forward repeat assumed at 1 |
| [Terry 'Cuz' Teahan's](../src/folk/terry_cuz_teahans.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Terry Teehan's](../src/folk/terry_teehans.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Teviot Bridge](../src/folk/teviot_bridge.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Thadelo's](../src/folk/thadelos.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Thady Casey's Fancy](../src/folk/thady_caseys_fancy.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Thames Hornpipe](../src/folk/thames_hornpipe.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Thank God I'm A Country Boy](../src/country/thank_god_im_a_country_boy.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Thank God We're Surrounded By Water](../src/folk/thank_god_were_surrounded_by_water.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Thank Heaven For Little Girls](../src/openbook/t/thank_heaven_for_little_girls.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 16, 28; Notice; Page |
| [Thank You For The Music](../src/pop/thank_you_for_the_music.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 4, 5, 6, 9, 17, 22, 25, 26, 27, 30, 32, 34, 35, 37, 44, 48, 49, 50, 52, 53, 54, 57, 59; Notice; Index |
| [Thanks A Million](../src/openbook/t/thanks_a_million.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Thanks For The Memory](../src/openbook/t/thanks_for_the_memory.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 16, 32, 37; Notice; Page |
| [That Certain Feeling](../src/openbook/t/that_certain_feeling.ly.tera) | Initial 328 | M, S, B | - |
| [That Christmas Feeling](../src/christmas/that_christmas_feeling.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 4, 8; Notice; Index; Endings: 31; Ties: 7 |
| [That Day](../src/pop/that_day.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [That Joke Isn't Funny Anymore](../src/rockbook/smiths/that_joke_isnt_funny_anymore.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 6, 7, 17, 42, 45, 99, 100 |
| [That Lucky Old Sun](../src/openbook/t/that_lucky_old_sun.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [That Old Black Magic](../src/openbook/t/that_old_black_magic.ly.tera) | Initial 328 | M, S, B | Notice |
| [That Old Feeling](../src/openbook/t/that_old_feeling.ly.tera) | Initial 328 | M, S, B | Spacing: 16, 28, 32 |
| [That Old Gang Of Mine](../src/openbook/t/that_old_gang_of_mine.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [That Ole Devil Called Love](../src/openbook/t/that_ole_devil_called_love.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 16, 24, 40, 41; Notice; Page |
| [That Silver Haired Daddy Of Mine](../src/country/that_silver_haired_daddy_of_mine.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 8, 39; Notice; Index |
| [That Sunday (That Summer)](../src/openbook/t/that_sunday_that_summer.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 9; Notice; Page |
| [That'll Be The Day](../src/rockbook/buddy_holly/thatll_be_the_day.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [That's a Plenty](../src/openbook/t/thats_a_plenty.ly.tera) | Initial 328 | M, S, B | Route: Fine at 10, D.C. at 26 |
| [That's All I Want From You](../src/openbook/t/thats_all_i_want_from_you.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 1, 2, 3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 18; Notice; Index |
| [That's All Right](../src/rockbook/elvis_presley/thats_all_right.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 21; Notice; Index; Ties: 20 |
| [That's Amore](../src/openbook/t/thats_amore.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [That's My Desire](../src/openbook/t/thats_my_desire.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 32; Notice; Index; Endings: 32 |
| [That's My Weakness Now](../src/openbook/t/thats_my_weakness_now.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [That's The Way Boys Are](../src/pop/thats_the_way_boys_are.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 22 |
| [That's the Way I've Always Heard It Should Be](../src/rockbook/carly_simon/thats_the_way_ive_always_heard_it_should_be.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [That's The Way Of The World](../src/pop/thats_the_way_of_the_world.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 26; Notice; Index |
| [That's What Friends Are For](../src/openbook/t/thats_what_friends_are_for.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [That's When Your Heartaches Begin](../src/openbook/t/thats_when_your_heartaches_begin.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [The 29th of May](../src/folk/the_29th_of_may.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [The 72nd Highlanders' Farewell To Aberdeen](../src/folk/the_72nd_highlanders_farewell_to_aberdeen.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Abbey](../src/folk/the_abbey.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Absent-minded Woman](../src/folk/the_absent_minded_woman.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Ace And Deuce Of Pipering](../src/folk/the_ace_and_deuce_of_pipering.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Achonry Lasses](../src/folk/the_achonry_lasses.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Acrobat](../src/folk/the_acrobat.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Addams Family Theme](../src/pop/the_addams_family_theme.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [The Air That I Breathe](../src/pop/the_air_that_i_breathe.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; Ties: 20 |
| [The Alderman's Hat](../src/folk/the_aldermans_hat.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [The Ale Is Dear](../src/folk/the_ale_is_dear.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Altar](../src/gospel/the_altar.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 1, 3, 4, 6, 9, 11, 15, 20, 27, 29, 31, 32, 34, 36, 38, 39, 43, 49, 56, 58, 60, 61, 63, 65, 67, 68, 72, 77, 79, 80, 84 |
| [The American Dwarf](../src/folk/the_american_dwarf.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [The Anchor Holds](../src/gospel/the_anchor_holds.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 9, 13, 17, 24, 27, 34, 41, 45, 58, 65, 72, 74 |
| [The Angels Started Singing](../src/pop/the_angels_started_singing.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [The Angry Peeler](../src/folk/the_angry_peeler.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Anniversary Song](../src/openbook/t/the_anniversary_song.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 48; Notice; Page; Route: Fine at 33, D.C. at 50 |
| [The Anniversary Waltz](../src/openbook/t/the_anniversary_waltz.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Army, The Navy And The Air Force](../src/openbook/t/the_army_the_navy_and_the_air_force.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [The Arran Boat Song](../src/folk/the_arran_boat_song.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Ash Grove](../src/folk/the_ash_grove.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Ashplant](../src/folk/the_ashplant.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Ass In The Graveyard](../src/folk/the_ass_in_the_graveyard.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [The Atlantic Wave](../src/folk/the_atlantic_wave.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Auld Pipe](../src/folk/the_auld_pipe.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Auld Wheel](../src/folk/the_auld_wheel.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Bag Of Potatoes](../src/folk/the_bag_of_potatoes.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Bag Of Spuds](../src/folk/the_bag_of_spuds.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Baker](../src/folk/the_baker.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Balkan Hills](../src/folk/the_balkan_hills.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Ballad Of The Cross](../src/gospel/the_ballad_of_the_cross.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [The Ballad Of The Green Berets](../src/pop/the_ballad_of_the_green_berets.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [The Ballinamore](../src/folk/the_ballinamore.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Ballintore Fancy](../src/folk/the_ballintore_fancy.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Ballroom Favourite](../src/folk/the_ballroom_favourite.ly.tera) | Batch 26 (400) | M, S, B, E | Ties: 18; No chords |
| [The Ballydesmond](../src/folk/the_ballydesmond.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Ballydesmond Polkas No 1](../src/folk/the_ballydesmond_polkas_no_1.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [The Ballydesmond Polkas No 2](../src/folk/the_ballydesmond_polkas_no_2.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [The Ballyfin](../src/folk/the_ballyfin.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Ballygow](../src/folk/the_ballygow.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Ballyvourney](../src/folk/the_ballyvourney.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Balquhidder Lasses](../src/folk/the_balquhidder_lasses.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [The Band Played On](../src/openbook/t/the_band_played_on.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 31 |
| [The Bank Of Ireland](../src/folk/the_bank_of_ireland.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [The Bank Of Turf](../src/folk/the_bank_of_turf.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Banks](../src/folk/the_banks.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Banks Of Allan](../src/folk/the_banks_of_allan.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Banks Of Lough Gowna](../src/folk/the_banks_of_lough_gowna.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Banks Of Newfoundland](../src/folk/the_banks_of_newfoundland.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Banks Of Spey](../src/folk/the_banks_of_spey.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [The Banks Of The Ilen](../src/folk/the_banks_of_the_ilen.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Banks Of The Quay](../src/folk/the_banks_of_the_quay.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Banks Of The Suir](../src/folk/the_banks_of_the_suir.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [The Bantry Lasses](../src/folk/the_bantry_lasses.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Bare Necessities](../src/openbook/t/the_bare_necessities.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [The Barley Mow](../src/folk/the_barley_mow.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [The Barnacle](../src/folk/the_barnacle.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [The Barony](../src/folk/the_barony.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Barrow Boy Song](../src/openbook/t/the_barrow_boy_song.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [The Battering Ram](../src/folk/the_battering_ram.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Battle Of Killiecrankie](../src/folk/the_battle_of_killiecrankie.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Battle Of New Orleans](../src/country/the_battle_of_new_orleans.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [The Battle Of The Braes](../src/folk/the_battle_of_the_braes.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [The Battle Of Yellow Ford](../src/folk/the_battle_of_yellow_ford.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [The Bay Of Biscay](../src/folk/the_bay_of_biscay.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [The Bear Dance](../src/folk/the_bear_dance.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Beauty Spot](../src/folk/the_beauty_spot.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Beehive](../src/folk/the_beehive.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Belfast](../src/folk/the_belfast.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9 |
| [The Belharbour](../src/folk/the_belharbour.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Belles Of Liscarroll](../src/folk/the_belles_of_liscarroll.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 19; No chords |
| [The Belles Of Tipperary](../src/folk/the_belles_of_tipperary.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Bells Of St. Mary's](../src/openbook/t/the_bells_of_st_marys.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [The Bent Pin](../src/folk/the_bent_pin.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Besom In Bloom](../src/folk/the_besom_in_bloom.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Best Of Times](../src/openbook/t/the_best_of_times.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The Best Thing For You](../src/openbook/t/the_best_thing_for_you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 7, 35; Notice; Page |
| [The Best Things Happen While You're Dancing](../src/openbook/t/the_best_things_happen_while_youre_dancing.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The Big Hurt](../src/pop/the_big_hurt.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 20; Notice; Index |
| [The Big Reel Of Ballynacally](../src/folk/the_big_reel_of_ballynacally.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Big Ship](../src/folk/the_big_ship.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [The Bird In The Bush](../src/folk/the_bird_in_the_bush.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Bird's](../src/folk/the_birds.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Bird's Nest](../src/folk/the_birds_nest.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Birds And The Bees](../src/pop/the_birds_and_the_bees.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Birth of the Blues](../src/openbook/t/the_birth_of_the_blues.ly.tera) | Initial 328 | M, S, B | Spacing: 20, 34 |
| [The Birthday of a King](../src/christmas/the_birthday_of_a_king.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Black Nag](../src/folk/the_black_nag.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Black Rogue](../src/folk/the_black_rogue.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Black Velvet Band](../src/folk/the_black_velvet_band.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Blackberry Blossom](../src/folk/the_blackberry_blossom.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Blackbird](../src/folk/the_blackbird.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [The Blackboard Of My Heart](../src/country/the_blackboard_of_my_heart.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [The Blackest Crow](../src/folk/the_blackest_crow.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [The Blackhaired Lass](../src/folk/the_blackhaired_lass.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Blacksmith](../src/folk/the_blacksmith.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Blacksmith's Daughter](../src/folk/the_blacksmiths_daughter.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Blackwater](../src/folk/the_blackwater.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Blarney Pilgrim](../src/folk/the_blarney_pilgrim.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 9, forward repeat assumed at 17; No chords |
| [The Blood That Stained The Old Rugged Cross](../src/gospel/the_blood_that_stained_the_old_rugged_cross.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [The Blood Will Never Lose Its Power](../src/gospel/the_blood_will_never_lose_its_power.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [The Bloom Of Youth](../src/folk/the_bloom_of_youth.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Blooming Heather](../src/folk/the_blooming_heather.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Blooming Meadows](../src/folk/the_blooming_meadows.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 9, forward repeat assumed at 18; No chords |
| [The Blue Canadian Rockies](../src/country/the_blue_canadian_rockies.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: 33 |
| [The Blue Idol](../src/folk/the_blue_idol.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Blue Ribbon](../src/folk/the_blue_ribbon.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Blue Skirt Waltz](../src/folk/the_blue_skirt_waltz.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [The Blue-Eyed Rascal](../src/folk/the_blue_eyed_rascal.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Bluebell Polka](../src/folk/the_bluebell_polka.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: "D.S. al Fine" at 49 |
| [The Boar's Head Carol](../src/christmas/the_boars_head_carol.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [The Bog Carrot](../src/folk/the_bog_carrot.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Bonnie Isle O' Whalsey](../src/folk/the_bonnie_isle_o_whalsey.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Bonnie Lass O' Fyvie](../src/folk/the_bonnie_lass_o_fyvie.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Bonnie Lass Of Ballochmyle](../src/folk/the_bonnie_lass_of_ballochmyle.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [The Booley House](../src/folk/the_booley_house.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Boston Urban Ceilidh](../src/folk/the_boston_urban_ceilidh.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Bould Thady Quill](../src/folk/the_bould_thady_quill.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Boy In The Boat](../src/folk/the_boy_in_the_boat.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Boy In The Gap](../src/folk/the_boy_in_the_gap.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Boy Next Door](../src/openbook/t/the_boy_next_door.ly.tera) | Initial 328 | M, S, B | Spacing: 32, 33; Notice |
| [The Boy With The Thorn In His Side](../src/rockbook/smiths/the_boy_with_the_thorn_in_his_side.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 32, 61 |
| [The Boyne Hunt](../src/folk/the_boyne_hunt.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Boys From The County Armagh](../src/folk/the_boys_from_the_county_armagh.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [The Boys From Wexford](../src/folk/the_boys_from_wexford.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Boys Of 25](../src/folk/the_boys_of_25.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Boys Of Ballinahinch](../src/folk/the_boys_of_ballinahinch.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Boys Of Ballisodare](../src/folk/the_boys_of_ballisodare.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Boys Of Belfast](../src/folk/the_boys_of_belfast.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Boys Of Bluehill](../src/folk/the_boys_of_bluehill.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Boys Of Coomanore](../src/folk/the_boys_of_coomanore.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Boys Of Malin](../src/folk/the_boys_of_malin.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Boys Of Portaferry](../src/folk/the_boys_of_portaferry.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 11; No chords |
| [The Boys Of The Lough](../src/folk/the_boys_of_the_lough.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [The Boys Of The Town](../src/folk/the_boys_of_the_town.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [The Boys On The Hilltop](../src/folk/the_boys_on_the_hilltop.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Boys' Night Out](../src/openbook/t/the_boys_night_out.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 29 |
| [The Braes Of Busby](../src/folk/the_braes_of_busby.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Braes Of Mellinish](../src/folk/the_braes_of_mellinish.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Braes Of Tulliemet](../src/folk/the_braes_of_tulliemet.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Branle](../src/folk/the_branle.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Breton Wedding](../src/folk/the_breton_wedding.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Bridge Of Bamore](../src/folk/the_bridge_of_bamore.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Bright Hollow Fog](../src/folk/the_bright_hollow_fog.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [The Britches Full Of Stitches](../src/folk/the_britches_full_of_stitches.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Broken Lantern](../src/folk/the_broken_lantern.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Broken Pledge](../src/folk/the_broken_pledge.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Brosna](../src/folk/the_brosna.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Brown-Sailed Boat](../src/folk/the_brown_sailed_boat.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Bruckless Drowning](../src/folk/the_bruckless_drowning.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Bucks Of Oranmore](../src/folk/the_bucks_of_oranmore.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Bunch Of Keys](../src/folk/the_bunch_of_keys.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Bunch Of Roses](../src/folk/the_bunch_of_roses.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Burdett](../src/folk/the_burdett.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Burgundy Street Blues](../src/openbook/b/burgundystreet_blues.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; the imported melody is a different tune, see the Doc part |
| [The Burning Of The Piper's Hut](../src/folk/the_burning_of_the_pipers_hut.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 9, forward repeat assumed at 17, forward repeat assumed at 25; No chords |
| [The Burren](../src/folk/the_burren.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Bush In Bloom](../src/folk/the_bush_in_bloom.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Butcher's Fancy](../src/folk/the_butchers_fancy.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Cabin Hunter](../src/folk/the_cabin_hunter.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Caissons Go Rolling Along](../src/folk/the_caissons_go_rolling_along.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [The Cameron Highlanders](../src/folk/the_cameron_highlanders.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Cameronian](../src/folk/the_cameronian.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Candy Man](../src/pop/the_candy_man.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 12, coda at 25; Endings: forward repeat assumed at 1 |
| [The Canongate Twitch](../src/folk/the_canongate_twitch.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Caribou](../src/folk/the_caribou.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Carnival is Over](../src/pop/the_carnival_is_over.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 24 |
| [The Carraroe](../src/folk/the_carraroe.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [The Cashmere Shawl](../src/folk/the_cashmere_shawl.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Castle](../src/folk/the_castle.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Castle Of Dromore](../src/folk/the_castle_of_dromore.ly.tera) | Batch 25 (400) | M, S, B, E | Ties: 7, 21; No chords |
| [The Castlebar Races](../src/folk/the_castlebar_races.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Cat And The Dog](../src/folk/the_cat_and_the_dog.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 5, forward repeat assumed at 9; No chords |
| [The Cat In The Corner](../src/folk/the_cat_in_the_corner.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Cat In The Hopper](../src/folk/the_cat_in_the_hopper.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Cat Rambles To The Child's Saucepan](../src/folk/the_cat_rambles_to_the_childs_saucepan.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Cat That Ate The Candle](../src/folk/the_cat_that_ate_the_candle.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 10 |
| [The Ceanngulla](../src/folk/the_ceanngulla.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Chaco Waltz](../src/folk/the_chaco_waltz.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [The Chaffpool Post](../src/folk/the_chaffpool_post.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Chattering Magpie](../src/folk/the_chattering_magpie.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Cheating Bastard](../src/folk/the_cheating_bastard.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [The Chicken](../src/openbook/t/the_chicken.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: segno at 5, "Fine" at 16 |
| [The Chicken That Made The Soup](../src/folk/the_chicken_that_made_the_soup.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Chipmunk Song](../src/christmas/the_chipmunk_song.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 16; Notice; Index; Endings: 31 |
| [The Christmas Waltz](../src/openbook/t/the_christmas_waltz.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 40; Notice; Page |
| [The Circle Game](../src/rockbook/joni_mitchell/the_circle_game.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened; No chords |
| [The Clare](../src/folk/the_clare.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Clergy's Lamentation](../src/folk/the_clergys_lamentation.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [The Cliffs Of Dooneen](../src/folk/the_cliffs_of_dooneen.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Cliffs Of Moher](../src/folk/the_cliffs_of_moher.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Climb](../src/pop/the_climb.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [The Clog](../src/folk/the_clog.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Cloonagroe](../src/folk/the_cloonagroe.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Cloone](../src/folk/the_cloone.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Clumsy Lover](../src/folk/the_clumsy_lover.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Coalminer's](../src/folk/the_coalminers.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Cobbler](../src/folk/the_cobbler.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Cobbler's Hornpipe](../src/folk/the_cobblers_hornpipe.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [The Cock And The Hen](../src/folk/the_cock_and_the_hen.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Cocktail](../src/folk/the_cocktail.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Coffee Song](../src/openbook/t/the_coffee_song.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The College Groves](../src/folk/the_college_groves.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Concertina](../src/folk/the_concertina.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Connaught Heifers](../src/folk/the_connaught_heifers.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Connaught Man's Rambles](../src/folk/the_connaught_mans_rambles.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Connemara Stockings](../src/folk/the_connemara_stockings.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Continental](../src/openbook/t/the_continental.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Cook In The Kitchen](../src/folk/the_cook_in_the_kitchen.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Corner Grocery Store](../src/pop/the_corner_grocery_store.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 12, 14, 16, 17; Endings: malformed repeat/ending markup flattened |
| [The Cotillion](../src/folk/the_cotillion.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 1, forward repeat assumed at 21 |
| [The Coventry Carol](../src/christmas/the_coventry_carol.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Cow That Ate The Blanket](../src/folk/the_cow_that_ate_the_blanket.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Cowboy](../src/folk/the_cowboy.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Creel Of Turf](../src/folk/the_creel_of_turf.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Crib Of Perches](../src/folk/the_crib_of_perches.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Cricket's March Over The Salt Box](../src/folk/the_crickets_march_over_the_salt_box.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Crosses Of Annagh](../src/folk/the_crosses_of_annagh.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Crucaharan Cross](../src/folk/the_crucaharan_cross.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Cruel War](../src/folk/the_cruel_war.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Cry of the Wild Goose](../src/pop/the_cry_of_the_wild_goose.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [The Cuckold Comes Out Of The Amery](../src/folk/the_cuckold_comes_out_of_the_amery.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Cuil Aodha](../src/folk/the_cuil_aodha.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Cup Of Tea](../src/folk/the_cup_of_tea.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Curlew Hills](../src/folk/the_curlew_hills.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Curragh Races](../src/folk/the_curragh_races.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Dairy Maid](../src/folk/the_dairy_maid.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Daisy Field](../src/folk/the_daisy_field.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Dance of the Polygon](../src/folk/the_dance_of_the_polygon.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [The Dark Island](../src/folk/the_dark_island.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [The Dawn](../src/folk/the_dawn.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Day Before Christmas](../src/folk/the_day_before_christmas.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Day Brings](../src/rockbook/brad/the_day_brings.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 10 |
| [The Dear Irish Boy](../src/folk/the_dear_irish_boy.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Derry](../src/folk/the_derry.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Devil Among the Taylors](../src/folk/the_devil_among_the_taylors.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Devil And The Dirk](../src/folk/the_devil_and_the_dirk.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Devil In The Kitchen](../src/folk/the_devil_in_the_kitchen.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Devil In The Strawstack](../src/folk/the_devil_in_the_strawstack.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9 |
| [The Devil Is Dead](../src/folk/the_devil_is_dead.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Devil's Dream](../src/folk/the_devils_dream.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 6; No chords |
| [The Dickey-Bird Song](../src/openbook/t/the_dickey_bird_song.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 7 |
| [The Dimmers](../src/folk/the_dimmers.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Dingle Regatta](../src/folk/the_dingle_regatta.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Dipsy Doodle](../src/openbook/t/the_dipsy_doodle.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The Dogs Among The Bushes](../src/folk/the_dogs_among_the_bushes.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Donegal Tinker](../src/folk/the_donegal_tinker.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Donegal Traveller](../src/folk/the_donegal_traveller.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Donegall](../src/folk/the_donegall.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Donkey Serenade](../src/openbook/t/the_donkey_serenade.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [The Doon](../src/folk/the_doon.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Doonagore](../src/folk/the_doonagore.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Doughnut Song](../src/pop/the_doughnut_song.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [The Dream Of Olwen](../src/classical/the_dream_of_olwen.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [The Dregs Of Birch](../src/folk/the_dregs_of_birch.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Dreidel Song](../src/folk/the_dreidel_song.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 6, 11, 15; Notice; Index |
| [The Drummer](../src/folk/the_drummer.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 6 |
| [The Drummond Lasses](../src/folk/the_drummond_lasses.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Drunken Gauger](../src/folk/the_drunken_gauger.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Drunken Landlady](../src/folk/the_drunken_landlady.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Drunken Tinker](../src/folk/the_drunken_tinker.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Dublin](../src/folk/the_dublin.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Dublin Lads](../src/folk/the_dublin_lads.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Dublin Porter](../src/folk/the_dublin_porter.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Duke Of Fife's Welcome To Deeside](../src/folk/the_duke_of_fifes_welcome_to_deeside.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Duke Of Leinster](../src/folk/the_duke_of_leinster.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Dunmore Lasses](../src/folk/the_dunmore_lasses.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Dusty Miller](../src/folk/the_dusty_miller.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The E Flat](../src/folk/the_e_flat.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Eagle's Whistle](../src/folk/the_eagles_whistle.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Earl's Chair](../src/folk/the_earls_chair.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The East Clare](../src/folk/the_east_clare.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Eavesdropper](../src/folk/the_eavesdropper.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Echo](../src/folk/the_echo.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Echo Told Me A Lie](../src/openbook/t/the_echo_told_me_a_lie.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [The Eclipse](../src/folk/the_eclipse.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Edenderry](../src/folk/the_edenderry.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Eel In The Sink](../src/folk/the_eel_in_the_sink.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Emyvale](../src/folk/the_emyvale.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Enchanted Lady](../src/folk/the_enchanted_lady.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The End Of The World](../src/pop/the_end_of_the_world.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Entertainer](../src/openbook/t/the_entertainer.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The Ewe](../src/folk/the_ewe.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [The Ewe Wi' The Crookit Horn](../src/folk/the_ewe_wi_the_crookit_horn.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Exile's Jig](../src/folk/the_exiles_jig.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Face I Love](../src/openbook/t/the_face_i_love.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The Factory Girl](../src/folk/the_factory_girl.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Factory Smoke](../src/folk/the_factory_smoke.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Fair Wind](../src/folk/the_fair_wind.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Fair-haired Lass](../src/folk/the_fair_haired_lass.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Fairhaired Boy](../src/folk/the_fairhaired_boy.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Fairies' Hornpipe](../src/folk/the_fairies_hornpipe.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 2 |
| [The Fairy](../src/folk/the_fairy.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Fairy Jig](../src/folk/the_fairy_jig.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Fairy Queen](../src/folk/the_fairy_queen.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Fairytale Of New York](../src/folk/the_fairytale_of_new_york.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Falls](../src/pop/the_falls.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [The Family's Pride](../src/folk/the_familys_pride.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [The Famous Ballymote](../src/folk/the_famous_ballymote.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Favourite Dram](../src/folk/the_favourite_dram.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Fermanagh](../src/folk/the_fermanagh.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Fermoy Lasses](../src/folk/the_fermoy_lasses.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Few Bob](../src/folk/the_few_bob.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Fields of Athenry](../src/folk/the_fields_of_athenry.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Fife Hunt](../src/folk/the_fife_hunt.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Finnish](../src/folk/the_finnish.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [The First House In Connaught](../src/folk/the_first_house_in_connaught.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The First Month Of Spring](../src/folk/the_first_month_of_spring.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The First Month Of Summer](../src/folk/the_first_month_of_summer.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 21; No chords |
| [The First Noel](../src/christmas/the_first_noel.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The First Of May](../src/folk/the_first_of_may.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The First Slip](../src/folk/the_first_slip.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [The First Time Ever I Saw Your Face](../src/folk/the_first_time_ever_i_saw_your_face.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [The Five Mile Chase](../src/folk/the_five_mile_chase.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Five Wells](../src/folk/the_five_wells.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [The Flags Of Dublin](../src/folk/the_flags_of_dublin.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Flame In The Fiddle](../src/folk/the_flame_in_the_fiddle.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Flanagan Brothers'](../src/folk/the_flanagan_brothers.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Flat Foot Floogie](../src/openbook/t/the_flat_foot_floogie.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Flax In Bloom](../src/folk/the_flax_in_bloom.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Flight](../src/folk/the_flight.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [The Floating Crowbar](../src/folk/the_floating_crowbar.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Flogging](../src/folk/the_flogging.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Flower Of The Flock](../src/folk/the_flower_of_the_flock.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Flowers of Limerick](../src/folk/the_flowers_of_limerick.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Flowers Of Red Hill](../src/folk/the_flowers_of_red_hill.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Flowers Of Spring](../src/folk/the_flowers_of_spring.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Flowers Of The Forest](../src/folk/the_flowers_of_the_forest.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Flowing Bowl](../src/folk/the_flowing_bowl.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Flowing Tide](../src/folk/the_flowing_tide.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Fog In The Bog](../src/folk/the_fog_in_the_bog.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [The Foggy Dew](../src/folk/the_foggy_dew.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Folks Who Live on the Hill](../src/openbook/t/the_folks_who_live_on_the_hill.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 24; Notice; Page |
| [The Fool On The Hill](../src/rockbook/beatles/the_fool_on_the_hill.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 41; Notice; Index; Ties: 37; Route: "To Coda" at 14, "D.C. al Coda" at 32, coda at 33; Endings: forward repeat assumed at 1, forward repeat assumed at 27 |
| [The Forester](../src/folk/the_forester.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Four Courts](../src/folk/the_four_courts.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Four Poster Bed](../src/folk/the_four_poster_bed.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Four Posts Of The Bed](../src/folk/the_four_posts_of_the_bed.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Four Provinces Fling](../src/folk/the_four_provinces_fling.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Foxhunters](../src/folk/the_foxhunters.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Frantocini](../src/folk/the_frantocini.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 1, forward repeat assumed at 9 |
| [The French Song](../src/pop/the_french_song.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 2; Notice; Index |
| [The Friendly Visit](../src/folk/the_friendly_visit.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [The Frieze Breeches](../src/folk/the_frieze_breeches.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Frost Is All Over](../src/folk/the_frost_is_all_over.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Further, The Deeper](../src/folk/the_further_the_deeper.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Gaelic Club](../src/folk/the_gaelic_club.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Gallant Tipperary Boys](../src/folk/the_gallant_tipperary_boys.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Gallowglass](../src/folk/the_gallowglass.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Galtee](../src/folk/the_galtee.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Galtee Hunt](../src/folk/the_galtee_hunt.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Galtee Rangers](../src/folk/the_galtee_rangers.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Galway](../src/folk/the_galway.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Galway Belle](../src/folk/the_galway_belle.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Galway Girl](../src/country/the_galway_girl.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 2; No chords |
| [The Galway Piper](../src/folk/the_galway_piper.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Galway Rambler](../src/folk/the_galway_rambler.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Game Of Love](../src/folk/the_game_of_love.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Gander In The Pratie Hole](../src/folk/the_gander_in_the_pratie_hole.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Garden Of Daisies](../src/folk/the_garden_of_daisies.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 11; No chords |
| [The Gatehouse Maid](../src/folk/the_gatehouse_maid.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Gay Gordons](../src/folk/the_gay_gordons.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 18; Endings: forward repeat assumed at 18 |
| [The Geese In The Bog](../src/folk/the_geese_in_the_bog.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [The General Gathering 1745](../src/folk/the_general_gathering_1745.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [The Gentle Maiden](../src/folk/the_gentle_maiden.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 17; No chords |
| [The Girl I Left Behind Me](../src/folk/the_girl_i_left_behind_me.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Girl Of The House](../src/folk/the_girl_of_the_house.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Girl Who Broke My Heart](../src/folk/the_girl_who_broke_my_heart.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Girl With the Blue Dress on](../src/folk/the_girl_with_the_blue_dress_on.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [The Girls Of Banbridge](../src/folk/the_girls_of_banbridge.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Girls Of Farranfore](../src/folk/the_girls_of_farranfore.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Gladstone](../src/folk/the_gladstone.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Glasgow Highlanders](../src/folk/the_glasgow_highlanders.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [The Glass Of Beer](../src/folk/the_glass_of_beer.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Glen Allen](../src/folk/the_glen_allen.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Glen Cottage](../src/folk/the_glen_cottage.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Glen Road To Carrick](../src/folk/the_glen_road_to_carrick.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Glendoan Fancy](../src/folk/the_glendoan_fancy.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [The Glenside](../src/folk/the_glenside.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Glentaun](../src/folk/the_glentaun.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Gloucester](../src/folk/the_gloucester.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Goat's](../src/folk/the_goats.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Gobby O](../src/folk/the_gobby_o.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 8, 17; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [The Godfather Waltz](../src/pop/the_godfather_waltz.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 24, "D.C. al Fine" at 40 |
| [The Gold Ring](../src/folk/the_gold_ring.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 27, forward repeat assumed at 34, forward repeat assumed at 41, forward repeat assumed at 47; No chords |
| [The Golden Eagle](../src/folk/the_golden_eagle.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Golden Farmer](../src/folk/the_golden_farmer.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Good Ship Kangaroo](../src/folk/the_good_ship_kangaroo.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Good, The Bad And The Ugly](../src/pop/the_good_the_bad_and_the_ugly.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [The Gooseberry Bush](../src/folk/the_gooseberry_bush.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Graf Spee](../src/folk/the_graf_spee.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Grand Spey](../src/folk/the_grand_spey.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Gravel Walks](../src/folk/the_gravel_walks.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Great Pretender](../src/pop/the_great_pretender.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Greatest Gift Of All](../src/gospel/the_greatest_gift_of_all.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 17, 25, 34, 42; Notice; Index |
| [The Greatest Love Of All](../src/openbook/t/the_greatest_love_of_all.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Green Cockade](../src/folk/the_green_cockade.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Green Door](../src/pop/the_green_door.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: "Last time to coda" at 10, coda at 11, "D.S. al Coda" at 25, "D.S. al Coda" at 26, coda at 27, "coda" at 27 |
| [The Green Fields Of America](../src/folk/the_green_fields_of_america.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Green Fields Of Rossbeigh](../src/folk/the_green_fields_of_rossbeigh.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Green Forest](../src/folk/the_green_forest.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Green Gates](../src/folk/the_green_gates.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Green Gowned Lass](../src/folk/the_green_gowned_lass.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Green Groves Of Erin](../src/folk/the_green_groves_of_erin.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Green Hills Of Tyrol](../src/folk/the_green_hills_of_tyrol.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Green Leaves Of Summer](../src/openbook/t/the_green_leaves_of_summer.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The Green Linnet](../src/folk/the_green_linnet.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [The Green Mountain](../src/folk/the_green_mountain.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Greencastle](../src/folk/the_greencastle.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Greenland Man's Tune](../src/folk/the_greenland_mans_tune.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Greenwood Tree](../src/folk/the_greenwood_tree.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Grey Old Lady Of Raasay](../src/folk/the_grey_old_lady_of_raasay.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Groves](../src/folk/the_groves.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 9, forward repeat assumed at 17, forward repeat assumed at 25, forward repeat assumed at 33; No chords |
| [The Grumbling Old Man And Woman](../src/folk/the_grumbling_old_man_and_woman.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Gullane](../src/folk/the_gullane.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Gurteen Cross](../src/folk/the_gurteen_cross.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Gypsy Rover](../src/folk/the_gypsy_rover.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Hag At The Churn](../src/folk/the_hag_at_the_churn.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Hag With The Money](../src/folk/the_hag_with_the_money.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Hag's Purse](../src/folk/the_hags_purse.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Halting](../src/folk/the_halting.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Happiest Girl In The Whole U.S.A.](../src/country/the_happiest_girl_in_the_whole_u_s_a.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 10, 12, 15 |
| [The Happy Days Of Youth](../src/folk/the_happy_days_of_youth.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Happy One Step](../src/folk/the_happy_one_step.ly.tera) | Batch 24 (400) | M, S, B, E | Ties: 17; No chords |
| [The Happy Song](../src/pop/the_happy_song.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [The Happy Wanderer](../src/openbook/t/the_happy_wanderer.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Hard Way](../src/openbook/t/the_hard_way.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 3, 5, 13, 15, 27, 31, 33, 38; Notice; Index |
| [The Hare In The Corn](../src/folk/the_hare_in_the_corn.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Hare's Paw](../src/folk/the_hares_paw.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Harp That Once Through Tara's Halls](../src/folk/the_harp_that_once_through_taras_halls.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Haughs Of Cromdale](../src/folk/the_haughs_of_cromdale.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Hawaiian Love Call](../src/folk/the_hawaiian_love_call.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 32 |
| [The Hawaiian Wedding Song](../src/openbook/t/the_hawaiian_wedding_song.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Hearty Boys Of Ballymote](../src/folk/the_hearty_boys_of_ballymote.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Heather Breeze](../src/folk/the_heather_breeze.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Heather on the Hill](../src/openbook/t/the_heather_on_the_hill.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 2, 4, 10, 12, 24, 26, 28, 32; Notice; Page |
| [The Heathery Cruach](../src/folk/the_heathery_cruach.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Heel And Toe](../src/folk/the_heel_and_toe.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [The Hen's March Through The Midden](../src/folk/the_hens_march_through_the_midden.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Hermit From Killarney](../src/folk/the_hermit_from_killarney.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The High](../src/folk/the_high.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The High And The Mighty](../src/openbook/t/the_high_and_the_mighty.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: 35 |
| [The High Part Of The Road](../src/folk/the_high_part_of_the_road.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The High Road To Galway](../src/folk/the_high_road_to_galway.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The High Road To Linton](../src/folk/the_high_road_to_linton.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [The Highland](../src/folk/the_highland.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [The Highlander's Farewell To Ireland](../src/folk/the_highlanders_farewell_to_ireland.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Highway To Limerick](../src/folk/the_highway_to_limerick.ly.tera) | Batch 12 (300) | M, S, B, E | Index; Endings: forward repeat assumed at 1 |
| [The Hills Of Connemara](../src/folk/the_hills_of_connemara.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Hills Of Glenorchy](../src/folk/the_hills_of_glenorchy.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Hills Of Ireland](../src/folk/the_hills_of_ireland.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Hills Of Tara](../src/folk/the_hills_of_tara.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Hills Of Yesterday](../src/openbook/t/the_hills_of_yesterday.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 32 |
| [The Hole In The Boat](../src/folk/the_hole_in_the_boat.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Hole In The Hedge](../src/folk/the_hole_in_the_hedge.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Holly and The Ivy](../src/christmas/the_holly_and_the_ivy.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Holly Bush](../src/folk/the_holly_bush.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Holm Band Tune](../src/folk/the_holm_band_tune.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Holy City](../src/gospel/the_holy_city.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [The Holy Land](../src/folk/the_holy_land.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Honey Wind Blows](../src/folk/the_honey_wind_blows.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 32 |
| [The Honeymoon](../src/folk/the_honeymoon.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Honeysuckle](../src/folk/the_honeysuckle.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Honeysuckle And The Bee](../src/openbook/t/the_honeysuckle_and_the_bee.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [The Hop Down](../src/folk/the_hop_down.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Hornless Cow](../src/folk/the_hornless_cow.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [The Horse's Leotard](../src/folk/the_horses_leotard.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Hour Of Parting](../src/openbook/t/the_hour_of_parting.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The House I Live In](../src/openbook/t/the_house_i_live_in.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The House In The Hole](../src/folk/the_house_in_the_hole.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The House Of The Rising Sun](../src/folk/the_house_of_the_rising_sun.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The House On The Hill](../src/folk/the_house_on_the_hill.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Hukilau Song](../src/folk/the_hukilau_song.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [The Humours Of Ballingarry](../src/folk/the_humours_of_ballingarry.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Humours Of Ballyconnell](../src/folk/the_humours_of_ballyconnell.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Humours Of Ballydehob](../src/folk/the_humours_of_ballydehob.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Humours Of Ballyloughlin](../src/folk/the_humours_of_ballyloughlin.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Humours Of Ballymanus](../src/folk/the_humours_of_ballymanus.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Humours Of Bandon](../src/folk/the_humours_of_bandon.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Humours Of Carrigaholt](../src/folk/the_humours_of_carrigaholt.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Humours Of Castlecomer](../src/folk/the_humours_of_castlecomer.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Humours Of Castlefin](../src/folk/the_humours_of_castlefin.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Humours Of Derrycrossane](../src/folk/the_humours_of_derrycrossane.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Humours Of Drinagh](../src/folk/the_humours_of_drinagh.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Humours Of Ennistymon](../src/folk/the_humours_of_ennistymon.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Humours Of Glendart](../src/folk/the_humours_of_glendart.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Humours Of Glynn](../src/folk/the_humours_of_glynn.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [The Humours Of Kiltyclogher](../src/folk/the_humours_of_kiltyclogher.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Humours Of Lisheen](../src/folk/the_humours_of_lisheen.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Humours Of Lissadell](../src/folk/the_humours_of_lissadell.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Humours Of Scarriff](../src/folk/the_humours_of_scarriff.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Humours Of Swanlinbar](../src/folk/the_humours_of_swanlinbar.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Humours Of Tuamgraney](../src/folk/the_humours_of_tuamgraney.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Humours Of Tulla](../src/folk/the_humours_of_tulla.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Humours Of Tullycrine](../src/folk/the_humours_of_tullycrine.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Humours Of Tullyknockbrine](../src/folk/the_humours_of_tullyknockbrine.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Humours Of Westmeath](../src/folk/the_humours_of_westmeath.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Humours Of Westport](../src/folk/the_humours_of_westport.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Humours Of Whiskey](../src/folk/the_humours_of_whiskey.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [The Hunter's Purse](../src/folk/the_hunters_purse.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Hurricane](../src/folk/the_hurricane.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Hut In The Bog](../src/folk/the_hut_in_the_bog.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Idle Road](../src/folk/the_idle_road.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [The Imperial March (Darth Vader's Theme)](../src/pop/the_imperial_march_darth_vaders_theme.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [The Impossible Dream](../src/openbook/t/the_impossible_dream.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The Inch Worm](../src/openbook/t/the_inch_worm.ly.tera) | Initial 328 | M, S, B | Notice; Route: Fine at 10 |
| [The Independence](../src/folk/the_independence.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Indian Queen](../src/folk/the_indian_queen.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [The Inverness Gathering](../src/folk/the_inverness_gathering.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Irish](../src/folk/the_irish.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Irish American](../src/folk/the_irish_american.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Irish Washerwoman](../src/openbook/t/the_irish_washerwoman.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The Irish Waterman](../src/folk/the_irish_waterman.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Iron Man](../src/folk/the_iron_man.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Ivy Leaf](../src/folk/the_ivy_leaf.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Jackets Green](../src/folk/the_jackets_green.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Japanese Sandman](../src/openbook/t/the_japanese_sandman.ly.tera) | Initial 328 | M, S, B | - |
| [The Job Of Journeywork](../src/folk/the_job_of_journeywork.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Jockey At The Fair](../src/folk/the_jockey_at_the_fair.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The John Dunbar Theme](../src/pop/the_john_dunbar_theme.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [The Jolly Seven](../src/folk/the_jolly_seven.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Jolly Tinker](../src/folk/the_jolly_tinker.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Joys Of Wedlock](../src/folk/the_joys_of_wedlock.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Jug Of Punch](../src/folk/the_jug_of_punch.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Kerry Cow](../src/folk/the_kerry_cow.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Kerry Dance](../src/folk/the_kerry_dance.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Kerry Jig](../src/folk/the_kerry_jig.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Kesh](../src/folk/the_kesh.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Key Of The Convent](../src/folk/the_key_of_the_convent.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Key To Love](../src/openbook/t/the_key_to_love.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [The Kildare Fancy](../src/folk/the_kildare_fancy.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Kilfenora](../src/folk/the_kilfenora.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Kilfenora Lass](../src/folk/the_kilfenora_lass.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Killarney Boys Of Pleasure](../src/folk/the_killarney_boys_of_pleasure.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Killashandra Lasses](../src/folk/the_killashandra_lasses.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Killavil](../src/folk/the_killavil.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Killavil Fancy](../src/folk/the_killavil_fancy.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Killavil Postman](../src/folk/the_killavil_postman.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Kilmovee](../src/folk/the_kilmovee.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The King Is Coming](../src/gospel/the_king_is_coming.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 19, "To Coda" at 32, "D.S. al Coda" at 34, coda at 35 |
| [The King Of The Cannibal Islands](../src/folk/the_king_of_the_cannibal_islands.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The King of the Fairies](../src/folk/the_king_of_the_fairies.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The King's](../src/folk/the_kings.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Kinnegad Slashers](../src/folk/the_kinnegad_slashers.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [The Kiss Waltz](../src/openbook/t/the_kiss_waltz.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Ties: 15 |
| [The Kitchen Maid](../src/folk/the_kitchen_maid.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Kitten](../src/folk/the_kitten.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Knights Of Saint Patrick](../src/folk/the_knights_of_saint_patrick.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Knocknaboul](../src/folk/the_knocknaboul.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Knocknagoshel](../src/folk/the_knocknagoshel.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [The Lad with the Plaidie](../src/folk/the_lad_with_the_plaidie.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 6 |
| [The Ladies Of Carrick](../src/folk/the_ladies_of_carrick.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Ladies Pantalettes](../src/folk/the_ladies_pantalettes.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Lads Of Alnwick](../src/folk/the_lads_of_alnwick.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Lads Of Dunse](../src/folk/the_lads_of_dunse.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Lads Of Laois](../src/folk/the_lads_of_laois.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Lady In Red](../src/pop/the_lady_in_red.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [The Lady Of The House](../src/folk/the_lady_of_the_house.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Lady On The Island](../src/folk/the_lady_on_the_island.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Lady's Cup Of Tea](../src/folk/the_ladys_cup_of_tea.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Lady's In Love With You](../src/openbook/t/the_ladys_in_love_with_you.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The Laird Of Drumblair](../src/folk/the_laird_of_drumblair.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [The Lakes Of Killarney](../src/folk/the_lakes_of_killarney.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [The Lakes Of Ponchartrain](../src/folk/the_lakes_of_ponchartrain.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Lakes Of Sligo](../src/folk/the_lakes_of_sligo.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Lamplighter's Serenade](../src/openbook/t/the_lamplighters_serenade.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The Lancer's](../src/folk/the_lancers.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [The Lark in the Clear Air](../src/folk/the_lark_in_the_clear_air.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [The Lark In The Morning](../src/folk/the_lark_in_the_morning.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [The Lark On The Strand](../src/folk/the_lark_on_the_strand.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [The Lark's March](../src/folk/the_larks_march.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Lass Of Ballintra](../src/folk/the_lass_of_ballintra.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Lass Of Carracastle](../src/folk/the_lass_of_carracastle.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Lass That Made The Bed For Me](../src/folk/the_lass_that_made_the_bed_for_me.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 5 |
| [The Lasses Of Stewarton](../src/folk/the_lasses_of_stewarton.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [The Lasses' Fashions](../src/folk/the_lasses_fashions.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 7; No chords |
| [The Lassie's Fancy](../src/folk/the_lassies_fancy.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Last Chance](../src/folk/the_last_chance.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Last Mile Home](../src/country/the_last_mile_home.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 60 |
| [The Last Post](../src/folk/the_last_post.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [The Last Rose Of Summer](../src/classical/the_last_rose_of_summer.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 2 |
| [The Last Thing on My Mind](../src/folk/the_last_thing_on_my_mind.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [The Last Time I Felt Like This](../src/pop/the_last_time_i_felt_like_this.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 17, 42; Notice; Index |
| [The Last Waltz](../src/pop/the_last_waltz.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [The Last Word in Lonesome Is Me](../src/country/the_last_word_in_lonesome_is_me.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "fine" at 20, "D.C.alfine" at 36; Endings: malformed repeat/ending markup flattened |
| [The Late Late Show](../src/openbook/t/the_late_late_show.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Laurel Tree](../src/folk/the_laurel_tree.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Lazy Song](../src/pop/the_lazy_song.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 2, coda at 16, "D.S. al Coda" at 37, coda at 38 |
| [The Lea Rigg](../src/folk/the_lea_rigg.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The League](../src/folk/the_league.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Leaving of Liverpool](../src/folk/the_leaving_of_liverpool.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [The Left Handed Fiddler](../src/folk/the_left_handed_fiddler.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Leg Of The Duck](../src/folk/the_leg_of_the_duck.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Legacy](../src/folk/the_legacy.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Leitrim](../src/folk/the_leitrim.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Leitrim Fancy](../src/folk/the_leitrim_fancy.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [The Leitrim Thrush](../src/folk/the_leitrim_thrush.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Liffey Banks](../src/folk/the_liffey_banks.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Lilies In The Field](../src/folk/the_lilies_in_the_field.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Lilting Banshee](../src/folk/the_lilting_banshee.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Lilting Fisherman](../src/folk/the_lilting_fisherman.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Limerick Lasses](../src/folk/the_limerick_lasses.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Limerick Rake](../src/folk/the_limerick_rake.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Limestone Rock](../src/folk/the_limestone_rock.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Lion Sleeps Tonight](../src/pop/the_lion_sleeps_tonight.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [The Lisdoonvarna](../src/folk/the_lisdoonvarna.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 6; No chords |
| [The Lisheen](../src/folk/the_lisheen.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Little Boy That Santa Claus Forgot](../src/christmas/the_little_boy_that_santa_claus_forgot.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Little Diamond](../src/folk/the_little_diamond.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Little Drummer Boy](../src/openbook/t/the_little_drummer_boy.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Little Heathy Hill](../src/folk/the_little_heathy_hill.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Lobster](../src/folk/the_lobster.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Loco-motion](../src/openbook/t/the_loco_motion.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Logical Song](../src/rockbook/supertramp/the_logical_song.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [The London Lasses](../src/folk/the_london_lasses.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Lonely Bull](../src/pop/the_lonely_bull.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [The Lonely Man](../src/openbook/t/the_lonely_man.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 8; Notice; Index |
| [The Lonely One](../src/openbook/t/the_lonely_one.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 12, 48; Notice; Index |
| [The Lonely Shepherd](../src/pop/the_lonely_shepherd.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: "2nd time To Coda" at 26, coda at 45 |
| [The Lonesome Road](../src/openbook/t/the_lonesome_road.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [The Long And Winding Road](../src/rockbook/beatles/the_long_and_winding_road.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 29, "D.S. al Coda" at 34, coda at 35 |
| [The Long Note](../src/folk/the_long_note.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Long Strand](../src/folk/the_long_strand.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Longacre](../src/folk/the_longacre.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Longer I Serve Him](../src/gospel/the_longer_i_serve_him.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [The Longest Day](../src/pop/the_longest_day.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 2, "D.S." at 51; Endings: forward repeat assumed at 19 |
| [The Longest Time](../src/pop/the_longest_time.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Longford Collector](../src/folk/the_longford_collector.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Longford Tinker](../src/folk/the_longford_tinker.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Look Of Love](../src/openbook/t/the_look_of_love.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Lord Of The Dance](../src/folk/the_lord_of_the_dance.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Lord's My Shepherd](../src/gospel/the_lords_my_shepherd.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [The Lord's Prayer](../src/gospel/the_lords_prayer.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [The Lost And Found](../src/folk/the_lost_and_found.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Lost Chord](../src/gospel/the_lost_chord.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [The Love Nest](../src/openbook/t/the_love_nest.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Low Country Dance](../src/folk/the_low_country_dance.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [The Low Highland](../src/folk/the_low_highland.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Luck Penny](../src/folk/the_luck_penny.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Lullaby Of Broadway](../src/openbook/t/the_lullaby_of_broadway.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 29, 30, 37, 38; Notice; Page |
| [The Macroom Lasses](../src/folk/the_macroom_lasses.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Magic Slipper](../src/folk/the_magic_slipper.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Magic Touch](../src/pop/the_magic_touch.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Magnificent Seven](../src/pop/the_magnificent_seven.ly.tera) | Batch 11 (200) | M, S, B, E | Spacing: 5, 9, 33, 37; Notice; Index |
| [The Magpie's Nest](../src/folk/the_magpies_nest.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Maid At The Spinning Wheel](../src/folk/the_maid_at_the_spinning_wheel.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Maid At The Well](../src/folk/the_maid_at_the_well.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Maid Behind The Bar](../src/folk/the_maid_behind_the_bar.ly.tera) | Batch 22 (400) | M, S, B, E | Ties: 1; Endings: forward repeat assumed at 1 |
| [The Maid I Never Forgot](../src/folk/the_maid_i_never_forgot.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Maid In The Cherry Tree](../src/folk/the_maid_in_the_cherry_tree.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Maid Of Feakle](../src/folk/the_maid_of_feakle.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Maid On The Green](../src/folk/the_maid_on_the_green.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Maid That Tends The Goats](../src/folk/the_maid_that_tends_the_goats.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Maiden That Jigged It In Style](../src/folk/the_maiden_that_jigged_it_in_style.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Maids In The Meadow](../src/folk/the_maids_in_the_meadow.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Maids Of Ardagh](../src/folk/the_maids_of_ardagh.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [The Maids Of Castlebar](../src/folk/the_maids_of_castlebar.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Maids Of Mitchelstown](../src/folk/the_maids_of_mitchelstown.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Maids Of Selma](../src/folk/the_maids_of_selma.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Maids Of Tulla](../src/folk/the_maids_of_tulla.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Man From Laramie](../src/openbook/t/the_man_from_laramie.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [The Man Of The House](../src/folk/the_man_of_the_house.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Man on the Flying Trapeze](../src/folk/the_man_on_the_flying_trapeze.ly.tera) | Initial 328 | M, S, B | - |
| [The Man Who Shot Liberty Valance](../src/pop/the_man_who_shot_liberty_valance.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Endings: 51 |
| [The Man With The Bag](../src/christmas/the_man_with_the_bag.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [The Man With The Banjo](../src/openbook/t/the_man_with_the_banjo.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [The March Hare](../src/folk/the_march_hare.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Marines' Hymn](../src/folk/the_marines_hymn.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [The Market Town](../src/folk/the_market_town.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Marquis Of Huntley](../src/folk/the_marquis_of_huntley.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Marvelous Toy](../src/folk/the_marvelous_toy.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [The Master's Return](../src/folk/the_masters_return.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Matelot](../src/folk/the_matelot.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Mathematician](../src/folk/the_mathematician.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The May Morning Dew](../src/folk/the_may_morning_dew.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Meeting Of The Waters](../src/folk/the_meeting_of_the_waters.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [The Mermaid Of Mullaghmore](../src/folk/the_mermaid_of_mullaghmore.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Merry Boys Of Greenland](../src/folk/the_merry_boys_of_greenland.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [The Merry Christmas Polka](../src/christmas/the_merry_christmas_polka.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Merry Days Of Easter](../src/folk/the_merry_days_of_easter.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Merry Harriers](../src/folk/the_merry_harriers.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Merry Sisters Of Fate](../src/folk/the_merry_sisters_of_fate.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Merry Thatcher](../src/folk/the_merry_thatcher.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Midnight Special](../src/rockbook/creedence_clearwater_revival/the_midnight_special.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 19, coda at 32, "To Coda" at 32, "D.S. al Coda" at 52, coda at 53, "Coda" at 53; Endings: backward repeat assumed at 51 |
| [The Midnight Sun Will Never Set](../src/openbook/t/the_midnight_sun_will_never_set.ly.tera) | Initial 328 | M, S, B | Spacing: 2, 4, 19, 21; Notice |
| [The Mill Stream](../src/folk/the_mill_stream.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Miller Of Droghan](../src/folk/the_miller_of_droghan.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Miller's Maggot](../src/folk/the_millers_maggot.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Milliner's Daughter](../src/folk/the_milliners_daughter.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Millpond](../src/folk/the_millpond.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Mills Are Grinding](../src/folk/the_mills_are_grinding.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Miners Of Wicklow](../src/folk/the_miners_of_wicklow.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Minstrel Boy](../src/folk/the_minstrel_boy.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [The Minstrel's Fancy](../src/folk/the_minstrels_fancy.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Mist Covered Mountain](../src/folk/the_mist_covered_mountain.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 15, 31 |
| [The Mistletoe Kiss](../src/christmas/the_mistletoe_kiss.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [The Monaghan Jig](../src/folk/the_monaghan_jig.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 4, 5 |
| [The Monsignor's Blessing](../src/folk/the_monsignors_blessing.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Moon Of Manakoora](../src/openbook/t/the_moon_of_manakoora.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Moon Was Yellow](../src/openbook/t/the_moon_was_yellow.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 24; Notice; Index |
| [The Mooncoin](../src/folk/the_mooncoin.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Moontrane](../src/openbook/t/the_moontrane.ly.tera) | Initial 328 | M, S, B | Notice |
| [The Morning Dew](../src/folk/the_morning_dew.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Morning Lark](../src/folk/the_morning_lark.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Morpeth Lasses](../src/folk/the_morpeth_lasses.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Mossy Banks](../src/folk/the_mossy_banks.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Most Beautiful Girl](../src/country/the_most_beautiful_girl.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 20, "D.C. al Coda" at 36, "Coda" at 37 |
| [The Most Beautiful Girl in the World](../src/openbook/t/the_most_beautiful_girl_in_the_world.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The Most Wonderful Day Of The Year](../src/christmas/the_most_wonderful_day_of_the_year.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 16 |
| [The Mountain Lark](../src/folk/the_mountain_lark.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Mountain Top](../src/folk/the_mountain_top.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Mountains Of Mourne](../src/folk/the_mountains_of_mourne.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Mountains Of Pomeroy](../src/folk/the_mountains_of_pomeroy.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Moving Bog](../src/folk/the_moving_bog.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [The Mug of Brown Ale](../src/folk/the_mug_of_brown_ale.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Mullingar Lea](../src/folk/the_mullingar_lea.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Mullingar Races](../src/folk/the_mullingar_races.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [The Munster](../src/folk/the_munster.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Munster Cloak](../src/folk/the_munster_cloak.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Munster Lass](../src/folk/the_munster_lass.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [The Murray River](../src/folk/the_murray_river.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Murroe](../src/folk/the_murroe.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Muses](../src/folk/the_muses.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [The Music Goes Round and Round](../src/openbook/t/the_music_goes_round_and_round.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The Music Played](../src/pop/the_music_played.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 19; Notice; Index; Endings: 8 |
| [The Musical Priest](../src/folk/the_musical_priest.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [The Mystery](../src/folk/the_mystery.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Naughty Lady Of Shady Lane](../src/pop/the_naughty_lady_of_shady_lane.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [The Navvy On The Shore](../src/folk/the_navvy_on_the_shore.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The New Century](../src/folk/the_new_century.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [The New Copperplate](../src/folk/the_new_copperplate.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The New Day](../src/folk/the_new_day.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The New Found Out](../src/folk/the_new_found_out.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The New Mown Meadows](../src/folk/the_new_mown_meadows.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The New Road](../src/folk/the_new_road.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Newfoundland](../src/folk/the_newfoundland.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Night Before Larry Was Stretched](../src/folk/the_night_before_larry_was_stretched.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Night Cap](../src/folk/the_night_cap.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [The Night Has A Thousand Eyes](../src/openbook/t/the_night_has_a_thousand_eyes.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Night Is Young And You're So Beautiful](../src/openbook/t/the_night_is_young_and_youre_so_beautiful.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8; Notice; Index |
| [The Night They Drove Old Dixie Down](../src/rockbook/the_band/the_night_they_drove_old_dixie_down.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Night We Called It A Day](../src/openbook/t/the_night_we_called_it_a_day.ly.tera) | Initial 328 | M, S, B | Spacing: 17, 21; Notice |
| [The Night We Had The Goats](../src/folk/the_night_we_had_the_goats.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Nine Points Of Roguery](../src/folk/the_nine_points_of_roguery.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Noisy Curlew](../src/folk/the_noisy_curlew.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The North Clare](../src/folk/the_north_clare.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The North Wind](../src/folk/the_north_wind.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Northern Lights Of Old Aberdeen](../src/folk/the_northern_lights_of_old_aberdeen.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [The Notebook](../src/pop/the_notebook.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [The Nuns' Chorus](../src/openbook/t/the_nuns_chorus.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [The Oak Tree](../src/folk/the_oak_tree.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Odd Couple](../src/openbook/t/the_odd_couple.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The Old Blackthorn](../src/folk/the_old_blackthorn.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Old Bush](../src/folk/the_old_bush.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Old Claddagh Ring](../src/folk/the_old_claddagh_ring.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Old Copperplate](../src/folk/the_old_copperplate.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [The Old Crossroads](../src/folk/the_old_crossroads.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Old Dudeen](../src/folk/the_old_dudeen.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Old Favourite](../src/folk/the_old_favourite.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Old Grey Goose](../src/folk/the_old_grey_goose.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Old Grey Mare](../src/folk/the_old_grey_mare.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Old Horned Sheep or The Humours Of Donnybrook](../src/folk/the_old_horned_sheep_or_the_humours_of_donnybrook.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Old Lamplighter](../src/pop/the_old_lamplighter.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [The Old Lancashire Hornpipe](../src/folk/the_old_lancashire_hornpipe.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Old Maids Of Galway](../src/folk/the_old_maids_of_galway.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Old Monaghan Twig](../src/folk/the_old_monaghan_twig.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Old Pensioner](../src/folk/the_old_pensioner.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Old Piano Roll Blues](../src/openbook/t/the_old_piano_roll_blues.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [The Old Rugged Cross](../src/openbook/t/the_old_rugged_cross.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Old Rugged Cross Made The Difference](../src/gospel/the_old_rugged_cross_made_the_difference.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [The Old Rustic Bridge By The Mill](../src/folk/the_old_rustic_bridge_by_the_mill.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [The Old Spinning Wheel](../src/country/the_old_spinning_wheel.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [The Old Stage](../src/folk/the_old_stage.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [The Old Time Wedding](../src/folk/the_old_time_wedding.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Old Torn Petticoat](../src/folk/the_old_torn_petticoat.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Old Wheel Of Fortune](../src/folk/the_old_wheel_of_fortune.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Old Wife Of Coverdale](../src/folk/the_old_wife_of_coverdale.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Olive Tree](../src/pop/the_olive_tree.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 32 |
| [The One I Love Belongs To Somebody Else](../src/openbook/t/the_one_i_love_belongs_to_somebody_else.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The One Rose](../src/openbook/t/the_one_rose.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [The Only One](../src/pop/the_only_one.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [The Orange Rogue](../src/folk/the_orange_rogue.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Orphan](../src/folk/the_orphan.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Other High](../src/folk/the_other_high.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [The Parting Glass](../src/folk/the_parting_glass.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [The Peacock's Feathers](../src/folk/the_peacocks_feathers.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Pearl Wedding](../src/folk/the_pearl_wedding.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [The Peeler's Jacket](../src/folk/the_peelers_jacket.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Perfect Cure](../src/folk/the_perfect_cure.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [The Periwig](../src/folk/the_periwig.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [The Petite Waltz](../src/pop/the_petite_waltz.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 35, "D.S.alFine" at 67; Endings: malformed repeat/ending markup flattened |
| [The Phantom Of The Opera](../src/openbook/t/the_phantom_of_the_opera.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 52; Notice; Index; Endings: 111 |
| [The Phrygian Whistle](../src/folk/the_phrygian_whistle.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Pig Aitin' Nuts In The Woods](../src/folk/the_pig_aitin_nuts_in_the_woods.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Pigeon On The Gate](../src/folk/the_pigeon_on_the_gate.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [The Pigtown Fling](../src/folk/the_pigtown_fling.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Pinch of Snuff](../src/folk/the_pinch_of_snuff.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [The Pipe On The Hob](../src/folk/the_pipe_on_the_hob.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Piper In The Cave](../src/folk/the_piper_in_the_cave.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Piper In The Meadow Straying](../src/folk/the_piper_in_the_meadow_straying.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Piper On Horseback](../src/folk/the_piper_on_horseback.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Piper's Chair](../src/folk/the_pipers_chair.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Piper's Despair](../src/folk/the_pipers_despair.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Piper's Picnic](../src/folk/the_pipers_picnic.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Pitnacree Ferrymen](../src/folk/the_pitnacree_ferrymen.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Plains Of Boyle](../src/folk/the_plains_of_boyle.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Planes Land Downtown In San Diego](../src/pop/the_planes_land_downtown_in_san_diego.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 5, 17, 31, 43, 68, 70, 72; Endings: forward repeat assumed at 59 |
| [The Pleasures Of Hope](../src/folk/the_pleasures_of_hope.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Poker Party Polka](../src/folk/the_poker_party_polka.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [The Policeman's Holiday](../src/folk/the_policemans_holiday.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 10, forward repeat assumed at 18; No chords |
| [The Polygon](../src/folk/the_polygon.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Poor People Of Paris](../src/openbook/t/the_poor_people_of_paris.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The Poppy Leaf](../src/folk/the_poppy_leaf.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Prayer](../src/pop/the_prayer.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [The Presbyterian](../src/folk/the_presbyterian.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Pretty Girl Milking Her Cow](../src/folk/the_pretty_girl_milking_her_cow.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 2; No chords |
| [The Pretty Girls Of Mayo](../src/folk/the_pretty_girls_of_mayo.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Price Of A Pig](../src/folk/the_price_of_a_pig.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Pride Of The Bronx](../src/folk/the_pride_of_the_bronx.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Priest](../src/folk/the_priest.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Priest In His Boots](../src/folk/the_priest_in_his_boots.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Prisoner's Song](../src/folk/the_prisoners_song.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Prodigal Son](../src/folk/the_prodigal_son.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [The Pullet](../src/folk/the_pullet.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Quaker's Wife](../src/folk/the_quakers_wife.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [The Quarrelsome Piper](../src/folk/the_quarrelsome_piper.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Queen Of May](../src/folk/the_queen_of_may.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Queen Of Sluts](../src/folk/the_queen_of_sluts.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Queen Of The Rushes](../src/folk/the_queen_of_the_rushes.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Queen Of The West](../src/folk/the_queen_of_the_west.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Queen's Jig](../src/folk/the_queens_jig.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [The Quilty](../src/folk/the_quilty.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Raggle Taggle Gypsies](../src/folk/the_raggle_taggle_gypsies.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Raheen](../src/folk/the_raheen.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Railway](../src/folk/the_railway.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Rainy Day](../src/folk/the_rainy_day.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Rake](../src/folk/the_rake.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Rakes Of Clonmel](../src/folk/the_rakes_of_clonmel.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Rambler](../src/folk/the_rambler.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [The Rambling Pitchfork](../src/folk/the_rambling_pitchfork.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Rambling Sailor](../src/folk/the_rambling_sailor.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [The Ranger's Waltz](../src/country/the_rangers_waltz.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 17, "D.S.alfine" at 34 |
| [The Rattlin' Bog](../src/folk/the_rattlin_bog.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 4, 8, 9, 12, 13, 14, 15, 16; Notice; Index |
| [The Ravelled Hank Of Yarn](../src/folk/the_ravelled_hank_of_yarn.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Reconciliation](../src/folk/the_reconciliation.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Red Baron](../src/openbook/t/the_red_baron.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 1, 2, 7, 8, 9, 11, 12, 13, 14, 16; Notice; Index |
| [The Red Haired Girl Of Tulloch](../src/folk/the_red_haired_girl_of_tulloch.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Red-Haired Lass](../src/folk/the_red_haired_lass.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Reel Of Bogie](../src/folk/the_reel_of_bogie.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Reel Of Mullinavat](../src/folk/the_reel_of_mullinavat.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Reel Of Tulloch](../src/folk/the_reel_of_tulloch.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Reel With The Birl](../src/folk/the_reel_with_the_birl.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Repeal Of The Union](../src/folk/the_repeal_of_the_union.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Return Of Spring](../src/folk/the_return_of_spring.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Return To Miltown](../src/folk/the_return_to_miltown.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Riff Song](../src/openbook/t/the_riff_song.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 1, 3, 9, 11; Notice; Index |
| [The Ring](../src/openbook/t/the_ring.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [The River Seine](../src/openbook/t/the_river_seine.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [The Road North](../src/folk/the_road_north.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Road To Reel](../src/folk/the_road_to_reel.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Road To Taynuilt](../src/folk/the_road_to_taynuilt.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Road To Town](../src/folk/the_road_to_town.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Road To Tralee](../src/folk/the_road_to_tralee.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [The Rock Theme](../src/pop/the_rock_theme.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [The Rocket Man](../src/rockbook/spotnicks/the_rocket_man.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [The Rocky Road To Dublin](../src/folk/the_rocky_road_to_dublin.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Rogue's March](../src/folk/the_rogues_march.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [The Rollicking Boys Of Tandragee](../src/folk/the_rollicking_boys_of_tandragee.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Rollicking Irishman](../src/folk/the_rollicking_irishman.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Rolling Waves](../src/folk/the_rolling_waves.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [The Roman Wall](../src/folk/the_roman_wall.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Rooms Of Dooagh](../src/folk/the_rooms_of_dooagh.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Rooskey](../src/folk/the_rooskey.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Roscommon](../src/folk/the_roscommon.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Rose](../src/pop/the_rose.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 21; Notice; Index |
| [The Rose In The Gap](../src/folk/the_rose_in_the_gap.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Rose In The Heather](../src/folk/the_rose_in_the_heather.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [The Rose of Allendale](../src/folk/the_rose_of_allendale.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [The Rose Of Aranmore](../src/folk/the_rose_of_aranmore.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [The Rose Of Glamorgan](../src/folk/the_rose_of_glamorgan.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [The Rose Of No Man's Land](../src/openbook/t/the_rose_of_no_mans_land.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [The Rose Of Tralee](../src/folk/the_rose_of_tralee.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [The Rose Tattoo](../src/openbook/t/the_rose_tattoo.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 50, 51; Notice; Index |
| [The Rosses Highland](../src/folk/the_rosses_highland.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Roving Bachelor](../src/folk/the_roving_bachelor.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Roving Kind](../src/folk/the_roving_kind.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "D.C. al Coda" at 26 |
| [The Rowan Tree](../src/folk/the_rowan_tree.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Ruined Old Cottage In The Glen](../src/folk/the_ruined_old_cottage_in_the_glen.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Rusty Gulley](../src/folk/the_rusty_gulley.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Sailor On The Rock](../src/folk/the_sailor_on_the_rock.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Sailor's Bonnet](../src/folk/the_sailors_bonnet.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Sailor's Cravat](../src/folk/the_sailors_cravat.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Salamanca](../src/folk/the_salamanca.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Sandymount](../src/folk/the_sandymount.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Savior Is Waiting](../src/gospel/the_savior_is_waiting.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [The Scartaglen](../src/folk/the_scartaglen.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Scholar](../src/folk/the_scholar.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Scolding Wife](../src/folk/the_scolding_wife.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Scotch Ramble](../src/folk/the_scotch_ramble.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 1, forward repeat assumed at 5 |
| [The Scotsman Over The Border](../src/folk/the_scotsman_over_the_border.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Second Star](../src/folk/the_second_star.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Second Time Around](../src/openbook/t/the_second_time_around.ly.tera) | Initial 328 | M, S, B | - |
| [The Secret Of Christmas](../src/christmas/the_secret_of_christmas.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 12, 16; Notice; Index |
| [The Self](../src/folk/the_self.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [The Setting Sun](../src/folk/the_setting_sun.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [The Seventh Dawn](../src/openbook/t/the_seventh_dawn.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 16, 24, 32, 34; Notice; Index; Endings: 32 |
| [The Shaskeen](../src/folk/the_shaskeen.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Sheep Under The Snow](../src/folk/the_sheep_under_the_snow.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Shepherd And Shepherdess](../src/folk/the_shepherd_and_shepherdess.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Shepherd's Daughter](../src/folk/the_shepherds_daughter.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Shepherd's Wife](../src/folk/the_shepherds_wife.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Ships Are Sailing](../src/folk/the_ships_are_sailing.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [The Shoemaker's Fancy](../src/folk/the_shoemakers_fancy.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Short Grass](../src/folk/the_short_grass.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Showman's Fancy](../src/folk/the_showmans_fancy.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Shrine Of Saint Cecilia](../src/gospel/the_shrine_of_saint_cecilia.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [The Siamese Cat Song](../src/openbook/t/the_siamese_cat_song.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [The Sidewalks Of New York](../src/folk/the_sidewalks_of_new_york.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 52; Notice; Index; Endings: 63 |
| [The Siege Of Ennis](../src/folk/the_siege_of_ennis.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Silver Slipper](../src/folk/the_silver_slipper.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Silver Spear](../src/folk/the_silver_spear.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [The Silver Spire](../src/folk/the_silver_spire.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Silver Vale](../src/folk/the_silver_vale.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Simple Life](../src/openbook/t/the_simple_life.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The Single Petal Of A Rose](../src/openbook/t/the_single_petal_of_a_rose.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 1, Fine at 16, D.S. at 40 |
| [The Sister's](../src/folk/the_sisters.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Skaters' Waltz](../src/classical/the_skaters_waltz.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "fine" at 18, "fine" at 38, "fine" at 38; Endings: malformed repeat/ending markup flattened |
| [The Sliabh Luachra](../src/folk/the_sliabh_luachra.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Sligo Maid](../src/folk/the_sligo_maid.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Sloe](../src/folk/the_sloe.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Sluggard Tapper](../src/folk/the_sluggard_tapper.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [The Smell Of The Bog](../src/folk/the_smell_of_the_bog.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Smith's A Gallant Fireman](../src/folk/the_smiths_a_gallant_fireman.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Smoky Chimney](../src/folk/the_smoky_chimney.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Snuff Wife](../src/folk/the_snuff_wife.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 9, forward repeat assumed at 26; No chords |
| [The Soldier's Cloak](../src/folk/the_soldiers_cloak.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Soldiers In The Park](../src/openbook/t/the_soldiers_in_the_park.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [The Solid Rock](../src/gospel/the_solid_rock.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [The Solstice](../src/folk/the_solstice.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Song Is Ended](../src/openbook/t/the_song_is_ended.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The Song Of Songs](../src/openbook/t/the_song_of_songs.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [The Song That Goes Like This](../src/openbook/t/the_song_that_goes_like_this.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [The Sound Of Mull](../src/folk/the_sound_of_mull.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Sound of Music](../src/openbook/t/the_sound_of_music.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Sounds Of Silence](../src/pop/the_sounds_of_silence.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The South American Way](../src/openbook/t/the_south_american_way.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The Southwest Wind](../src/folk/the_southwest_wind.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Spey In Spate](../src/folk/the_spey_in_spate.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Spike Island Lasses](../src/folk/the_spike_island_lasses.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Spindle Shank](../src/folk/the_spindle_shank.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 6; No chords |
| [The Spinning Wheel](../src/folk/the_spinning_wheel.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Spirits Of Wine](../src/folk/the_spirits_of_wine.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [The Sport Of The Chase](../src/folk/the_sport_of_the_chase.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Sporting Days Of Easter](../src/folk/the_sporting_days_of_easter.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Sporting Pitchfork](../src/folk/the_sporting_pitchfork.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Sportsman's](../src/folk/the_sportsmans.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Spotted Pony](../src/folk/the_spotted_pony.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Squirrel Hunters](../src/folk/the_squirrel_hunters.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Stack Of Barley](../src/folk/the_stack_of_barley.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Stack Of Oats](../src/folk/the_stack_of_oats.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Stack Of Wheat](../src/folk/the_stack_of_wheat.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Standing Abbey](../src/folk/the_standing_abbey.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Star Above The Garter](../src/folk/the_star_above_the_garter.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Star O' Rabbie Burns](../src/folk/the_star_o_rabbie_burns.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [The Star Of Munster](../src/folk/the_star_of_munster.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Star Of The County Down](../src/folk/the_star_of_the_county_down.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Stars And Stripes Forever](../src/classical/the_stars_and_stripes_forever.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [The Stars Will Remember](../src/openbook/t/the_stars_will_remember.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 8, 9; Notice; Index |
| [The Statue Of Liberty](../src/gospel/the_statue_of_liberty.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 17, 49 |
| [The Steampacket](../src/folk/the_steampacket.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Stolen Purse](../src/folk/the_stolen_purse.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [The Stone In The Field](../src/folk/the_stone_in_the_field.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Stoney Steps](../src/folk/the_stoney_steps.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Story](../src/pop/the_story.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 18, 22, 24 |
| [The Story Of My Life](../src/openbook/t/the_story_of_my_life.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The Story Of Tina](../src/pop/the_story_of_tina.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [The Stranger](../src/folk/the_stranger.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Stripper](../src/openbook/t/the_stripper.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 30; Notice; Page; Endings: 29 |
| [The Stroll](../src/pop/the_stroll.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [The Summer Knows](../src/openbook/t/the_summer_knows.ly.tera) | Initial 328 | M, S, B | - |
| [The Sunny Banks](../src/folk/the_sunny_banks.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Sunshine](../src/folk/the_sunshine.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Sunshine Of Your Smile](../src/openbook/t/the_sunshine_of_your_smile.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [The Surround](../src/folk/the_surround.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Sussex Waltz](../src/folk/the_sussex_waltz.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [The Swaggering Jig](../src/folk/the_swaggering_jig.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Swallow's Tail](../src/folk/the_swallows_tail.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Sweep's](../src/folk/the_sweeps.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Sweet Flowers Of Milltown](../src/folk/the_sweet_flowers_of_milltown.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Sweetest Sounds](../src/openbook/t/the_sweetest_sounds.ly.tera) | Initial 328 | M, S, B | Spacing: 16; Notice |
| [The Sweetest Thing (I've Ever Known)](../src/country/the_sweetest_thing_ive_ever_known.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [The Sweetheart Of Sigma Chi](../src/openbook/t/the_sweetheart_of_sigma_chi.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 8, 13, 16, 17, 23, 24, 31, 34; Notice; Page |
| [The Sweetheart Tree](../src/openbook/t/the_sweetheart_tree.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 32; Notice; Index |
| [The Swiss Boy](../src/folk/the_swiss_boy.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Sylph](../src/folk/the_sylph.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [The Tail Toddle](../src/folk/the_tail_toddle.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [The Tailor's Thimble](../src/folk/the_tailors_thimble.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Tailor's Twist](../src/folk/the_tailors_twist.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Tap Room](../src/folk/the_tap_room.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [The Tar Road To Sligo](../src/folk/the_tar_road_to_sligo.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Teddy Bears' Picnic](../src/openbook/t/the_teddy_bears_picnic.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: backward repeat assumed at 26 |
| [The Tempest](../src/folk/the_tempest.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Templehouse](../src/folk/the_templehouse.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Tennessee Wig-Walk](../src/country/the_tennessee_wig_walk.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, empty final ending after 9 |
| [The Tenpenny Piece](../src/folk/the_tenpenny_piece.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Theme From The Pink Panther](../src/openbook/t/the_theme_from_the_pink_panther.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [The Things I Love](../src/openbook/t/the_things_i_love.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The Third Man Theme](../src/openbook/t/the_third_man_theme.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [The Three Bells](../src/folk/the_three_bells.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [The Three Scones Of Boxty](../src/folk/the_three_scones_of_boxty.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Three Sea Captains](../src/folk/the_three_sea_captains.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Thrush In The Storm](../src/folk/the_thrush_in_the_storm.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [The Tijuana Jail](../src/country/the_tijuana_jail.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: segno at 17, "Fine" at 30, "D.S. al Fine" at 45 |
| [The Tinker's Frolic](../src/folk/the_tinkers_frolic.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Tinker's Stick](../src/folk/the_tinkers_stick.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Tip-Top](../src/folk/the_tip_top.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Tipsy Parson](../src/folk/the_tipsy_parson.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Toastmaster](../src/folk/the_toastmaster.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [The Ton or Jessie's Hornpipe](../src/folk/the_ton_or_jessies_hornpipe.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Toormore](../src/folk/the_toormore.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Top Of The Maol](../src/folk/the_top_of_the_maol.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [The Town I Loved So Well](../src/folk/the_town_i_loved_so_well.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [The Traveller](../src/folk/the_traveller.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Trees Of The Field](../src/gospel/the_trees_of_the_field.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 25 |
| [The Trip To Athlone](../src/folk/the_trip_to_athlone.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Trip To Brittany](../src/folk/the_trip_to_brittany.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Trip To Galway](../src/folk/the_trip_to_galway.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Trip To Killarney](../src/folk/the_trip_to_killarney.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 9, forward repeat assumed at 17, forward repeat assumed at 25; No chords |
| [The Trip To Sligo](../src/folk/the_trip_to_sligo.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Trip We Took Over The Mountain](../src/folk/the_trip_we_took_over_the_mountain.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Trolley Song](../src/openbook/t/the_trolley_song.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The Trouble With Hello Is Goodbye](../src/openbook/t/the_trouble_with_hello_is_goodbye.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 7, 8; Notice; Index |
| [The Trouper](../src/folk/the_trouper.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [The Trowie Burn](../src/folk/the_trowie_burn.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 17; No chords |
| [The Trumpet](../src/folk/the_trumpet.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Turf Lodge](../src/folk/the_turf_lodge.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [The Turnpike](../src/folk/the_turnpike.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Turnpike Gate](../src/folk/the_turnpike_gate.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Twelfth Of Never](../src/openbook/t/the_twelfth_of_never.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Twist](../src/rockbook/chubby_checker/the_twist.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The U.S. Air Force (Wild Blue Yonder)](../src/folk/the_u_s_air_force_wild_blue_yonder.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 7, 15; Notice; Index; Endings: malformed repeat/ending markup flattened |
| [The Ugly Duckling](../src/openbook/t/the_ugly_duckling.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [The Union](../src/folk/the_union.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Upperchurch](../src/folk/the_upperchurch.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Valley Of Knockanure](../src/folk/the_valley_of_knockanure.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Very Thought Of You](../src/openbook/t/the_very_thought_of_you.ly.tera) | Initial 328 | M, S, B | Spacing: 13; Notice |
| [The Victory](../src/folk/the_victory.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Village Of St. Bernadette](../src/gospel/the_village_of_st_bernadette.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [The Virgin Mary Had A Baby Boy](../src/christmas/the_virgin_mary_had_a_baby_boy.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [The Virginia](../src/folk/the_virginia.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Volga Boat Song](../src/folk/the_volga_boat_song.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Walls Of Liscarrol](../src/folk/the_walls_of_liscarrol.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [The Waltz Of The Little Girls](../src/folk/the_waltz_of_the_little_girls.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Wandering Minstrel](../src/folk/the_wandering_minstrel.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Warsaw Concerto](../src/classical/the_warsaw_concerto.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: segno at 17, coda at 33, "To Coda" at 33, "D.S. al Coda" at 55, "Coda" at 56 |
| [The Washington Post](../src/classical/the_washington_post.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [The Water Is Wide](../src/folk/the_water_is_wide.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [The Waterloo Dance](../src/folk/the_waterloo_dance.ly.tera) | Batch 22 (400) | M, S, B, E | Ties: 22; Endings: forward repeat assumed at 2 |
| [The Way He Makes Me Feel](../src/openbook/t/the_way_he_makes_me_feel.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The Way It Used To Be](../src/pop/the_way_it_used_to_be.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [The Way That He Loves](../src/gospel/the_way_that_he_loves.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [The Way We Were](../src/openbook/t/the_way_we_were.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 39, 41; Notice; Page |
| [The Way You Do The Things You Do](../src/pop/the_way_you_do_the_things_you_do.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 8, 10, 12, 14, 16, 23; Notice; Index |
| [The Wayfaring Stranger](../src/folk/the_wayfaring_stranger.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Ties: 6; No chords |
| [The Wayward Wind](../src/country/the_wayward_wind.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Weaver and His Wife](../src/folk/the_weaver_and_his_wife.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 16; Endings: forward repeat assumed at 11 |
| [The Wedding](../src/pop/the_wedding.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [The Wedding Of The Painted Doll](../src/openbook/t/the_wedding_of_the_painted_doll.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: segno at 5, "Fine" at 35, "D.S. al Fine" at 68 |
| [The Wedding Song](../src/pop/the_wedding_song.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "fine" at 45; Endings: malformed repeat/ending markup flattened |
| [The West End](../src/folk/the_west_end.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Western](../src/folk/the_western.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [The Westmeath Hunt](../src/folk/the_westmeath_hunt.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Wexford](../src/folk/the_wexford.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Wexford Lasses](../src/folk/the_wexford_lasses.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Wheels Of The World](../src/folk/the_wheels_of_the_world.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Whiffenpoof Song](../src/openbook/t/the_whiffenpoof_song.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Whinny Hills Of Leitrim](../src/folk/the_whinny_hills_of_leitrim.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Whistling Postman](../src/folk/the_whistling_postman.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The Whistling Waltz](../src/openbook/t/the_whistling_waltz.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [The White Cliffs of Dover](../src/openbook/t/the_white_cliffs_of_dover.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The White Cockade](../src/folk/the_white_cockade.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [The White Dove](../src/openbook/t/the_white_dove.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [The White Petticoat](../src/folk/the_white_petticoat.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [The White World Of Winter](../src/openbook/t/the_white_world_of_winter.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 16; Notice; Index |
| [The Widow Magee](../src/folk/the_widow_magee.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Wild Colonial Boy](../src/folk/the_wild_colonial_boy.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [The Wild Geese](../src/folk/the_wild_geese.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [The Wild Irishman](../src/folk/the_wild_irishman.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [The Wild One](../src/folk/the_wild_one.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Wild Rover](../src/folk/the_wild_rover.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [The Wily Old Bachelor](../src/folk/the_wily_old_bachelor.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [The Wind Beneath My Wings](../src/openbook/t/the_wind_beneath_my_wings.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Wind That Shakes The Barley](../src/folk/the_wind_that_shakes_the_barley.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [The Windmill's Turning](../src/pop/the_windmills_turning.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [The Windmills Of Your Mind](../src/openbook/t/the_windmills_of_your_mind.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Ties: 38 |
| [The Windsor Waltz](../src/openbook/t/the_windsor_waltz.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [The Winner Takes It All](../src/pop/the_winner_takes_it_all.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [The Wise Maid](../src/folk/the_wise_maid.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [The Wizard's Waltz](../src/folk/the_wizards_waltz.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [The Wonder Of It All](../src/gospel/the_wonder_of_it_all.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 12, 17, 28, 29, 36, 44, 49, 60, 61, 68, 76, 81, 92, 93, 100 |
| [The Wonder Of You](../src/pop/the_wonder_of_you.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Wonderful World of Christmas](../src/christmas/the_wonderful_world_of_christmas.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [The Woodpecker Song](../src/pop/the_woodpecker_song.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [The Woods Of Old Limerick](../src/folk/the_woods_of_old_limerick.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [The World I Used To Know](../src/country/the_world_i_used_to_know.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [The Wren](../src/folk/the_wren.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [The Yellow Rose Of Texas](../src/folk/the_yellow_rose_of_texas.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [The Yellow Tinker](../src/folk/the_yellow_tinker.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Yellow Wattle](../src/folk/the_yellow_wattle.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [The Yeti](../src/folk/the_yeti.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [The Young Ones](../src/pop/the_young_ones.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Them There Eyes](../src/openbook/t/them_there_eyes.ly.tera) | Initial 328 | M, S, B | - |
| [Theme For A Dream](../src/pop/theme_for_a_dream.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Theme From Dr. Kildare](../src/pop/theme_from_dr_kildare.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Theme From Frasier](../src/pop/theme_from_frasier.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 9, 14, 15, 16, 18; Notice; Index |
| [Theme from Ice Castles](../src/openbook/t/theme_from_ice_castles.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 8, 8, 9, 9, 10, 10, 10, 11, 11, 13, 19, 20, 20, 22, 23, 29, 29, 30, 30, 31, 31, 31, 32, 32, 34, 36, 38, 41, 41; Notice; Page; Route: segno at 18; Endings: 12 |
| [Theme From New York, New York](../src/openbook/t/theme_from_new_york_new_york.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Theme From Schindler's List](../src/classical/theme_from_schindlers_list.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 3, 17; Notice; Index |
| [Theme From The Godfather II](../src/pop/theme_from_the_godfather_ii.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Then Came The Morning](../src/gospel/then_came_the_morning.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 9, 13, 17, 22, 25, 31, 33, 43, 47, 51, 56, 59, 65, 67, 77, 81, 85, 90, 93, 99, 101 |
| [There Came A Young Man](../src/folk/there_came_a_young_man.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [There Goes My Everything](../src/country/there_goes_my_everything.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [There Goes My Heart](../src/openbook/t/there_goes_my_heart.ly.tera) | Initial 328 | M, S, B | Spacing: 12, 32, 34; Notice |
| [There Goes That Song Again](../src/openbook/t/there_goes_that_song_again.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Ties: 28 |
| [There Is A River](../src/gospel/there_is_a_river.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [There Is A Tavern In The Town](../src/folk/there_is_a_tavern_in_the_town.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [There Is No Christmas Like A Home Christmas](../src/christmas/there_is_no_christmas_like_a_home_christmas.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 8; Notice; Index |
| [There Must Be A Way](../src/openbook/t/there_must_be_a_way.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [There She Goes](../src/pop/there_she_goes.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 43, 57; Notice; Index; Route: segno at 32, "D.S. al Fine" at 57 |
| [There You'll Be](../src/pop/there_youll_be.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [There! I've Said It Again](../src/openbook/t/there_ive_said_it_again.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 9; Notice; Page |
| [There'll Always Be An England](../src/folk/therell_always_be_an_england.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 17, "D.S. al Fine" at 25 |
| [There's A Bridle Hangin' On The Wall](../src/country/theres_a_bridle_hangin_on_the_wall.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: 64 |
| [There's A Kind Of Hush](../src/pop/theres_a_kind_of_hush.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 13 |
| [There's A Long, Long Trail](../src/openbook/t/theres_a_long_long_trail.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [There's A Moon Out Tonight](../src/pop/theres_a_moon_out_tonight.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 17; Notice; Index |
| [There's A Rainbow 'Round My Shoulder](../src/openbook/t/theres_a_rainbow_round_my_shoulder.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [There's A Tear In My Beer](../src/country/theres_a_tear_in_my_beer.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [There's No Business Like Show Business](../src/openbook/t/theres_no_business_like_show_business.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [There's No You](../src/openbook/t/theres_no_you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 24; Notice; Page |
| [There's Something About A Soldier](../src/folk/theres_something_about_a_soldier.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [There's Something About That Name](../src/gospel/theres_something_about_that_name.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [There's Something About You](../src/pop/theres_something_about_you.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [There's Something You Should Know](../src/openbook/t/theres_something_you_should_know.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [There's Yes! Yes! In Your Eyes](../src/openbook/t/theres_yes_yes_in_your_eyes.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [These Boots Are Made for Walkin'](../src/pop/these_boots_are_made_for_walkin.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [These Things Take Time](../src/rockbook/smiths/these_things_take_time.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 9, 12, 15, 18, 24, 48, 54, 72, 77, 79, 86 |
| [They Call The Wind Maria](../src/openbook/t/they_call_the_wind_maria.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 28; Notice; Index; Endings: 26, 28 |
| [They Say It's Wonderful](../src/openbook/t/they_say_its_wonderful.ly.tera) | Initial 328 | M, S, B | Spacing: 31; Notice |
| [They Won't Go When I Go](../src/pop/they_wont_go_when_i_go.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 29; Route: segno at 1, "To Coda" at 11, "D.S. al Coda" at 49, coda at 50; Endings: forward repeat assumed at 1, empty final ending after 25, 19 |
| [They're Either Too Young Or Too Old](../src/openbook/t/theyre_either_too_young_or_too_old.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Thine Alone](../src/openbook/t/thine_alone.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Things](../src/pop/things.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Things Ain't What They Used to Be](../src/openbook/t/things_aint_what_they_used_to_be.ly.tera) | Initial 328 | M, S, B | Notice; Route: to coda at 10, D.C. at 24, coda at 25 |
| [Thinking Of You](../src/openbook/t/thinking_of_you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 1, 9, 16, 23, 25; Notice; Page |
| [This Charming Man](../src/rockbook/smiths/this_charming_man.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [This Could Be The Start Of Something Big](../src/openbook/t/this_could_be_the_start_of_something_big.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [This Father's Day](../src/pop/this_fathers_day.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 43 |
| [This Funny World](../src/openbook/t/this_funny_world.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [This Guy's In Love](../src/openbook/t/this_guys_in_love.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 25; Notice; Page; Ties: 23 |
| [This Happy Feeling](../src/openbook/t/this_happy_feeling.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [This Heart of Mine](../src/openbook/t/this_heart_of_mine.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [This Heaven](../src/rockbook/pink_floyd/this_heaven.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [This I Dig of You](../src/openbook/t/this_i_dig_of_you.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 8, 24 |
| [This I Swear](../src/pop/this_i_swear.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [This Is A Great Country](../src/openbook/t/this_is_a_great_country.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [This Is All I Ask](../src/openbook/t/this_is_all_i_ask.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [This Is Me](../src/pop/this_is_me.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 24; Notice; Index |
| [This Is My Father's World](../src/gospel/this_is_my_fathers_world.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [This Is My Love, Do You Like Her?](../src/folk/this_is_my_love_do_you_like_her.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [This Is My Song](../src/pop/this_is_my_song.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [This Is The Army, Mr. Jones](../src/openbook/t/this_is_the_army_mr_jones.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 59 |
| [This Is The Life](../src/openbook/t/this_is_the_life.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: empty final ending after 32, 31 |
| [This Is The Time I Must Sing](../src/gospel/this_is_the_time_i_must_sing.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [This Land Is Your Land](../src/folk/this_land_is_your_land.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 9, "DC al Fine" at 19 |
| [This Little Light of Mine](../src/gospel/this_little_light_of_mine.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [This Love](../src/pop/this_love.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [This Magic Moment](../src/pop/this_magic_moment.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [This Masquerade](../src/openbook/t/this_masquerade.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 3, D.S. at 34, coda at 35 |
| [This Nearly Was Mine](../src/openbook/t/this_nearly_was_mine.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Route: "To Coda" at 10, "D.C. al Coda" at 32, coda at 33 |
| [This Ole House](../src/country/this_ole_house.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [This Town Ain't Big Enough for the Both of Us](../src/rockbook/sparks/this_town_aint_big_enough_for_the_both_of_us.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "at 5th verse go to CODA" at 8; Endings: forward repeat assumed at 22, forward repeat assumed at 28 |
| [This Train (Is Bound For Glory)](../src/gospel/this_train_is_bound_for_glory.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [This World Is Not My Home](../src/gospel/this_world_is_not_my_home.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Thomas Leixlip The Proud](../src/folk/thomas_leixlip_the_proud.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Thomond Bridge](../src/folk/thomond_bridge.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Thompson's](../src/folk/thompsons.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Thoroughly Modern Millie](../src/openbook/t/thoroughly_modern_millie.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Those Lazy-Hazy-Crazy Days Of Summer](../src/pop/those_lazy_hazy_crazy_days_of_summer.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 13, "D.S. al Coda" at 33, coda at 34 |
| [Those Magnificent Men In Their Flying Machines](../src/pop/those_magnificent_men_in_their_flying_machines.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 2, "Fine" at 32, "D.S. al Fine" at 49 |
| [Those Were The Days](../src/openbook/t/those_were_the_days.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 1, 2, 4, 5, 6; Notice; Page; Endings: 32 |
| [Thou Art Worthy](../src/gospel/thou_art_worthy.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Thou Swell](../src/openbook/t/thou_swell.ly.tera) | Initial 328 | M, S, B | - |
| [Three Coins In The Fountain](../src/openbook/t/three_coins_in_the_fountain.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 20, 31, 32, 33, 34; Notice; Page |
| [Three Days Gone](../src/pop/three_days_gone.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 1, 5, 6, 15, 31, 47 |
| [Three Little Birds](../src/rockbook/bob_marley/three_little_birds.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 11; Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Three Little Sisters](../src/openbook/t/three_little_sisters.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: segno at 2, "Fine" at 18, "D.S. al Fine" at 25, "D.S. al Fine" at 25 |
| [Three Little Words](../src/openbook/t/three_little_words.ly.tera) | Initial 328 | M, S, B | - |
| [Three O'Clock In The Morning](../src/openbook/t/three_oclock_in_the_morning.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [Three Times A Lady](../src/pop/three_times_a_lady.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Through A Long And Sleepless Night](../src/openbook/t/through_a_long_and_sleepless_night.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Through It All](../src/gospel/through_it_all.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 13, 45, 77 |
| [Through the Fire](../src/pop/through_the_fire.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 2, 20; Endings: repeat end assumed at 24 |
| [Thugamar Fein An Samhradh Linn](../src/folk/thugamar_fein_an_samhradh_linn.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Ti Amero](../src/pop/ti_amero.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 4, 8, 25, 29, 41, 43, 45, 51, 63, 71; Notice; Index |
| [Ticket To Ride](../src/rockbook/beatles/ticket_to_ride.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Tickle Her Leg With The Barley Straw](../src/folk/tickle_her_leg_with_the_barley_straw.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Tico-Tico no Fuba](../src/openbook/t/tico_tico_no_fuba.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 2, coda at 27, "D.S. al Coda" at 27, coda at 28, "D.C." at 44; Endings: malformed repeat/ending markup flattened |
| [Tie A Yellow Ribbon Round The Ole Oak Tree](../src/pop/tie_a_yellow_ribbon_round_the_ole_oak_tree.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Tie Me Kangaroo Down, Sport](../src/folk/tie_me_kangaroo_down_sport.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Tie The Bonnet](../src/folk/tie_the_bonnet.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [Tie The Ribbons](../src/folk/tie_the_ribbons.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Tied A Dicsőség](../src/gospel/tied_a_dicsoseg.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Tiger Rag](../src/openbook/t/tiger_rag.ly.tera) | Initial 328 | M, S, B | - |
| [Tighe's Rare](../src/folk/tighes_rare.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Tijuana Taxi](../src/pop/tijuana_taxi.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Til The Storm Passes By](../src/gospel/til_the_storm_passes_by.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 25, 57, 89, 121 |
| [Till](../src/openbook/t/till.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 31, 33; Notice; Page |
| [Till I Waltz Again With You](../src/openbook/t/till_i_waltz_again_with_you.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Till The End Of The World](../src/country/till_the_end_of_the_world.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 11; Notice; Index; Endings: 51 |
| [Till The End Of Time](../src/openbook/t/till_the_end_of_time.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Till Then](../src/openbook/t/till_then.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Till There Was You](../src/openbook/t/till_there_was_you.ly.tera) | Initial 328 | M, S, B | Notice |
| [Till We Meet Again](../src/openbook/t/till_we_meet_again.ly.tera) | Initial 328 | M, S, B | - |
| [Tim Maloney's](../src/folk/tim_maloneys.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Time after time](../src/openbook/t/time_after_time.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Time in a Bottle](../src/pop/time_in_a_bottle.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 33, "D.S. al Coda" at 49, coda at 50 |
| [Time Of The Season](../src/rockbook/zombies/time_of_the_season.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Time on My Hands](../src/openbook/t/time_on_my_hands.ly.tera) | Initial 328 | M, S, B | Spacing: 31, 33 |
| [Time Waits for No One](../src/openbook/t/time_waits_for_no_one.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: 32 |
| [Time Was](../src/openbook/t/time_was.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 15, 31; Notice |
| [Times Of Your Life](../src/pop/times_of_your_life.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Timmy Clifford's](../src/folk/timmy_cliffords.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Timmy Collins'](../src/folk/timmy_collins.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Timour The Tartar](../src/folk/timour_the_tartar.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Tin Gee Gee](../src/folk/tin_gee_gee.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Ting-A-Ling-A Jingle](../src/country/ting_a_ling_a_jingle.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Tinker Hill](../src/folk/tinker_hill.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Tinker Polka](../src/folk/tinker_polka.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "To Coda" at 28, "D.C. al Coda" at 32, coda at 33 |
| [Tiny Bubbles](../src/pop/tiny_bubbles.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Tip Toe Through The Tulips With Me](../src/openbook/t/tip_toe_through_the_tulips_with_me.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Titanium](../src/pop/titanium.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Titoli (Trinita)](../src/pop/titoli_trinita.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: coda at 10, "Fine" at 10, coda at 21, "D.C. al Fine" at 29; Endings: forward repeat assumed at 1; No chords |
| [Tizenharom Ezustpityke](../src/folk/tizenharom_ezustpityke.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 12; No chords |
| [To Drive The Cold Winter Away](../src/folk/to_drive_the_cold_winter_away.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [To Each His Own](../src/openbook/t/to_each_his_own.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [To Give (The Reason I Live)](../src/pop/to_give_the_reason_i_live.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [To God Be the Glory](../src/gospel/to_god_be_the_glory.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [To Know Him Is To Love Him](../src/pop/to_know_him_is_to_love_him.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [To Life](../src/openbook/t/to_life.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [To Love Again (From Nocturne in Eb Major)](../src/openbook/t/to_love_again_from_nocturne_in_eb_major.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [To Love And Be Loved](../src/openbook/t/to_love_and_be_loved.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [To Love Somebody](../src/pop/to_love_somebody.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [To Make You Feel My Love](../src/rockbook/bob_dylan/to_make_you_feel_my_love.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [To Sir With Love](../src/pop/to_sir_with_love.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 11 |
| [To Where You Are](../src/pop/to_where_you_are.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 21, 38, 43; Notice; Index; Route: segno at 13, "To Coda" at 20, "D.S. al Coda" at 38, coda at 39 |
| [To You](../src/openbook/t/to_you.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 15, 16, 32; Notice; Index |
| [To You, Sweetheart, Aloha](../src/folk/to_you_sweetheart_aloha.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Tobin's Favourite](../src/folk/tobins_favourite.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Today](../src/folk/today.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 27, backward repeat assumed at 22; No chords |
| [Todo O Sentimento](../src/openbook/t/todo_o_sentimento.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Tom and Jerry](../src/folk/tom_and_jerry.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Tom Billy's](../src/folk/tom_billys.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Tom Busby's](../src/folk/tom_busbys.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Tom Cruise Crazy](../src/rockbook/jonathan_coulton/tom_cruise_crazy.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Tom Doherty's](../src/folk/tom_dohertys.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Tom Dooley](../src/folk/tom_dooley.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Tom Howard's](../src/folk/tom_howards.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Tom Mhic's](../src/folk/tom_mhics.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Tom Moylan's Frolic](../src/folk/tom_moylans_frolic.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 5; No chords |
| [Tom Pate](../src/folk/tom_pate.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Tom Ward's Downfall](../src/folk/tom_wards_downfall.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Tombigbee](../src/folk/tombigbee.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Tomeen O'Dea's](../src/folk/tomeen_odeas.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Tommy Bhetty's](../src/folk/tommy_bhettys.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Tommy Coen's](../src/folk/tommy_coens.ly.tera) | Batch 23 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Tommy Gunn's](../src/folk/tommy_gunns.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Tommy Peoples'](../src/folk/tommy_peoples.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Tomorrow Morning](../src/folk/tomorrow_morning.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [Tomorrow Never Comes](../src/country/tomorrow_never_comes.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 19; Notice; Index; Endings: forward repeat assumed at 1 |
| [Tonight](../src/openbook/t/tonight.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [Tonight I Celebrate My Love](../src/pop/tonight_i_celebrate_my_love.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 20, "D.S. al Coda" at 22, coda at 23 |
| [Too Beautiful To Last](../src/openbook/t/too_beautiful_to_last.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Too Close For Comfort](../src/openbook/t/too_close_for_comfort.ly.tera) | Initial 328 | M, S, B | Notice |
| [Too Fat Polka](../src/pop/too_fat_polka.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Too Late Now](../src/openbook/t/too_late_now.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8; Notice; Page |
| [Too Marvelous For Words](../src/openbook/t/too_marvelous_for_words.ly.tera) | Initial 328 | M, S, B | Notice |
| [Too Shy To Say](../src/pop/too_shy_to_say.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: empty final ending after 17 |
| [Too Soon To Know](../src/country/too_soon_to_know.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Too Young](../src/openbook/t/too_young.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [Too-ra-loo-ra-loo-ral](../src/openbook/t/too_ra_loo_ra_loo_ral.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Toot, Toot, Tootsie](../src/openbook/t/toot_toot_tootsie.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 3, 5, 7, 20, 36, 48, 52; Notice; Page |
| [Top Hat, White Tie And Tails](../src/openbook/t/top_hat_white_tie_and_tails.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: repeat end assumed at 50 |
| [Top It Off](../src/folk/top_it_off.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Top of the World](../src/pop/top_of_the_world.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 16; Notice; Index; Route: segno at 33, "D.S." at 54; Endings: malformed repeat/ending markup flattened |
| [Topsy](../src/openbook/t/topsy.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 8, 28; Notice; Page |
| [Torn](../src/pop/torn.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: coda at 52, "D.S. al Coda" at 53, coda at 54; Endings: malformed repeat/ending markup flattened |
| [Toss The Feathers](../src/folk/toss_the_feathers.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Total Eclipse Of The Heart](../src/pop/total_eclipse_of_the_heart.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 1, "To Coda" at 39, "D.S. al Coda" at 41, coda at 42; Endings: forward repeat assumed at 1 |
| [Touch Me If You Dare](../src/folk/touch_me_if_you_dare.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Toureendarby](../src/folk/toureendarby.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Tout Va Bien](../src/rockbook/cali/tout_va_bien.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Route: "To Coda" at 20, coda at 28 |
| [Town Without Pity](../src/openbook/t/town_without_pity.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Toyland](../src/christmas/toyland.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 11 |
| [Tra Va Ruggit Creest](../src/folk/tra_va_ruggit_creest.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Traces](../src/rockbook/classics_iv/traces.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 18, 22, 34, 61, 70; Notice; Index |
| [Tralee Gaol](../src/folk/tralee_gaol.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Tramps And Hawkers](../src/folk/tramps_and_hawkers.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Traumerei](../src/classical/traumerei.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Travelin' Light](../src/pop/travelin_light.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Travelin' Man](../src/pop/travelin_man.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Trees](../src/openbook/t/trees.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Tricotism](../src/openbook/t/tricotism.ly.tera) | Initial 328 | M, S, B | Notice |
| [Trim The Velvet](../src/folk/trim_the_velvet.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Trip To Margate](../src/folk/trip_to_margate.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Tripping Down The Stairs](../src/folk/tripping_down_the_stairs.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Tripping To The Well](../src/folk/tripping_to_the_well.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Tripping Upstairs](../src/folk/tripping_upstairs.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Tristan Begins](../src/classical/tristan_begins.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Triumphal March](../src/classical/triumphal_march.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Trois Petites Notes De Musique](../src/pop/trois_petites_notes_de_musique.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "To Coda" at 13, coda at 57; Endings: forward repeat assumed at 1; No chords |
| [Trolletjes](../src/pop/trolletjes.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "D.C." at 14 |
| [Trollpolska](../src/folk/trollpolska.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Trouble In Mind](../src/openbook/t/trouble_in_mind.ly.tera) | Initial 328 | M, S, B | - |
| [Trouble Is A Man](../src/openbook/t/trouble_is_a_man.ly.tera) | Initial 328 | M, S, B | Spacing: 9 |
| [Trout In The Bath](../src/folk/trout_in_the_bath.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [True Blue Lou](../src/openbook/t/true_blue_lou.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [True Love](../src/openbook/t/true_love.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Trumpet Voluntary](../src/classical/trumpet_voluntary.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "Fine" at 16, "D.C. al Fine" at 64 |
| [Try](../src/pop/try.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Try A Little Kindness](../src/country/try_a_little_kindness.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 23 |
| [Try A Little Tenderness](../src/openbook/t/try_a_little_tenderness.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 32; Notice; Page |
| [Try To Remember](../src/openbook/t/try_to_remember.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Tu Mi Delirio](../src/openbook/t/tu_mi_delirio.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: "D.C." at 43 |
| [Tu Scendi Dalle Stelle](../src/christmas/tu_scendi_dalle_stelle.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Tuff](../src/openbook/t/tuff.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Tul A Vizen](../src/folk/tul_a_vizen.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Tulips From Amsterdam](../src/folk/tulips_from_amsterdam.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Tullochgorum](../src/folk/tullochgorum.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Tumbalalaika](../src/folk/tumbalalaika.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Tumble The Tinker](../src/folk/tumble_the_tinker.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Tumbling Tumbleweeds](../src/country/tumbling_tumbleweeds.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Tune For Dad](../src/folk/tune_for_dad.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Turkey In The Straw](../src/folk/turkey_in_the_straw.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Turn Out the Stars](../src/openbook/t/turn_out_the_stars.ly.tera) | Initial 328 | M, S, B | - |
| [Turn! Turn! Turn!](../src/folk/turn_turn_turn.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Turning Tables](../src/pop/turning_tables.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 33, "D.S. al Coda" at 66, coda at 67; Endings: malformed repeat/ending markup flattened |
| [Turnpike Side](../src/folk/turnpike_side.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Tuttle's](../src/folk/tuttles.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Twee ogen zo blauw](../src/folk/twee_ogen_zo_blauw.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 2, 48; No chords |
| [Tweedlee Dee](../src/pop/tweedlee_dee.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Twenty-Four Hours From Tulsa](../src/pop/twenty_four_hours_from_tulsa.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: segno at 28, "To Coda" at 38, coda at 39, "D.S. al Coda" at 50, coda at 52, "Coda" at 52, "Fine" at 62 |
| [Twilight Time](../src/openbook/t/twilight_time.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 5, 8, 10; Notice; Page; Route: segno at 1, "To Coda" at 6, "D.S. al Coda" at 18, coda at 19; Endings: 7 |
| [Twinkle, Twinkle, Little Star](../src/folk/twinkle_twinkle_little_star.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 8 |
| [Two Different Worlds](../src/openbook/t/two_different_worlds.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Two for the Road](../src/openbook/t/two_for_the_road.ly.tera) | Initial 328 | M, S, B | - |
| [Two Guitars](../src/openbook/t/two_guitars.ly.tera) | Initial 328 | M, S, B | - |
| [Two Little Boys](../src/openbook/t/two_little_boys.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Two Little Girls In Blue](../src/openbook/t/two_little_girls_in_blue.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Two Lost Souls](../src/openbook/t/two_lost_souls.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Two Silhouettes](../src/openbook/t/two_silhouettes.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 40 |
| [Two Sleepy People](../src/openbook/t/two_sleepy_people.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 32; Notice; Page |
| [Tzena, Tzena, Tzena](../src/openbook/t/tzena_tzena_tzena.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Táim In Arrears](../src/folk/taim_in_arrears.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Táimse Im' Chodladh](../src/folk/taimse_im_chodladh.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Tápláló Szent Kenyér](../src/gospel/taplalo_szent_kenyer.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, forward repeat assumed at 17 |
| [Töltsd teli pajtás poharad](../src/folk/toltsd_teli_pajtas_poharad.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Uber Den Wolken](../src/folk/uber_den_wolken.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Udvaromon Aranyvalyu, Aranykut](../src/folk/udvaromon_aranyvalyu_aranykut.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Ugly Beauty](../src/openbook/u/ugly_beauty.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Ugye Gondolsz Néha Rám](../src/folk/ugye_gondolsz_neha_ram.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Uist](../src/folk/uist.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Ukulele Lady](../src/openbook/u/ukulele_lady.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Una furtiva lagrima](../src/classical/una_furtiva_lagrima.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Una Nube Blanca](../src/folk/una_nube_blanca.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Unchain My Heart](../src/pop/unchain_my_heart.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 24, 48; Notice; Index |
| [Uncle Reuben](../src/folk/uncle_reuben.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Unclouded Day](../src/gospel/unclouded_day.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Under A Violet Moon](../src/rockbook/blackmores_night/under_a_violet_moon.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 13, backward repeat assumed at 59 |
| [Under His Wings](../src/gospel/under_his_wings.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Under Paris Skies](../src/openbook/u/under_paris_skies.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: "D.C. al Coda" at 33, coda at 34 |
| [Under the Boardwalk](../src/pop/under_the_boardwalk.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "D,S,al.fine" at 28 |
| [Under The Bridge](../src/rockbook/red_hot_chili_peppers/under_the_bridge.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 18; Endings: repeat end assumed at 74; No chords |
| [Under The Bridges Of Paris](../src/openbook/u/under_the_bridges_of_paris.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Under The Double Eagle](../src/classical/under_the_double_eagle.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Under The Sea](../src/openbook/u/under_the_sea.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Undercover](../src/openbook/u/undercover.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 9, "To Coda" at 20, "To Coda" at 21, "To Coda" at 21, "D.S. al Coda" at 24, coda at 25 |
| [Underneath The Arches](../src/openbook/u/underneath_the_arches.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Underneath The Spreading Chestnut Tree](../src/folk/underneath_the_spreading_chestnut_tree.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Underneath Your Clothes](../src/pop/underneath_your_clothes.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 5, coda at 26, segno at 36, coda at 37 |
| [Unintended](../src/rockbook/muse/unintended.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Unless](../src/openbook/u/unless.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Unless It's You](../src/openbook/u/unless_its_you.ly.tera) | Initial 328 | M, S, B | - |
| [Until It's Time For You To Go](../src/openbook/u/until_its_time_for_you_to_go.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: Fine at 16, D.C. at 49 |
| [Until Then](../src/gospel/until_then.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Until You've Known The Love Of God](../src/gospel/until_youve_known_the_love_of_god.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Up Against The Buachaláns](../src/folk/up_against_the_buachalans.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Up And About In The Morning](../src/folk/up_and_about_in_the_morning.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 9, forward repeat assumed at 17; No chords |
| [Up And Doon Da Harbour](../src/folk/up_and_doon_da_harbour.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Up Da Stroods](../src/folk/up_da_stroods.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Up In The Garret](../src/folk/up_in_the_garret.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Up Jumped Spring](../src/openbook/u/up_jumped_spring.ly.tera) | Initial 328 | M, S, B | Notice |
| [Up Jumped The Devil](../src/folk/up_jumped_the_devil.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Up Leitrim](../src/folk/up_leitrim.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Up On The Housetop](../src/christmas/up_on_the_housetop.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 1, 18, 20 |
| [Up Sligo](../src/folk/up_sligo.ly.tera) | Batch 25 (400) | M, S, B, E | - |
| [Up To Your Knees In Sand](../src/folk/up_to_your_knees_in_sand.ly.tera) | Batch 25 (400) | M, S, B, E | Endings: forward repeat assumed at 9; No chords |
| [Up, Up And Away](../src/pop/up_up_and_away.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "D.C. al Fine" at 44 |
| [Upstairs, Downstairs Theme](../src/pop/upstairs_downstairs_theme.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Uptown Girl](../src/pop/uptown_girl.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Ur-Chnoc Chein Mhic Cainte](../src/folk/ur_chnoc_chein_mhic_cainte.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Uram, Irgalmazz](../src/gospel/uram_irgalmazz.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Used To](../src/rockbook/daughtry/used_to.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: segno at 12, segno at 12, segno at 12, segno at 12, segno at 12, "To Coda 2" at 18, "To Coda 1" at 19, "D.S. al Coda 1" at 30, coda at 31, "D.S. al Coda 2" at 45; No chords |
| [Utcára nyílik a kocsmaajtó](../src/folk/utcara_nyilik_a_kocsmaajto.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 2, "D.C. al Fine" at 6 |
| [Va, Pensiero](../src/classical/va_pensiero.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "Fine" at 9, "D.S." at 29 |
| [Valencia](../src/openbook/v/valencia.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: 11, 57 |
| [Valentine](../src/folk/valentine.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Variable](../src/pop/variable.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Vaya Con Dios](../src/openbook/v/vaya_con_dios.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 19 |
| [Vem Tar Hand Om Hösten?](../src/pop/vem_tar_hand_om_hosten.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Veni Jesu](../src/classical/veni_jesu.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Veni, Creator Spiritus](../src/gospel/veni_creator_spiritus.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Venus](../src/pop/venus.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Endings: 38 |
| [Venus In Blue Jeans](../src/pop/venus_in_blue_jeans.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 74; Notice; Index |
| [Verde](../src/pop/verde.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Verdi's Waltz](../src/folk/verdis_waltz.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Via Gellia](../src/folk/via_gellia.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Viaggio Nella Vita](../src/gospel/viaggio_nella_vita.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Vies Klein Varkentje](../src/folk/vies_klein_varkentje.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Vilia](../src/openbook/v/vilia.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Ties: 31 |
| [Vincent](../src/pop/vincent.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 2, "To Coda" at 23, "D.S. al Coda" at 41, coda at 42 |
| [Vincent Campbell's](../src/folk/vincent_campbells.ly.tera) | Batch 24 (400) | M, S, B, E | - |
| [Vinegar And Salt](../src/rockbook/hooverphonic/vinegar_and_salt.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Viper's Dream](../src/openbook/v/vipers_dream.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Virgo](../src/openbook/v/virgo.ly.tera) | Initial 328 | M, S, B | Notice |
| [Visa fran Rattvik](../src/folk/visa_fran_rattvik.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Visa fran Utanmyra](../src/folk/visa_fran_utanmyra.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Vissi d'arte (Tosca's Prayer)](../src/classical/vissi_darte_toscas_prayer.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Viva La Vida](../src/rockbook/coldplay/viva_la_vida.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 81, "To Coda" at 92, "D.S. al Coda" at 108, coda at 109 |
| [Vodka](../src/openbook/v/vodka.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Vol Vistu Gaily Star](../src/openbook/v/vol_vistu_gaily_star.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Volare](../src/openbook/v/volare.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Vole Crossing](../src/folk/vole_crossing.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 10 |
| [Volver](../src/openbook/v/volver.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Route: coda at 37, "D.C. al Coda" at 38, coda at 39 |
| [Vörös bor nem drága](../src/folk/voros_bor_nem_draga.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Wabash Blues](../src/openbook/w/wabash_blues.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Wait for the Wagon](../src/folk/wait_for_the_wagon.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Wait Till the Sun Shines Nellie](../src/openbook/w/wait_till_the_sun_shines_nellie.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 25, 32 |
| [Waiting At The Church](../src/openbook/w/waiting_at_the_church.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Waiting For A Girl Like You](../src/rockbook/foreigner/waiting_for_a_girl_like_you.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 60; Notice; Index |
| [Waiting For The Federals](../src/folk/waiting_for_the_federals.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Wake Me Up When September Ends](../src/rockbook/green_day/wake_me_up_when_september_ends.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 52, coda at 59, "D.S. al Coda" at 67, coda at 68; No chords |
| [Wake The Town And Tell The People](../src/openbook/w/wake_the_town_and_tell_the_people.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 8 |
| [Wake Up, Little Susie](../src/rockbook/everly_brothers/wake_up_little_susie.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "D.C. al Coda" at 45, coda at 46; Ties: 11 |
| [Walk Away](../src/pop/walk_away.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 11, 57 |
| [Walk Like a Man](../src/pop/walk_like_a_man.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Ties: 5, 32, 36; Endings: malformed repeat/ending markup flattened |
| [Walk On By](../src/openbook/w/walk_on_by.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Walk Right Back](../src/rockbook/everly_brothers/walk_right_back.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Walk Right In](../src/openbook/w/walk_right_in.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Walk Through This World With Me](../src/country/walk_through_this_world_with_me.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Walkin' In The Sunshine](../src/country/walkin_in_the_sunshine.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: "To Coda 2nd Time" at 16, coda at 17, coda at 26, "Coda" at 26 |
| [Walking Happy](../src/openbook/w/walking_happy.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 34; Notice; Index |
| [Walking In My Sleep](../src/folk/walking_in_my_sleep.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 1 |
| [Walking On Sunshine](../src/pop/walking_on_sunshine.ly.tera) | Batch 11 (200) | M, S, B, E | Spacing: 1, 2, 3; Notice; Index |
| [Walking The Floor Over You](../src/country/walking_the_floor_over_you.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, backward repeat assumed at 34 |
| [Wallop The Potlid](../src/folk/wallop_the_potlid.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Wallpaper Roses](../src/country/wallpaper_roses.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Walsh's](../src/folk/walshs.ly.tera) | Batch 23 (400) | M, S, B, E | - |
| [Walter Sammon's Grandmother](../src/folk/walter_sammons_grandmother.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Waltz Across Texas](../src/country/waltz_across_texas.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Waltz For Pelle](../src/folk/waltz_for_pelle.ly.tera) | Batch 26 (400) | M, S, B, E | Endings: forward repeat assumed at 19; No chords |
| [Waltz From Orsa](../src/folk/waltz_from_orsa.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Waltz In A Flat](../src/classical/waltz_in_a_flat.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Waltz New](../src/openbook/w/waltz_new.ly.tera) | Initial 328 | M, S, B | Route: to coda at 31, D.C. at 32, coda at 33 |
| [Waltz No. 2 (Suite for Variety Orchestra)](../src/classical/waltz_no_2_suite_for_variety_orchestra.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Waltz Of Love](../src/pop/waltz_of_love.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Waltz Of My Heart](../src/openbook/w/waltz_of_my_heart.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 33, "D.C. al Fine" at 66 |
| [Waltz Of The Flowers](../src/classical/waltz_of_the_flowers.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Waltzing Maria](../src/pop/waltzing_maria.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Waltzing Matilda](../src/openbook/w/waltzing_matilda.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Wandering The King's Highway](../src/folk/wandering_the_kings_highway.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 51 |
| [Wanted](../src/pop/wanted.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Wanted Dead Or Alive](../src/rockbook/bon_jovi/wanted_dead_or_alive.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Wanting You](../src/openbook/w/wanting_you.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Warm Valley](../src/openbook/w/warm_valley.ly.tera) | Initial 328 | M, S, B | - |
| [Warm-Up (A Round For Chorus)](../src/classical/warm_up_a_round_for_chorus.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Was wollen wir trinken](../src/folk/was_wollen_wir_trinken.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 1, 4, 5, 7, 11; Notice; Index |
| [Washington Square](../src/folk/washington_square.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Washtap Reel](../src/folk/washtap_reel.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Wasted Days And Wasted Nights](../src/country/wasted_days_and_wasted_nights.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 25 |
| [Watching The Detectives](../src/rockbook/elvis_costello/watching_the_detectives.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 47, 49, 59; Endings: forward repeat assumed at 33 |
| [Watchman, Tell Us Of The Night](../src/gospel/watchman_tell_us_of_the_night.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Waterloo](../src/country/waterloo.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Waters of Tyne](../src/folk/waters_of_tyne.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Ways Of The World](../src/folk/ways_of_the_world.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [We Are Many Parts](../src/gospel/we_are_many_parts.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [We Are So Blessed](../src/gospel/we_are_so_blessed.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [We Are The Champions](../src/rockbook/queen/we_are_the_champions.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [We Are The World](../src/pop/we_are_the_world.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [We Belong Together](../src/pop/we_belong_together.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [We Gather Together](../src/gospel/we_gather_together.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [We Hate It When Our Friends Become Successful](../src/rockbook/morrissey/we_hate_it_when_our_friends_become_successful.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 17, 41, 48, 49 |
| [We Have Come Into His House](../src/gospel/we_have_come_into_his_house.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [We Just Couldn't Say Goodbye](../src/openbook/w/we_just_couldnt_say_goodbye.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [We Need A Little Christmas](../src/christmas/we_need_a_little_christmas.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [We Shall Behold Him](../src/gospel/we_shall_behold_him.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [We Shall Not Be Moved](../src/folk/we_shall_not_be_moved.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 48; Notice; Index |
| [We Three (My Echo, My Shadow and Me)](../src/openbook/w/we_three_my_echo_my_shadow_and_me.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 32; Ties: 30, 31 |
| [We Three Kings Of Orient Are](../src/christmas/we_three_kings_of_orient_are.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [We Will Always Be Sweethearts](../src/openbook/w/we_will_always_be_sweethearts.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 31; Notice; Index |
| [We Wish You a Merry Christmas](../src/christmas/we_wish_you_a_merry_christmas.ly.tera) | Initial 328 | M, S, B | - |
| [We Won't Go Home Till Morning](../src/folk/we_wont_go_home_till_morning.ly.tera) | Batch 24 (400) | M, S, B, E | Ties: 18; No chords |
| [We'll Be Together Again](../src/openbook/w/well_be_together_again.ly.tera) | Initial 328 | M, S, B | Spacing: 9, 33; Notice |
| [We'll Gather Lilacs](../src/openbook/w/well_gather_lilacs.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: 54 |
| [We'll Let You Know](../src/rockbook/morrissey/well_let_you_know.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 15, 28, 29, 31, 32, 34 |
| [We'll Meet Again](../src/openbook/w/well_meet_again.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [We'll Sing In The Sunshine](../src/folk/well_sing_in_the_sunshine.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [We'll Understand It Better By and By](../src/gospel/well_understand_it_better_by_and_by.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 15, 31, 47 |
| [We're All Alone](../src/openbook/w/were_all_alone.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [We're Doing Something We Shouldn't Be Doing](../src/pop/were_doing_something_we_shouldnt_be_doing.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 10, 16; Route: "3rd time to CODA" at 14, "CODA" at 29; Endings: forward repeat assumed at 25 |
| [We're Going To Ibiza!](../src/pop/were_going_to_ibiza.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [We're Gonna Hang Out The Washing On The Siegfried Line](../src/folk/were_gonna_hang_out_the_washing_on_the_siegfried_line.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [We're In The Money](../src/openbook/w/were_in_the_money.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [We've Got Tonight](../src/rockbook/bob_seger/weve_got_tonight.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 41; Notice; Index |
| [We've Only Just Begun](../src/openbook/w/weve_only_just_begun.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 13, 17, 19, 20, 21, 22, 23, 24, 25, 36, 37, 38, 39, 40, 41, 42, 43, 44; Notice; Page |
| [Wearing Of The Green](../src/openbook/w/wearing_of_the_green.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Wedding Bells](../src/openbook/w/wedding_bells.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Wedding March](../src/openbook/w/wedding_march.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: segno at 1, "Fine" at 8, "D.S. al Fine" at 16 |
| [Weekend In New England](../src/openbook/w/weekend_in_new_england.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: segno at 10, "Fine" at 20, "D.C. al Fine" at 39 |
| [Weep No More](../src/openbook/w/weep_no_more.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 25; Notice; Index; Ties: 14 |
| [Weisst Du, Wieviel Sternlein Stehen](../src/folk/weisst_du_wieviel_sternlein_stehen.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Welcome Home Grainne](../src/folk/welcome_home_grainne.ly.tera) | Batch 24 (400) | M, S, B, E | Endings: forward repeat assumed at 10; No chords |
| [Welcome To My World](../src/country/welcome_to_my_world.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 16, 33, 35; Notice; Index; Endings: 33 |
| [Welcome Whisky Back Again](../src/folk/welcome_whisky_back_again.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Well All Right](../src/rockbook/buddy_holly/well_all_right.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Well, Did You Evah?](../src/openbook/w/well_did_you_evah.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Wellington's Advance](../src/folk/wellingtons_advance.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Welsh Clog](../src/folk/welsh_clog.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Wenn Der Weiße Flieder Wieder Blüht](../src/openbook/w/wenn_der_wei_e_flieder_wieder_bluht.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Were You There](../src/gospel/were_you_there.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [West Fork Gals](../src/folk/west_fork_gals.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [West Mabou](../src/folk/west_mabou.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [West's](../src/folk/wests.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Westering Home](../src/folk/westering_home.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Western Country](../src/folk/western_country.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Wexford Carol](../src/christmas/wexford_carol.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [What A Day For A Daydream](../src/rockbook/lovin_spoonful/what_a_day_for_a_daydream.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [What A Friend We Have In Jesus](../src/gospel/what_a_friend_we_have_in_jesus.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [What A Girl Wants](../src/pop/what_a_girl_wants.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [What A Little Moonlight Can Do](../src/openbook/w/what_a_little_moonlight_can_do.ly.tera) | Initial 328 | M, S, B | Spacing: 10, 58; Notice |
| [What A Merry Christmas This Could Be](../src/christmas/what_a_merry_christmas_this_could_be.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 3, "To Coda" at 15, "D.S. al Coda" at 36, coda at 37; Endings: backward repeat assumed at 33, empty final ending after 34 |
| [What Am I Here For](../src/openbook/w/what_am_i_here_for.ly.tera) | Initial 328 | M, S, B | - |
| [What Are You Doing New Year's Eve?](../src/openbook/w/what_are_you_doing_new_years_eve.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 24, 32; Notice; Index |
| [What Are You Doing the Rest of Your Life?](../src/openbook/w/what_are_you_doing_the_rest_of_your_life.ly.tera) | Initial 328 | M, S, B | Spacing: 43 |
| [What Can I Say After I Say I'm Sorry](../src/openbook/w/what_can_i_say_after_i_say_im_sorry.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 16; Notice; Index; Endings: 31 |
| [What Child Is This](../src/christmas/what_child_is_this.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 2 |
| [What did I have that I dont have?](../src/openbook/w/what_did_i_have_that_i_dont_have.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 23; Notice; Page; Route: to coda at 5, D.C. at 24, coda at 25 |
| [What Difference Does It Make?](../src/rockbook/smiths/what_difference_does_it_make.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 7, 11, 12, 16, 21, 34, 46, 50, 65, 81, 90, 93 |
| [What Do You Do With The Mad That You Feel?](../src/pop/what_do_you_do_with_the_mad_that_you_feel.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [What Do You Want To Make Those Eyes At Me For?](../src/openbook/w/what_do_you_want_to_make_those_eyes_at_me_for.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [What Have They Done To My Song, Ma?](../src/pop/what_have_they_done_to_my_song_ma.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [What I Did For Love](../src/openbook/w/what_i_did_for_love.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [What If](../src/rockbook/coldplay/what_if.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 13, 28; Route: coda at 38, coda at 45 |
| [What is There to Say](../src/openbook/w/what_is_there_to_say.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [What Is This Thing Called Love?](../src/openbook/w/what_is_this_thing_called_love.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 12 |
| [What More Can I Say?](../src/openbook/w/what_more_can_i_say.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [What Now, My Love?](../src/openbook/w/what_now_my_love.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 20 |
| [What Pain I've Endured Since Last Year](../src/folk/what_pain_ive_endured_since_last_year.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [What Sins Are You Talking About](../src/gospel/what_sins_are_you_talking_about.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 16, 17, 32, 33, 50, 68, 69, 84, 85, 102 |
| [What Sweeter Music](../src/classical/what_sweeter_music.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [What the Devil](../src/folk/what_the_devil.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [What The World Needs Now Is Love](../src/openbook/w/what_the_world_needs_now_is_love.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [What Will I Tell My Heart](../src/openbook/w/what_will_i_tell_my_heart.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [What'll I Do?](../src/openbook/w/whatll_i_do.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [What's Going On In Brazil](../src/pop/whats_going_on_in_brazil.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [What's New Pussycat?](../src/pop/whats_new_pussycat.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 34, "D.C. al Coda" at 38, coda at 39 |
| [What's The Use Of Wonderin'](../src/openbook/w/whats_the_use_of_wonderin.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 4, 9, 14, 19, 28, 37, 39; Notice; Index; Endings: forward repeat assumed at 1 |
| [Whatever Lola Wants](../src/openbook/w/whatever_lola_wants.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Whatsoever You Do](../src/gospel/whatsoever_you_do.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Wheatley Processional](../src/folk/wheatley_processional.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Wheels](../src/pop/wheels.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [When A Child Is Born](../src/christmas/when_a_child_is_born.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [When a Man Loves a Woman](../src/openbook/w/when_a_man_loves_a_woman.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 2, 10, 13, 27, 32, 40, 46, 53, 61 |
| [When Christmas Comes To Town](../src/christmas/when_christmas_comes_to_town.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [When Day Is Done](../src/openbook/w/when_day_is_done.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [When Daylight Shines](../src/folk/when_daylight_shines.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [When Did I Fall In Love](../src/openbook/w/when_did_i_fall_in_love.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [When He Was On The Cross](../src/gospel/when_he_was_on_the_cross.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Ties: 7, 16, 17, 24, 26, 29, 30, 32, 34, 37, 40, 49, 50, 57, 59, 62, 63, 65, 67, 70 |
| [When I Dream Of Old Erin](../src/openbook/w/when_i_dream_of_old_erin.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [When I Grow Too Old To Dream](../src/openbook/w/when_i_grow_too_old_to_dream.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [When I Leave The World Behind](../src/openbook/w/when_i_leave_the_world_behind.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [When I Look In Your Eyes](../src/openbook/w/when_i_look_in_your_eyes.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 8, 15, 23 |
| [When I Look Into Your Holiness](../src/gospel/when_i_look_into_your_holiness.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 7, 15, 19, 22, 24, 28, 30, 32, 42, 50, 54, 57, 59, 63, 65, 67 |
| [When I Lost You](../src/openbook/w/when_i_lost_you.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [When I Survey The Wondrous Cross](../src/gospel/when_i_survey_the_wondrous_cross.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [When I Take My Sugar To Tea](../src/openbook/w/when_i_take_my_sugar_to_tea.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [When I Was Young](../src/openbook/w/when_i_was_young.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 26, 30, 32; Notice; Index |
| [When I'm Cleaning Windows](../src/folk/when_im_cleaning_windows.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [When I'm Sixty-Four](../src/rockbook/beatles/when_im_sixty_four.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 39 |
| [When Irish Eyes Are Smiling](../src/openbook/w/when_irish_eyes_are_smiling.ly.tera) | Initial 328 | M, S, B | - |
| [When It's Sleepy Time Down South](../src/openbook/w/when_its_sleepy_time_down_south.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [When Joanna Loved Me](../src/openbook/w/when_joanna_loved_me.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: empty final ending after 45, 43 |
| [When Johnny Comes Marching Home Again](../src/folk/when_johnny_comes_marching_home_again.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [When lights are low](../src/openbook/w/when_lights_are_low.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [When My Wahine Does The Poi](../src/folk/when_my_wahine_does_the_poi.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [When October Goes](../src/openbook/w/when_october_goes.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [When Santa Claus Gets Your Letter](../src/christmas/when_santa_claus_gets_your_letter.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 33; Notice; Index; Endings: empty final ending after 33 |
| [When Sick Is It Tea That You Want?](../src/folk/when_sick_is_it_tea_that_you_want.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [When Sunny Gets Blue](../src/openbook/w/when_sunny_gets_blue.ly.tera) | Initial 328 | M, S, B | Spacing: 5, 9, 13, 17, 29, 33, 34; Notice |
| [When The Girl In Your Arms](../src/openbook/w/when_the_girl_in_your_arms.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [When The Lights Go On Again](../src/openbook/w/when_the_lights_go_on_again.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 10, 13 |
| [When The Rain Tumbles Down In July](../src/country/when_the_rain_tumbles_down_in_july.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 54; Notice; Index |
| [When The Red Red Robin](../src/openbook/w/when_the_red_red_robin.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [When the Saints Go Marching In](../src/openbook/w/when_the_saints_go_marching_in.ly.tera) | Initial 328 | M, S, B | - |
| [When The Stars Were Brightly Shining](../src/classical/when_the_stars_were_brightly_shining.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [When The Sun Comes Out](../src/openbook/w/when_the_sun_comes_out.ly.tera) | Initial 328 | M, S, B | Spacing: 36; Notice |
| [When The Sun Says Goodnight To The Mountain](../src/country/when_the_sun_says_goodnight_to_the_mountain.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [When The Swallows Come Back To Capistrano](../src/openbook/w/when_the_swallows_come_back_to_capistrano.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [When the Wind Was Green](../src/openbook/w/when_the_wind_was_green.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [When the World Was Young](../src/openbook/w/when_the_world_was_young.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 34, 36; Notice; Page |
| [When They Sound The Last All Clear](../src/openbook/w/when_they_sound_the_last_all_clear.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [When Will I Be Loved](../src/rockbook/everly_brothers/when_will_i_be_loved.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [When You And I Were Young, Maggie](../src/folk/when_you_and_i_were_young_maggie.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [When You Come To The End Of The Day](../src/openbook/w/when_you_come_to_the_end_of_the_day.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [When You Were Sweet Sixteen](../src/openbook/w/when_you_were_sweet_sixteen.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [When You Were Young](../src/rockbook/killers/when_you_were_young.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 26; Endings: forward repeat assumed at 17 |
| [When You Wore a Tulip](../src/openbook/w/when_you_wore_a_tulip.ly.tera) | Initial 328 | M, S, B | - |
| [When You're Gone](../src/pop/when_youre_gone.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [When You're Smiling](../src/openbook/w/when_youre_smiling.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 32; Notice; Page |
| [When Your Hair Has Turned To Silver](../src/openbook/w/when_your_hair_has_turned_to_silver.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [When Your Old Wedding Ring Was New](../src/openbook/w/when_your_old_wedding_ring_was_new.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, 32 |
| [Where (Tchaikovsky's 6th Symphony)](../src/classical/where_tchaikovskys_6th_symphony.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Where Are You?](../src/openbook/w/where_are_you.ly.tera) | Initial 328 | M, S, B | - |
| [Where Do You Start](../src/openbook/w/where_do_you_start.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Where Have All The Flowers Gone?](../src/folk/where_have_all_the_flowers_gone.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Where Is The Cat?](../src/folk/where_is_the_cat.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Where is Your Heart](../src/openbook/w/where_is_your_heart.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Where Lilies Bloom](../src/folk/where_lilies_bloom.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Where Love Has Gone](../src/openbook/w/where_love_has_gone.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Where the Blue of the Night](../src/openbook/w/where_the_blue_of_the_night.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Where the Boys Are](../src/pop/where_the_boys_are.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Where The Dog Sits On The Tucker Box](../src/country/where_the_dog_sits_on_the_tucker_box.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Where The River Shannon Flows](../src/openbook/w/where_the_river_shannon_flows.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; Route: "Fine" at 17 |
| [Where Will The Dimple Be?](../src/pop/where_will_the_dimple_be.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: segno at 1, "Fine" at 14, segno at 34, "D.S. al Fine" at 34; Endings: forward repeat assumed at 1, backward repeat assumed at 13 |
| [Where's That Rainbow](../src/openbook/w/wheres_that_rainbow.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [While My Guitar Gently Weeps (Transcribed from Beatles Record)](../src/rockbook/beatles/while_my_guitar_gently_weeps_transcribed_from_beatles_record.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [While Shepherds Watched Their Flocks By Night](../src/christmas/while_shepherds_watched_their_flocks_by_night.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [While Strolling Through The Park](../src/folk/while_strolling_through_the_park.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Whinshields](../src/folk/whinshields.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Whiskey Before Breakfast](../src/folk/whiskey_before_breakfast.ly.tera) | Batch 22 (400) | M, S, B, E | - |
| [Whiskey on a Sunday](../src/folk/whiskey_on_a_sunday.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Whispering](../src/openbook/w/whispering.ly.tera) | Initial 328 | M, S, B | - |
| [Whispering Grass](../src/openbook/w/whispering_grass.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Whispering Hope](../src/gospel/whispering_hope.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Whistle Down The Wind](../src/openbook/w/whistle_down_the_wind.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Whistle While You Work](../src/openbook/w/whistle_while_you_work.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Whistling Rufus](../src/openbook/w/whistling_rufus.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 23; Notice; Index; Route: "Fine" at 16, "D.C. al Fine" at 53 |
| [White Christmas](../src/christmas/white_christmas.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 31, 33; Notice; Page |
| [White Heather Jig](../src/folk/white_heather_jig.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [White Rose Of Athens](../src/pop/white_rose_of_athens.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [White Silver Sands](../src/pop/white_silver_sands.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [White Wedding](../src/rockbook/billy_idol/white_wedding.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Whitefish In The Rapids](../src/folk/whitefish_in_the_rapids.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Who Am I](../src/gospel/who_am_i.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 5 |
| [Who Are We To Say](../src/openbook/w/who_are_we_to_say.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 6, coda at 7, "D.C. al Coda" at 31, "Coda" at 33 |
| [Who Cares](../src/openbook/w/who_cares.ly.tera) | Initial 328 | M, S, B | - |
| [Who Do You Think You Are](../src/pop/who_do_you_think_you_are.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 5, 9, 13, 21 |
| [Who Threw The Overalls In Mistress Murphy's Chowder](../src/openbook/w/who_threw_the_overalls_in_mistress_murphys_chowder.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Who Were You With Last Night?](../src/openbook/w/who_were_you_with_last_night.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Who Wouldn't Love You](../src/openbook/w/who_wouldnt_love_you.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Who's Afraid Of The Big Bad Wolf?](../src/openbook/w/whos_afraid_of_the_big_bad_wolf.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 16, "D.C. al Fine" at 54; Endings: forward repeat assumed at 1 |
| [Who's Sorry Now](../src/openbook/w/whos_sorry_now.ly.tera) | Initial 328 | M, S, B | - |
| [Who's Taking You Home Tonight](../src/openbook/w/whos_taking_you_home_tonight.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Whole Lot-ta Shakin' Goin' On](../src/rockbook/jerry_lee_lewis/whole_lot_ta_shakin_goin_on.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 16 |
| [Why Can't You Behave](../src/openbook/w/why_cant_you_behave.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 12, 28, 44; Notice; Index; Endings: 47 |
| [Why Do Fools Fall In Love](../src/pop/why_do_fools_fall_in_love.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 13; Notice; Index; Route: "Fine" at 16, "D.C. al Fine" at 32 |
| [Why Don't You Believe Me?](../src/pop/why_dont_you_believe_me.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Why Don't You Do Right](../src/openbook/w/why_dont_you_do_right.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Why Should I Cry Over You?](../src/openbook/w/why_should_i_cry_over_you.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 4, 8, 12, 31; Notice; Index |
| [Why Shouldn't I?](../src/openbook/w/why_shouldnt_i.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Why Try To Change Me Now](../src/openbook/w/why_try_to_change_me_now.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Why Was I Born](../src/openbook/w/why_was_i_born.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 6, 15, 22; Notice; Page |
| [Wi' A Hundred Pipers](../src/folk/wi_a_hundred_pipers.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Wichita Lineman](../src/country/wichita_lineman.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Wideford Hill](../src/folk/wideford_hill.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Wien Bleibt Wien](../src/folk/wien_bleibt_wien.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 38, "D.S. al Fine" at 72; Endings: repeat end assumed at 72 |
| [Wild Is The Wind](../src/openbook/w/wild_is_the_wind.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 16, 20, 28; Notice; Index |
| [Wild Mountain Thyme](../src/folk/wild_mountain_thyme.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 2, 6, 8, 11, 15, 17, 18, 19; Notice; Index |
| [Wild Rose Of The Mountain](../src/folk/wild_rose_of_the_mountain.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Wild World](../src/pop/wild_world.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 11, segno at 19 |
| [Wilhelmus Van Nassouwe](../src/folk/wilhelmus_van_nassouwe.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index; No chords |
| [Will You Come Home With Me?](../src/folk/will_you_come_home_with_me.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Will You Remember (Sweetheart)](../src/openbook/w/will_you_remember_sweetheart.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Will You Still Love Me Tomorrow](../src/pop/will_you_still_love_me_tomorrow.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Willaford](../src/folk/willaford.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [William and Nancy](../src/folk/william_and_nancy.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 10, 11, 22; Endings: forward repeat assumed at 2, forward repeat assumed at 6, forward repeat assumed at 15 |
| [William Tell Overture](../src/classical/william_tell_overture.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 13, 14, 15, 19, 20, 21; Notice; Index; Route: segno at 65, "To Coda" at 95, coda at 97, "D.S. al Coda" at 112, coda at 113; Endings: forward repeat assumed at 1 |
| [Willie Clancy's](../src/folk/willie_clancys.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Willie's Auld Trews](../src/folk/willies_auld_trews.ly.tera) | Batch 26 (400) | M, S, B, E | - |
| [Willkommen](../src/openbook/w/willkommen.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Willy's Single](../src/folk/willys_single.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Wiltshire Six Hand Reel](../src/folk/wiltshire_six_hand_reel.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 15, 16; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Wiltshire Tempest](../src/folk/wiltshire_tempest.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Winchester Cathedral](../src/pop/winchester_cathedral.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Wind On The Lake](../src/folk/wind_on_the_lake.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Windy Bill](../src/country/windy_bill.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Wings Of A Dove](../src/country/wings_of_a_dove.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Winhams](../src/folk/winhams.ly.tera) | Batch 22 (400) | M, S, B, E | Spacing: 5, 6; Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Wink And She'll Follow You](../src/folk/wink_and_shell_follow_you.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Winnie Hayes'](../src/folk/winnie_hayes.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Winnie The Pooh](../src/openbook/w/winnie_the_pooh.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: coda at 9, "D.C. al Coda" at 32, coda at 33 |
| [Winster Galop](../src/folk/winster_galop.ly.tera) | Batch 22 (400) | M, S, B, E | Endings: forward repeat assumed at 2, forward repeat assumed at 10 |
| [Winster Processional](../src/folk/winster_processional.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Winter Draws On](../src/openbook/w/winter_draws_on.ly.tera) | Batch 18 (400) | M, S, B, E | Spacing: 49; Notice; Index |
| [Winter Weather](../src/openbook/w/winter_weather.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 3, 4, 7, 8, 9, 11, 12, 14, 15, 16; Notice; Index |
| [Winter Wonderland](../src/openbook/w/winter_wonderland.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Wir Hatten Eine Gute Zeit](../src/pop/wir_hatten_eine_gute_zeit.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Wish Me Luck As You Wave Me Goodbye](../src/folk/wish_me_luck_as_you_wave_me_goodbye.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Wish You Were Here](../src/openbook/w/wish_you_were_here.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 16; Notice; Page |
| [Wishing](../src/openbook/w/wishing.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Wishing You Were Somehow Here Again](../src/openbook/w/wishing_you_were_somehow_here_again.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Witchy Woman](../src/rockbook/eagles/witchy_woman.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [With A Little Help From My Friends](../src/rockbook/beatles/with_a_little_help_from_my_friends.ly.tera) | Batch 19 (400) | M, S, B, E | Spacing: 23; Notice; Index; Ties: 16, 20; Route: "To Coda" at 13, "D.C." at 23; Endings: forward repeat assumed at 1 |
| [With a Song in My Heart](../src/openbook/w/with_a_song_in_my_heart.ly.tera) | Initial 328 | M, S, B | Spacing: 15, 16, 26, 31 |
| [With Cat-Like Tread](../src/openbook/w/with_cat_like_tread.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 28; Notice; Index; Route: coda at 8, "To Coda" at 8, "D.C. al Coda" at 26, "CODA" at 27; Endings: 21 |
| [With Every Breath I Take](../src/openbook/w/with_every_breath_i_take.ly.tera) | Initial 328 | M, S, B | Notice |
| [With Or Without You](../src/rockbook/u2/with_or_without_you.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 64 |
| [With The Wind And The Rain In Your Hair](../src/openbook/w/with_the_wind_and_the_rain_in_your_hair.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [With These Hands](../src/openbook/w/with_these_hands.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [With You I'm Born Again](../src/pop/with_you_im_born_again.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Within A Mile Of Clonbur](../src/folk/within_a_mile_of_clonbur.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Within A Mile Of Dublin](../src/folk/within_a_mile_of_dublin.ly.tera) | Batch 22 (400) | M, S, B, E | No chords |
| [Without a Song](../src/openbook/w/without_a_song.ly.tera) | Initial 328 | M, S, B | Spacing: 16, 21 |
| [Without Him](../src/gospel/without_him.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 30, 33, 63, 66, 96, 99 |
| [Without You](../src/rockbook/badfinger/without_you.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 11; Endings: malformed repeat/ending markup flattened |
| [Wives And Lovers](../src/openbook/w/wives_and_lovers.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Wo Menschen Sich Vergessen](../src/gospel/wo_menschen_sich_vergessen.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Wolverton Mountain](../src/country/wolverton_mountain.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; Ties: 2 |
| [Woman](../src/rockbook/john_lennon/woman.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Women Of The Sidhe](../src/folk/women_of_the_sidhe.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Won't You Be My Neighbor?](../src/pop/wont_you_be_my_neighbor.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 15; Notice; Index; Endings: forward repeat assumed at 1 |
| [Wonderful](../src/gospel/wonderful.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 9 |
| [Wonderful Copenhagen](../src/openbook/w/wonderful_copenhagen.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Wonderful Land](../src/rockbook/shadows/wonderful_land.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Wonderful One](../src/openbook/w/wonderful_one.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Wonderful Peace](../src/gospel/wonderful_peace.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index; Ties: 1 |
| [Wonderful Tonight](../src/rockbook/eric_clapton/wonderful_tonight.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 5, "To Coda" at 18, "D.S. al Coda" at 36, coda at 37 |
| [Wonderful Woman](../src/rockbook/smiths/wonderful_woman.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 12; Endings: forward repeat assumed at 25 |
| [Wonderful! Wonderful!](../src/openbook/w/wonderful_wonderful.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 40, 41; Notice; Index |
| [Wonderland By Night](../src/pop/wonderland_by_night.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [Wonderwall](../src/rockbook/oasis/wonderwall.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Woodcock Hill](../src/folk/woodcock_hill.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Wooden Heart](../src/rockbook/elvis_presley/wooden_heart.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [Woodland Revels](../src/folk/woodland_revels.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Woody 'n' You](../src/openbook/w/woody_n_you.ly.tera) | Initial 328 | M, S, B | - |
| [Words](../src/openbook/w/words.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Workshop Jig](../src/folk/workshop_jig.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [World In Our Hands](../src/pop/world_in_our_hands.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Would The Minister Not Dance?](../src/folk/would_the_minister_not_dance.ly.tera) | Batch 25 (400) | M, S, B, E | No chords |
| [Would You](../src/openbook/w/would_you.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Wouldn't It Be Nice](../src/rockbook/beach_boys/wouldnt_it_be_nice.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Wrestle Me](../src/rockbook/colbert/wrestle_me.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [Written on the Wind](../src/openbook/w/written_on_the_wind.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Wunderbar](../src/openbook/w/wunderbar.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Y Derwydd](../src/folk/y_derwydd.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Y Viva Espana](../src/folk/y_viva_espana.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index |
| [Y.M.C.A.](../src/pop/y_m_c_a.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [Yakety Sax](../src/pop/yakety_sax.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 16, "D.C. al Fine" at 32 |
| [Yankee Doodle](../src/folk/yankee_doodle.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Ye Banks and Braes](../src/folk/ye_banks_and_braes.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [Ye Jacobites](../src/folk/ye_jacobites.ly.tera) | Batch 26 (400) | M, S, B, E | Ties: 5, 6, 7, 8; No chords |
| [Yellow](../src/rockbook/coldplay/yellow.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 85; Notice; Index |
| [Yellow Bird](../src/openbook/y/yellow_bird.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Yellow Days](../src/openbook/y/yellow_days.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Yellow Submarine](../src/rockbook/beatles/yellow_submarine.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 30 |
| [Yes or No](../src/openbook/y/yes_or_no.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 2, coda at 13, coda at 34 |
| [Yes Sir, That's My Baby](../src/openbook/y/yes_sir_thats_my_baby.ly.tera) | Initial 328 | M, S, B | - |
| [Yes We Have No Bananas](../src/openbook/y/yes_we_have_no_bananas.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Yester-Me, Yester-You, Yesterday](../src/pop/yester_me_yester_you_yesterday.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Yesterday](../src/openbook/y/yesterday.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Yesterday Once More](../src/pop/yesterday_once_more.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Endings: 33; Ties: 34 |
| [Yesterday When I Was Young](../src/pop/yesterday_when_i_was_young.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 2, coda at 16, "D.S. al Coda" at 33, coda at 34 |
| [Yesterday's Roses](../src/country/yesterdays_roses.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [Yesterday's Songs](../src/pop/yesterdays_songs.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 5; Notice; Index; Endings: forward repeat assumed at 1 |
| [You](../src/openbook/y/you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 7, 15, 16, 41; Notice; Page |
| [You Always Hurt The One You Love](../src/openbook/y/you_always_hurt_the_one_you_love.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [You And I (We Can Conquer The World)](../src/pop/you_and_i_we_can_conquer_the_world.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 8, 9, 17; Notice; Index |
| [You And Me](../src/rockbook/lifehouse/you_and_me.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index |
| [You and Me Against the World](../src/pop/you_and_me_against_the_world.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "Coda" at 46 |
| [You And The Night And The Music](../src/openbook/y/you_and_the_night_and_the_music.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 12, 21, 25, 29; Notice; Page |
| [You Are Beautiful](../src/openbook/y/you_are_beautiful.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 24, 32, 36; Notice; Page |
| [You Are My Destiny](../src/pop/you_are_my_destiny.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 41; Notice; Index |
| [You Are My Heart's Delight](../src/openbook/y/you_are_my_hearts_delight.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Route: segno at 4, "To Coda" at 17, coda at 18, "D.S. al Coda" at 38, "CODA" at 39 |
| [You Are My Lucky Star](../src/openbook/y/you_are_my_lucky_star.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [You Are My Sunshine](../src/openbook/y/you_are_my_sunshine.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [You Are Not Alone](../src/pop/you_are_not_alone.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 47, 49; Notice; Index; Endings: malformed repeat/ending markup flattened |
| [You Are So Beautiful](../src/openbook/y/you_are_so_beautiful.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [You are the sunshine of my life](../src/openbook/y/you_are_the_sunshine_of_my_life.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [You Are Too Beautiful](../src/openbook/y/you_are_too_beautiful.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 8, 12, 15, 16, 24, 28, 31, 32 |
| [You Belong To Me](../src/openbook/y/you_belong_to_me.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 21; Notice; Index; Ties: 10 |
| [You Belong With Me](../src/pop/you_belong_with_me.ly.tera) | Batch 14 (200) | M, S, B, E | Spacing: 10, 82; Notice; Index |
| [You Brought A New Kind Of Love To Me](../src/openbook/y/you_brought_a_new_kind_of_love_to_me.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 16, 34; Notice; Page |
| [You Call Everybody Darling](../src/pop/you_call_everybody_darling.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 4, 6, 39, 40, 41; Notice; Index |
| [You Can Depend On Me](../src/openbook/y/you_can_depend_on_me.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 16; Notice; Page |
| [You Can't Be True Dear](../src/openbook/y/you_cant_be_true_dear.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [You Can't Roller Skate In A Buffalo Herd](../src/country/you_cant_roller_skate_in_a_buffalo_herd.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [You Cheated](../src/pop/you_cheated.ly.tera) | Batch 16 (200) | M, S, B, E | Spacing: 42; Notice; Index |
| [You Do Something to Me](../src/openbook/y/you_do_something_to_me.ly.tera) | Initial 328 | M, S, B | Spacing: 17, 31, 32 |
| [You Don't Bring Me Flowers](../src/pop/you_dont_bring_me_flowers.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [You Don't Have To Say You Love Me](../src/pop/you_dont_have_to_say_you_love_me.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 33, 34, 35, 36, 44; Notice; Index |
| [You Don't Know](../src/pop/you_dont_know.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 73; Route: segno at 48, coda at 50, segno at 83, coda at 83 |
| [You Don't Know Me](../src/openbook/y/you_dont_know_me.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [You Don't Own Me](../src/pop/you_dont_own_me.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Ties: 60, 110 |
| [You Got It](../src/pop/you_got_it.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 42, 43 |
| [You Gotta Be A Football Hero](../src/openbook/y/you_gotta_be_a_football_hero.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 24; Notice; Index |
| [You Hit The Spot](../src/openbook/y/you_hit_the_spot.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [You Keep Coming Back Like A Song](../src/openbook/y/you_keep_coming_back_like_a_song.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [You Know I'm No Good](../src/pop/you_know_im_no_good.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 9, 18, 20, 42, 44, 46, 48, 57, 63, 66, 68 |
| [You Know When](../src/openbook/y/you_know_when.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 4, 16, 20, 24, 26, 28, 31; Notice; Index |
| [You Leave Me Breathless](../src/openbook/y/you_leave_me_breathless.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [You Light Up My Life](../src/openbook/y/you_light_up_my_life.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [You Look Good To Me](../src/openbook/y/you_look_good_to_me.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 14, 15; Notice; Index |
| [You Make Me Feel Brand New](../src/openbook/y/you_make_me_feel_brand_new.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [You Make Me Feel So Young](../src/openbook/y/you_make_me_feel_so_young.ly.tera) | Initial 328 | M, S, B | Spacing: 2, 10, 20, 31, 33 |
| [You Must Believe In Spring](../src/openbook/y/you_must_believe_in_spring.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 16 |
| [You Must Have Been A Beautiful Baby](../src/openbook/y/you_must_have_been_a_beautiful_baby.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 13; Notice; Page |
| [You Need Hands](../src/openbook/y/you_need_hands.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 32 |
| [You Needed Me](../src/pop/you_needed_me.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "D.S.alCoda" at 38, "Coda" at 39 |
| [You Never Say Yes, You Never Say No](../src/openbook/y/you_never_say_yes_you_never_say_no.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [You Only Live Twice](../src/openbook/y/you_only_live_twice.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 31; Notice; Index |
| [You Oughta Be In Pictures](../src/openbook/y/you_oughta_be_in_pictures.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [You Raise Me Up](../src/pop/you_raise_me_up.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [You Rogue You Dar'n't Meddle Me](../src/folk/you_rogue_you_darnt_meddle_me.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [You Say You Care](../src/openbook/y/you_say_you_care.ly.tera) | Initial 328 | M, S, B | Notice |
| [You Send Me](../src/pop/you_send_me.ly.tera) | Batch 15 (200) | M, S, B, E | Notice; Index; Ties: 2, 4, 6, 9, 14, 19, 22, 23 |
| [You Should Get Out More](../src/pop/you_should_get_out_more.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1, backward repeat assumed at 40 |
| [You Smile](../src/pop/you_smile.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Ties: 31 |
| [You Stepped Out Of A Dream](../src/openbook/y/you_stepped_out_of_a_dream.ly.tera) | Initial 328 | M, S, B | - |
| [You Tell Me Your Dream](../src/openbook/y/you_tell_me_your_dream.ly.tera) | Batch 12 (300) | M, S, B, E | Spacing: 7, 63, 65; Notice; Index |
| [You Took Advantage Of Me](../src/openbook/y/you_took_advantage_of_me.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 24, 32 |
| [You Were Meant For Me](../src/openbook/y/you_were_meant_for_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [You Were Only Fooling](../src/openbook/y/you_were_only_fooling.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [You Will Never Grow Old](../src/pop/you_will_never_grow_old.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index; Endings: 47 |
| [You Will Return To Vienna](../src/openbook/y/you_will_return_to_vienna.ly.tera) | Batch 17 (400) | M, S, B, E | Notice; Index |
| [You Win Again](../src/country/you_win_again.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Ties: 10 |
| [You Won't Find Another Fool Like Me](../src/pop/you_wont_find_another_fool_like_me.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 20, "To Coda" at 34, "D.S. al Coda" at 75, "Coda" at 76 |
| [You Won't See Me](../src/rockbook/beatles/you_wont_see_me.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "D.C. al Coda" at 28, coda at 29; Ties: 27 |
| [You'd Be Surprised](../src/openbook/y/youd_be_surprised.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [You'd Better Love Me](../src/openbook/y/youd_better_love_me.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 16, 21, 24; Notice; Page |
| [You'll Never Get To Heaven](../src/pop/youll_never_get_to_heaven.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [You'll Never Know](../src/openbook/y/youll_never_know.ly.tera) | Initial 328 | M, S, B | - |
| [You're A Grand Old Flag](../src/openbook/y/youre_a_grand_old_flag.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 1, 2, 3, 5, 6, 7, 9, 10, 12, 13, 18, 19, 21, 25, 26, 28, 33; Notice; Index; Endings: 32 |
| [You're A Hit](../src/pop/youre_a_hit.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [You're All I Want For Christmas](../src/christmas/youre_all_i_want_for_christmas.ly.tera) | Batch 11 (200) | M, S, B, E | Spacing: 7, 42; Notice; Index |
| [You're Breaking My Heart](../src/pop/youre_breaking_my_heart.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [You're Driving Me Crazy](../src/openbook/y/youre_driving_me_crazy.ly.tera) | Initial 328 | M, S, B | Spacing: 31, 33 |
| [You're Getting To Be A Habit With Me](../src/openbook/y/youre_getting_to_be_a_habit_with_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [You're Gonna Hear From Me](../src/openbook/y/youre_gonna_hear_from_me.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [You're Gonna Need Someone By Your Side](../src/rockbook/morrissey/youre_gonna_need_someone_by_your_side.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Ties: 8, 23 |
| [You're Just In Love](../src/openbook/y/youre_just_in_love.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [You're Laughing At Me](../src/openbook/y/youre_laughing_at_me.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [You're Looking At Me](../src/openbook/y/youre_looking_at_me.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: coda at 6, "D.C. al Coda" at 18, coda at 19; Endings: forward repeat assumed at 1 |
| [You're My Thrill](../src/openbook/y/youre_my_thrill.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [You're My World](../src/pop/youre_my_world.ly.tera) | Batch 14 (200) | M, S, B, E | Notice; Index; Endings: 25 |
| [You're Nobody 'Til Somebody Loves You](../src/openbook/y/youre_nobody_til_somebody_loves_you.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 20, 27, 35, 37; Notice; Index; Endings: 35 |
| [You're Sensational](../src/openbook/y/youre_sensational.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [You're Sixteen](../src/pop/youre_sixteen.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [You're So Vain](../src/rockbook/carly_simon/youre_so_vain.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: malformed repeat/ending markup flattened |
| [You're The Devil In Disguise](../src/rockbook/elvis_presley/youre_the_devil_in_disguise.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: "To Coda" at 13, "D.S. al Coda" at 21, coda at 22 |
| [You're The One That I Want](../src/pop/youre_the_one_that_i_want.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 36, "D.S." at 52 |
| [You're The Only Star In My Blue Heaven](../src/country/youre_the_only_star_in_my_blue_heaven.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index |
| [You're The Reason I'm Living](../src/pop/youre_the_reason_im_living.ly.tera) | Batch 15 (200) | M, S, B, E | Spacing: 40; Notice; Index |
| [You're The Top](../src/openbook/y/youre_the_top.ly.tera) | Initial 328 | M, S, B | Spacing: 16, 32, 34 |
| [You've Got a Friend](../src/pop/youve_got_a_friend.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 37; Notice; Index |
| [You've Got A Friend In Me](../src/pop/youve_got_a_friend_in_me.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 17; Notice; Index |
| [You've Got To Have Heart](../src/openbook/y/youve_got_to_have_heart.ly.tera) | Batch 13 (100) | M, S, B, E | Notice; Index |
| [You've Lost That Lovin' Feeling](../src/pop/youve_lost_that_lovin_feeling.ly.tera) | Batch 10 (504) | M, S, B, E | Spacing: 44, 45, 49; Notice; Index |
| [You, My Love](../src/openbook/y/you_my_love.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 30, 31; Notice; Index; Endings: 31 |
| [Youghal Harbour](../src/folk/youghal_harbour.ly.tera) | Batch 26 (400) | M, S, B, E | No chords |
| [Young Girl](../src/pop/young_girl.ly.tera) | Batch 20 (400) | M, S, B, E | Spacing: 26; Notice; Index; Endings: malformed repeat/ending markup flattened |
| [Young Jane](../src/folk/young_jane.ly.tera) | Batch 21 (400) | M, S, B, E | - |
| [Young Tom Ennis](../src/folk/young_tom_ennis.ly.tera) | Batch 23 (400) | M, S, B, E | No chords |
| [Your Cheatin' Heart](../src/openbook/y/your_cheatin_heart.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Your Eyes Have Told Me So](../src/openbook/y/your_eyes_have_told_me_so.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Your Song](../src/rockbook/elton_john/your_song.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: segno at 3, coda at 17, "Last time to Coda" at 17, "D.S. al Coda with repeat" at 22, "Coda" at 23 |
| [Yours](../src/openbook/y/yours.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Yours Is My Heart Alone](../src/openbook/y/yours_is_my_heart_alone.ly.tera) | Initial 328 | M, S, B | Spacing: 7; Notice |
| [Yue Liang Dai Biao Wo De Xin](../src/folk/yue_liang_dai_biao_wo_de_xin.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index |
| [Zachtjes Gaan De Paardenvoetjes](../src/christmas/zachtjes_gaan_de_paardenvoetjes.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Zeak Waltz](../src/folk/zeak_waltz.ly.tera) | Batch 21 (400) | M, S, B, E | Endings: forward repeat assumed at 2 |
| [Zeemeerminnen](../src/pop/zeemeerminnen.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; No chords |
| [Zehn Kleine Jagermeister](../src/rockbook/die_toten_hosen/zehn_kleine_jagermeister.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Zie Ginds Komt De Stoomboot](../src/christmas/zie_ginds_komt_de_stoomboot.ly.tera) | Batch 12 (300) | M, S, B, E | Notice; Index |
| [Zie Ik De Lichtjes Van De Schelde](../src/folk/zie_ik_de_lichtjes_van_de_schelde.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Zing! Went The Strings Of My Heart](../src/openbook/z/zing_went_the_strings_of_my_heart.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 7, 8, 15, 16, 18; Notice; Index; Route: "Fine" at 19, "D.C. al Fine" at 27 |
| [Zip-A-Dee-Doo-Dah](../src/openbook/z/zip_a_dee_doo_dah.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Zombie](../src/rockbook/cranberries/zombie.ly.tera) | Batch 10 (504) | M, S, B, E | Notice; Index; Route: segno at 5, "D.S. al coda" at 28, coda at 29, coda at 37; Endings: forward repeat assumed at 1 |
| [Zsebkendőm Négy Sarka](../src/folk/zsebkendom_negy_sarka.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 12 |
| [Zwei Kleine Italiener](../src/pop/zwei_kleine_italiener.ly.tera) | Batch 16 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 47, coda at 53 |
| [Zöld Az Erdő, Zöld A Petrezselyem](../src/folk/zold_az_erdo_zold_a_petrezselyem.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Zöldre van a rácsos kapu festve](../src/folk/zoldre_van_a_racsos_kapu_festve.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 3, "D.C. al Fine" at 6 |
| [Zörög Az Akácfalevél](../src/folk/zorog_az_akacfalevel.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index |
| [Zúg az erdő, zúg a mező](../src/folk/zug_az_erdo_zug_a_mezo.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [À La Claire Fontaine](../src/folk/a_la_claire_fontaine.ly.tera) | Batch 11 (200) | M, S, B, E | Notice; Index |
| [À La Pêche Aux Moules](../src/folk/a_la_peche_aux_moules.ly.tera) | Batch 17 (400) | M, S, B, E | Spacing: 2, 3; Notice; Index; Route: segno at 5, "To Coda" at 16, "D.S. al Coda" at 24, coda at 25 |
| [À Vos Souhaits](../src/pop/a_vos_souhaits.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Áldalak, Jó Uram](../src/gospel/aldalak_jo_uram.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Áldásoddal Megyünk](../src/gospel/aldasoddal_megyunk.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Által Mennék Én A Tiszán](../src/folk/altal_mennek_en_a_tiszan.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 7, "D.C. al Fine" at 15; Endings: forward repeat assumed at 1 |
| [Árad A Duna Vize](../src/folk/arad_a_duna_vize.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Ároni Áldás](../src/gospel/aroni_aldas.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Éirinn Go Brách](../src/folk/eirinn_go_brach.ly.tera) | Batch 24 (400) | M, S, B, E | No chords |
| [Éjjel Az Omnibusz Tetején](../src/pop/ejjel_az_omnibusz_tetejen.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 9; Endings: forward repeat assumed at 1 |
| [Én vagyok a falu rossza egyedül](../src/folk/en_vagyok_a_falu_rossza_egyedul.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 4, "D.C. al Fine" at 6; Endings: forward repeat assumed at 1 |
| [Érik a szőlő](../src/folk/erik_a_szolo.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Ím Néped](../src/gospel/im_neped.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; No chords |
| [Ízleld És Lásd, Hogy Jó Az Úr](../src/gospel/izleld_es_lasd_hogy_jo_az_ur.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Ó, gyönyörű szép](../src/folk/o_gyonyoru_szep.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index |
| [Ó, Jöjjetek, Örvendjünk](../src/gospel/o_jojjetek_orvendjunk.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Ó, mely sok hal terem az nagy Balatonba](../src/folk/o_mely_sok_hal_terem_az_nagy_balatonba.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; No chords |
| [Ó, Nagyasszony, Nemzetünk Reménye](../src/folk/o_nagyasszony_nemzetunk_remenye.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index |
| [Úgy tetszik, hogy jó helyen vagyunk itt](../src/folk/ugy_tetszik_hogy_jo_helyen_vagyunk_itt.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; No chords |
| [Útkarelek, Elmegyek](../src/folk/utkarelek_elmegyek.ly.tera) | Batch 18 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 8, "D.C. al Fine" at 16 |
| [Ő Az Út, Az Élet](../src/gospel/o_az_ut_az_elet.ly.tera) | Batch 19 (400) | M, S, B, E | Notice; Index; Ties: 10, 12, 14, 15; No chords |
| [Ősszel érik, babám](../src/folk/osszel_erik_babam.ly.tera) | Batch 20 (400) | M, S, B, E | Notice; Index; Route: "Fine" at 3, "D.C. al Fine" at 9; No chords |
