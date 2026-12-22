# Imported Tune Proofreading Register

Status recorded on **2026-11-03**. The initial 328 imports were reviewed at
source snapshot `412ab688`; two additional 200-tune archive batches and a
100-tune third batch were added on the same day. A 100-tune fourth batch
and a 100-tune fifth batch were added on 2026-12-08, and a 200-tune
sixth batch on the same day. A 34-tune eighth batch was added on
2026-12-20, and a 200-tune ninth batch on 2026-12-22.
Scope: the **1611 MusicXML imports** in `src/openbook`, not the rest of the book.
No tune in this register has completed full musical proofreading.

This is a historical record of checks actually performed, not a claim that the
archived music or its copyright statements are authoritative. Recheck an entry
after changing its music. Keep the tune's own `Doc` TODOs until the corresponding
musical review is complete.

## Completed check methods

| Code | Check performed | Limits |
| --- | --- | --- |
| M | Compared the LilyPond melody's written-order pitched-note sequence with that tune's archived MusicXML: note count, note names, octaves, alterations, and metered durations as exact fractions. All 1611 tunes matched, totaling 201,049 pitched-note events (36,961 initial, 26,006 in batch 1, 25,441 in batch 2, 12,617 in batch 3, 11,857 in batch 4, 12,541 in batch 5, 24,928 in batch 6, 21,571 in batch 7, 5,362 in batch 8, and 23,765 in batch 9). | Grace-note pitches were included, but their unmetered performance durations were not compared. This did not compare rests, ties, articulation, note onset positions, or the unfolded performance order. Agreement with an import source does not prove that source is musically correct. |
| S | Ran `uv run python -m scripts.check_all --inputs src/openbook/*.ly.tera`. | Source conventions and UUID consistency, not musical correctness. |
| B | Regenerated the integrated book PDF, its index, and embedded bookmarks. | Successful engraving, not a manual inspection of every page or a playback review. |
| A | Checked the corrected altered-dominant chords against the archived `7alt` symbols, verified their actual LilyPond pitch-class sets, and confirmed altered-chord labels in rendered output. | Only the four corrected chords detailed below; other harmonies remain unreviewed. |
| V | Restored the specified repeat endings from the archived MusicXML and checked the unfolded lengths of both melody and chord streams. | Only the corrected volta structures, not D.C./D.S./coda/Fine playback routing. |
| E | Compiled the individual tune's PDF with `scripts.wrapper_lilypond_song`, directly or through rsconstruct. | The five initially corrected tunes and all 1283 subsequent imports; compilation is not full visual proofreading. |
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
| [Bouncin' with Bud](../src/openbook/bouncin_with_bud.ly.tera) | Restored F7alt at source measure 32 using the book's altered-dominant notation. Corrected the reference to `New Real Book 1.pdf`, PDF page 45 / printed page 37, and transcribed that page's 1947 Embassy Music copyright notice instead of the notice from the previously referenced, unrelated page. |
| [Detour Ahead](../src/openbook/detour_ahead.ly.tera) | Restored B7alt at source measures 11 and 15; verified both altered-dominant pitch-class sets and rendered labels. |
| [Lonnie's Lament](../src/openbook/lonnies_lament.ly.tera) | Restored G7alt at source measure 13; verified the altered-dominant pitch-class set. The archived MusicXML and reference scan use differing chord treatments, so this preserves the imported version rather than claiming the editions agree. |
| [I Wanna Be Loved by You](../src/openbook/i_wanna_be_loved_by_you.ly.tera) | Restored the first ending and the shared second/third ending. Melody and chords each unfold to 24 whole-note units before applying the printed D.C. al Fine instruction. Visually inspected the ending brackets. |
| [September in the Rain](../src/openbook/september_in_the_rain.ly.tera) | Restored the three-pass AABA form with separate first, second, and third endings, instead of two independent repeats. Melody and chords each unfold to 32 whole-note measures plus the quarter-note pickup (`129/4` whole-note units). Visually inspected the ending brackets. |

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
initially corrected tunes and all nine additional batches. A, V, P, and I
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

All nine batches use notation from the local Wikifonia archive. Batches 1
to 5 and 7 take their references from the local real/fake-book PDF indexes;
batches 6, 8 and 9 have none, but for two tunes (see below). Batch 2 additionally uses the
searchable contents of `Hal Leonard Real Jazz Book.pdf` and an OCR reading
of the contents of `The Ultimate Broadway Fakebook.pdf`; its Jazz Fakebook
index mapping was checked against a scanned tune page. These index checks
identify repertoire, not a complete comparison of the music or its editions.
No batch is restricted to public-domain compositions. Source rights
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

## Tune inventory

Every tune below has completed M, S, and B. Extra codes identify additional
completed work. A dash in the last column means no *additional* specific
flag was recorded; it does not mean the tune is approved or has no outstanding checks.

Additional pending-review labels:

- **Spacing**: successive source chord symbols share an offset, so their
  editorial spacing must be checked at the listed source measures.
  There are 446 tunes with this flag.
- **Notice**: compare the per-tune notice with the referenced scan. Initial
  imports lack a recovered readable notice; additional batches retain the
  MusicXML notice without a scan comparison.
  There are 1414 tunes with this flag.
- **Page**: locate the tune in the exact local PDF edition; only its index
  reference is recorded. All 700 imports of batches 1 to 5 had this flag; The
  Burgundy Street Blues has since been located (699 remain). All 149
  batch 7 tunes and two batch 9 tunes have it too.
- **Route**: source navigation markers warrant a complete performance-order
  review. These are review prompts, not confirmed defects.
- **Endings**: unusual/unlabeled source ending markers need comparison with
  a scan, including confirmation of normalization already made during import
  (batches 8 and 9: a forward repeat assumed at the start of the piece).
- **Ties**: the source MusicXML ties a note to a different pitch, or to
  nothing, or (batches 7 to 9) a tied-to note carries its own lyric syllable;
  the tie was dropped at the listed source measures and the
  intended notation (tie, slur, or neither) must be checked.
- **Index**: the tune has no entry in the local book indexes; find it in
  a printed edition to compare against. All 200 batch 6 tunes, all 34 batch 8
  tunes and 198 batch 9 tunes have this flag.

<!-- tune-inventory -->

| Tune | Batch | Completed checks | Additional pending review |
| --- | --- | --- | --- |
| ['S Wonderful](../src/openbook/s_wonderful.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 20, 28 |
| [(213) Cha Cha](../src/openbook/213_cha_cha.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [(Je suis) Seul ce soir](../src/openbook/je_suis_seul_ce_soir.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [(Sittin' On) The Dock of the Bay](../src/openbook/sittin_on_the_dock_of_the_bay.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: to coda at 14, D.C. at 26, coda at 27 |
| [(The Gang That Sang) Heart Of My Heart](../src/openbook/the_gang_that_sang_heart_of_my_heart.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [(There's) Always Something There To Remind Me](../src/openbook/theres_always_something_there_to_remind_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [(You've Got) Personality](../src/openbook/youve_got_personality.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [502 Blues](../src/openbook/502_blues.ly.tera) | Initial 328 | M, S, B | Notice |
| [8, 9 And 10](../src/openbook/8_9_and_10.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [A Beautiful Lady In Blue](../src/openbook/a_beautiful_lady_in_blue.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [A Blossom Fell](../src/openbook/a_blossom_fell.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [A Bushel And A Peck](../src/openbook/a_bushel_and_a_peck.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 11; Notice; Index; Endings: forward repeat assumed at 1 |
| [A Certain Smile](../src/openbook/a_certain_smile.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 16, 24; Notice; Page; Endings: 32 |
| [A Dream Is A Wish Your Heart Makes](../src/openbook/a_dream_is_a_wish_your_heart_makes.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 12, 27; Notice; Index |
| [A Dreamer's Holiday](../src/openbook/a_dreamers_holiday.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 24; Notice; Index |
| [A Fella With An Umbrella](../src/openbook/a_fella_with_an_umbrella.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [A Gal In Calico](../src/openbook/a_gal_in_calico.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 51 |
| [A Garden In The Rain](../src/openbook/a_garden_in_the_rain.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [A Handful Of Stars](../src/openbook/a_handful_of_stars.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [A House Is Not A Home](../src/openbook/a_house_is_not_a_home.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 34; Notice; Page |
| [A Hundred Years From Today](../src/openbook/a_hundred_years_from_today.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 24; Notice; Page; Route: segno at 9, to coda at 15, D.S. at 24, coda at 25 |
| [A Kiss In The Dark](../src/openbook/a_kiss_in_the_dark.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [A Kiss To Build A Dream On](../src/openbook/a_kiss_to_build_a_dream_on.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 4, 8, 12, 24, 28; Notice; Index |
| [A Little Bit Independent](../src/openbook/a_little_bit_independent.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [A Little On The Lonely Side](../src/openbook/a_little_on_the_lonely_side.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [A Little Street Where Old Friends Meet](../src/openbook/a_little_street_where_old_friends_meet.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [A Lovely Way To Spend An Evening](../src/openbook/a_lovely_way_to_spend_an_evening.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [A Mess Of Blues](../src/openbook/a_mess_of_blues.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [A Million Dreams Ago](../src/openbook/a_million_dreams_ago.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [A Month Of Sundays](../src/openbook/a_month_of_sundays.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [A Portrait of Jennie](../src/openbook/a_portrait_of_jennie.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [A Precious Little Thing Called Love](../src/openbook/a_precious_little_thing_called_love.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Endings: 32 |
| [A Pretty Girl Is Like a Melody](../src/openbook/a_pretty_girl_is_like_a_melody.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [A Second Chance](../src/openbook/a_second_chance.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [A Shine On Your Shoes](../src/openbook/a_shine_on_your_shoes.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [A Ship Without A Sail](../src/openbook/a_ship_without_a_sail.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [A Sleepin' Bee](../src/openbook/a_sleepin_bee.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 32; Notice; Page |
| [A Song For You](../src/openbook/a_song_for_you.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [A Summer Place](../src/openbook/a_summer_place.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [A Time For Love](../src/openbook/a_time_for_love.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 16, 24 |
| [A Very Precious Love](../src/openbook/a_very_precious_love.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 11, 32, 33; Notice; Index |
| [A Weaver of Dreams](../src/openbook/a_weaver_of_dreams.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [A Woman In Love](../src/openbook/a_woman_in_love.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [A Woman Is A Sometime Thing](../src/openbook/a_woman_is_a_sometime_thing.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [A Wonderful Guy](../src/openbook/a_wonderful_guy.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Aba Daba Honeymoon](../src/openbook/aba_daba_honeymoon.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [About a Quarter to Nine](../src/openbook/about_a_quarter_to_nine.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Accentuate The Positive](../src/openbook/accentuate_the_positive.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Ach, Du Lieber Augustin](../src/openbook/ach_du_lieber_augustin.ly.tera) | Initial 328 | M, S, B | - |
| [Achy Breaky Heart](../src/openbook/achy_breaky_heart.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: segno at 17, "to Coda" at 23, "D.S. al Coda" at 26, coda at 27 |
| [Adios](../src/openbook/adios.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 2, 6, 12, 14, 25, 27, 31, 39; Notice; Page |
| [After the Ball](../src/openbook/after_the_ball.ly.tera) | Initial 328 | M, S, B | - |
| [After The Lovin'](../src/openbook/after_the_lovin.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 17, 21; Notice; Page |
| [Again](../src/openbook/again.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 17, 32, 34, 35; Notice; Page |
| [Ah! Sweet Mystery of Life](../src/openbook/ah_sweet_mystery_of_life.ly.tera) | Initial 328 | M, S, B | - |
| [Ain't No Sunshine (All Of Me)](../src/openbook/aint_no_sunshine_all_of_me.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Ain't She Sweet](../src/openbook/aint_she_sweet.ly.tera) | Initial 328 | M, S, B | - |
| [Ain't That A Kick In The Head](../src/openbook/aint_that_a_kick_in_the_head.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [AL DI LA](../src/openbook/al_di_la.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 32; Notice; Page |
| [Alabama  Jubilee](../src/openbook/alabama_jubilee.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Alabamy Bound](../src/openbook/alabamy_bound.ly.tera) | Initial 328 | M, S, B | - |
| [Alexander's Ragtime Band](../src/openbook/alexanders_ragtime_band.ly.tera) | Initial 328 | M, S, B | - |
| [Alfie](../src/openbook/alfie.ly.tera) | Initial 328 | M, S, B | Notice; Endings: 40, 41 |
| [Alice Blue Gown](../src/openbook/alice_blue_gown.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [All Alone](../src/openbook/all_alone.ly.tera) | Initial 328 | M, S, B | Spacing: 32 |
| [All Alone AM I](../src/openbook/all_alone_am_i.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [All At Once You Love Her](../src/openbook/all_at_once_you_love_her.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 40; Notice; Page; Endings: 39 |
| [All By Myself](../src/openbook/all_by_myself.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [All I Do Is Dream Of You](../src/openbook/all_i_do_is_dream_of_you.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [All My Loving](../src/openbook/all_my_loving.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: to coda at 25, coda at 27 |
| [All Shook Up](../src/openbook/all_shook_up.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [All The Way](../src/openbook/all_the_way.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 8, 12, 16, 24, 28, 31, 32; Notice; Page |
| [All Through The Night](../src/openbook/all_through_the_night.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [All You Need Is Love](../src/openbook/all_you_need_is_love.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Allegheny Moon](../src/openbook/allegheny_moon.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Alley Cat Song](../src/openbook/alley_cat_song.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 7 |
| [Almost Blue](../src/openbook/almost_blue.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 5, 23, 31, 35 |
| [Almost In Your Arms](../src/openbook/almost_in_your_arms.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Almost Like Being in Love](../src/openbook/almost_like_being_in_love.ly.tera) | Initial 328 | M, S, B | Spacing: 37 |
| [Alone](../src/openbook/alone.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Alone Too Long](../src/openbook/alone_too_long.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 16, 32; Notice; Page |
| [Along The Navajo Trail](../src/openbook/along_the_navajo_trail.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Always And Forever](../src/openbook/always_and_forever.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: segno at 9, to coda at 16, D.S. at 27, coda at 28 |
| [Always in my Heart](../src/openbook/always_in_my_heart.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Always True to You in my Fashion](../src/openbook/always_true_to_you_in_my_fashion.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Am I Blue?](../src/openbook/am_i_blue.ly.tera) | Initial 328 | M, S, B | Spacing: 16 |
| [Am I In Love?](../src/openbook/am_i_in_love.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 32; Notice; Index |
| [Amado Mio](../src/openbook/amado_mio.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 36; Notice; Index; Route: segno at 2, "To Coda" at 13, "D.S. al Coda" at 33, coda at 34 |
| [America](../src/openbook/america.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [America The Beautiful](../src/openbook/america_the_beautiful.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [American Patrol](../src/openbook/american_patrol.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [AMOR](../src/openbook/amor.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [An Affair To Remember](../src/openbook/an_affair_to_remember.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [An Apple for the Teacher](../src/openbook/an_apple_for_the_teacher.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [An Unexpected Song](../src/openbook/an_unexpected_song.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [And I Love Her](../src/openbook/and_i_love_her.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [And The Angels Sing](../src/openbook/and_the_angels_sing.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 16, 32, 44, 48, 50; Notice; Page |
| [Anema e Core](../src/openbook/anema_e_core.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8; Notice; Page |
| [Angels We Have Heard on High](../src/openbook/angels_we_have_heard_on_high.ly.tera) | Initial 328 | M, S, B | - |
| [Angry](../src/openbook/angry.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Another Op'nin', Another Show](../src/openbook/another_opnin_another_show.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 71, 72, 73; Notice; Page |
| [Anouman](../src/openbook/anouman.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 20, 21; Notice; Page |
| [Answer Me](../src/openbook/answer_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Any Place I Hang My Hat Is Home](../src/openbook/any_place_i_hang_my_hat_is_home.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Any Time](../src/openbook/any_time.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Anything Goes](../src/openbook/anything_goes.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 6, 8, 14, 30, 32; Notice; Page |
| [Anywhere I Wander](../src/openbook/anywhere_i_wander.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Apache](../src/openbook/apache.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [April In Portugal](../src/openbook/april_in_portugal.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [April Showers](../src/openbook/april_showers.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 47; Notice; Page |
| [Aquarius](../src/openbook/aquarius.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Are You Havin' Any Fun](../src/openbook/are_you_havin_any_fun.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 2, 8, 10, 16, 26; Notice; Page |
| [Are You Lonesome To-night?](../src/openbook/are_you_lonesome_to_night.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Around The World](../src/openbook/around_the_world.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Arrivederci,  Roma (Goodbye To Rome)](../src/openbook/arrivederci_roma_goodbye_to_rome.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Artillerie Lourde](../src/openbook/artillerie_lourde.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Artistry In Rhythm](../src/openbook/artistry_in_rhythm.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [As Long As He Needs Me](../src/openbook/as_long_as_he_needs_me.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [As Long As I Have You](../src/openbook/as_long_as_i_have_you.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [As Long As There's Music](../src/openbook/as_long_as_theres_music.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 3, 6, 7, 11, 15, 18, 19, 27; Notice; Index |
| [Ask Me Now](../src/openbook/ask_me_now.ly.tera) | Initial 328 | M, S, B | Notice |
| [At A Georgia Camp Meeting](../src/openbook/at_a_georgia_camp_meeting.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: segno at 22, Fine at 38, D.S. at 55 |
| [At Last](../src/openbook/at_last.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 18, 20, 24, 26, 28, 32, 42, 44, 48; Route: segno at 18, Fine at 48, D.S. at 49 |
| [At Long Last Love](../src/openbook/at_long_last_love.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 16; Notice; Page |
| [At Sundown](../src/openbook/at_sundown.ly.tera) | Initial 328 | M, S, B | Spacing: 9, 25 |
| [Auf Wiedersehen My Dear](../src/openbook/auf_wiedersehen_my_dear.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Auld Lang Syne](../src/openbook/auld_lang_syne.ly.tera) | Initial 328 | M, S, B | - |
| [Autumn in Rome](../src/openbook/autumn_in_rome.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Autumn Nocturne](../src/openbook/autumn_nocturne.ly.tera) | Initial 328 | M, S, B | Notice |
| [Avalon](../src/openbook/avalon.ly.tera) | Initial 328 | M, S, B | - |
| [Ba-Lue Bolivar Ba-Lues Are](../src/openbook/ba_lue_bolivar_ba_lues_are.ly.tera) | Initial 328 | M, S, B | Notice |
| [Baby Doll](../src/openbook/baby_doll.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Baby Elephant Walk](../src/openbook/baby_elephant_walk.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Baby Face](../src/openbook/baby_face.ly.tera) | Initial 328 | M, S, B | Spacing: 31 |
| [Baby It's Cold Outside](../src/openbook/baby_its_cold_outside.ly.tera) | Initial 328 | M, S, B | - |
| [Back Door Man](../src/openbook/back_door_man.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Back In Your Own Backyard](../src/openbook/back_in_your_own_backyard.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Bali Ha'i](../src/openbook/bali_hai.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Ballad for Trane](../src/openbook/ballad_for_trane.ly.tera) | Initial 328 | M, S, B | Notice |
| [Ballad of the Sad Young Men](../src/openbook/ballad_of_the_sad_young_men.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 10, 12, 26, 28, 47, 52; Notice; Page |
| [Ballade Pour Adeline](../src/openbook/ballade_pour_adeline.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Ballerina](../src/openbook/ballerina.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 27, 38; Notice; Page |
| [Baltimore Oriole](../src/openbook/baltimore_oriole.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Battle hymn of the republic](../src/openbook/battle_hymn_of_the_republic.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Baubles, Bangles and Beads](../src/openbook/baubles_bangles_and_beads.ly.tera) | Initial 328 | M, S, B | Notice |
| [Be A Clown](../src/openbook/be_a_clown.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Be Anything (but be mine)](../src/openbook/be_anything_but_be_mine.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Be Careful, It's My Heart](../src/openbook/be_careful_its_my_heart.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 4, 8, 13, 20, 32, 34; Notice; Index; Endings: 32 |
| [Be My Love](../src/openbook/be_my_love.ly.tera) | Initial 328 | M, S, B | Notice |
| [Beautiful Dreamer](../src/openbook/beautiful_dreamer.ly.tera) | Initial 328 | M, S, B | Route: D.C. at 27, coda at 28 |
| [Beautiful Ohio](../src/openbook/beautiful_ohio.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Because Of You (There's A Song In My Heart)](../src/openbook/because_of_you_theres_a_song_in_my_heart.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 24; Notice; Page |
| [Because You're Mine](../src/openbook/because_youre_mine.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Beer Barrel Polka](../src/openbook/beer_barrel_polka.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Before I Gaze At You Again](../src/openbook/before_i_gaze_at_you_again.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 51 |
| [Beg Your Pardon](../src/openbook/beg_your_pardon.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Begin The Beguine](../src/openbook/begin_the_beguine.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Behave Yourself](../src/openbook/behave_yourself.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Behind Closed Doors](../src/openbook/behind_closed_doors.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Bei Mir Bist Du Schon](../src/openbook/bei_mir_bist_du_schon.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Believe](../src/openbook/believe.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 1, to coda at 29, D.S. at 31, coda at 32 |
| [Bell Bottom Trousers](../src/openbook/bell_bottom_trousers.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Belleville](../src/openbook/belleville.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Bemsha Swing](../src/openbook/bemsha_swing.ly.tera) | Initial 328 | M, S, B | Notice |
| [Best That You Can Do (Arthur's Theme)](../src/openbook/best_that_you_can_do_arthurs_theme.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Between The Devil And The Deep Blue Sea](../src/openbook/between_the_devil_and_the_deep_blue_sea.ly.tera) | Initial 328 | M, S, B | Spacing: 16, 24; Notice |
| [Beyond The Blue Horizon](../src/openbook/beyond_the_blue_horizon.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 31, 34; Notice; Page; Endings: 32 |
| [Beyond the Sea](../src/openbook/beyond_the_sea.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Bidin' My Time](../src/openbook/bidin_my_time.ly.tera) | Initial 328 | M, S, B | - |
| [Bill](../src/openbook/bill.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Bim Bom](../src/openbook/bim_bom.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 21 |
| [Bimbombey](../src/openbook/bimbombey.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Bird Food](../src/openbook/bird_food.ly.tera) | Initial 328 | M, S, B | Route: to coda at 32, coda at 35 |
| [Birk's Works](../src/openbook/birks_works.ly.tera) | Initial 328 | M, S, B | Notice |
| [Black and Blue](../src/openbook/black_and_blue.ly.tera) | Initial 328 | M, S, B | - |
| [Black And Tan Fantasy](../src/openbook/black_and_tan_fantasy.ly.tera) | Initial 328 | M, S, B | Notice |
| [Black Coffee](../src/openbook/black_coffee.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 9, 12, 20, 24, 40, 44; Notice |
| [Black Magic Woman](../src/openbook/black_magic_woman.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Black Orpheus](../src/openbook/black_orpheus.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: coda at 32, coda at 34 |
| [Blame It On My Youth](../src/openbook/blame_it_on_my_youth.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 8, 12, 20, 24, 28, 32 |
| [Blood Count](../src/openbook/blood_count.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Blue](../src/openbook/blue.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Blue Drag](../src/openbook/blue_drag.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Blue Gardenia](../src/openbook/blue_gardenia.ly.tera) | Initial 328 | M, S, B | Notice |
| [Blue Hawaii](../src/openbook/blue_hawaii.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Blue Minor](../src/openbook/blue_minor.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 2, 4, 20, 22; Notice; Index |
| [Blue Moon](../src/openbook/blue_moon.ly.tera) | Initial 328 | M, S, B | - |
| [Blue on blue](../src/openbook/blue_on_blue.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Blue Prelude](../src/openbook/blue_prelude.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Blue Star (The "Medic" Theme)](../src/openbook/blue_star_the_medic_theme.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Blue Suede Shoes](../src/openbook/blue_suede_shoes.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Blue Tango](../src/openbook/blue_tango.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Blue Train](../src/openbook/blue_train.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Blue Velvet](../src/openbook/blue_velvet.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 36; Notice; Page; Endings: 36 |
| [Bluebird](../src/openbook/bluebird.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Blues By Five](../src/openbook/blues_by_five.ly.tera) | Initial 328 | M, S, B | Notice |
| [Blues My Naughty Sweetie Gives to Me](../src/openbook/blues_my_naughty_sweetie_gives_to_me.ly.tera) | Initial 328 | M, S, B | - |
| [Blues Stay Away From Me](../src/openbook/blues_stay_away_from_me.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 23; Notice; Page |
| [Bohemia After Dark](../src/openbook/bohemia_after_dark.ly.tera) | Initial 328 | M, S, B | Spacing: 17; Notice; Route: D.C. at 21, Fine at 22 |
| [Boogie woogie bugle boy](../src/openbook/boogie_woogie_bugle_boy.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Born To Lose](../src/openbook/born_to_lose.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 4, 8, 16, 20, 24, 32, 34; Notice; Page |
| [Boum](../src/openbook/boum.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 10, 12, 15, 27, 29, 33; Notice; Page; Route: segno at 1, segno at 33 |
| [Bouncin' with Bud](../src/openbook/bouncin_with_bud.ly.tera) | Initial 328 | M, S, B, A, E, I | - |
| [Bouquet of Roses](../src/openbook/bouquet_of_roses.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Bourbon Street Parade](../src/openbook/bourbon_street_parade.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Brazil](../src/openbook/brazil.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 2, 3, 6, 7, 10, 11, 14, 48, 50, 52, 54, 56, 57, 58, 60; Notice; Page |
| [Breakfast at Tiffany's](../src/openbook/breakfast_at_tiffanys.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Breezin' Along With The Breeze](../src/openbook/breezin_along_with_the_breeze.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Brilliant Corners](../src/openbook/brilliant_corners.ly.tera) | Initial 328 | M, S, B | Notice |
| [Broadway](../src/openbook/broadway.ly.tera) | Initial 328 | M, S, B | Notice |
| [Broadway Melody](../src/openbook/broadway_melody.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Brother, Can You Spare a Dime?](../src/openbook/brother_can_you_spare_a_dime.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 4, 12, 20, 24, 28, 32; Notice; Page; Ties: 18 |
| [Buddy Bolden Blues](../src/openbook/buddy_bolden_blues.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Buster Rides Again](../src/openbook/buster_rides_again.ly.tera) | Initial 328 | M, S, B | Notice |
| [Busy Doing Nothing](../src/openbook/busy_doing_nothing.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Buttons And Bows](../src/openbook/buttons_and_bows.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 56; Notice; Page |
| [By Love Possessed](../src/openbook/by_love_possessed.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 36; Notice; Index; Endings: 44 |
| [By Myself](../src/openbook/by_myself.ly.tera) | Initial 328 | M, S, B | Notice |
| [By Strauss](../src/openbook/by_strauss.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [By The Light Of The Silvery Moon](../src/openbook/by_the_light_of_the_silvery_moon.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 8, 27, 31; Notice; Index; Endings: 33 |
| [Bye Bye Baby](../src/openbook/bye_bye_baby.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 10, 15, 24, 26, 34; Notice |
| [C'est Magnifique](../src/openbook/cest_magnifique.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [C-Jam Blues](../src/openbook/c_jam_blues.ly.tera) | Initial 328 | M, S, B | Notice |
| [Cafetin De Buenos Aires](../src/openbook/cafetin_de_buenos_aires.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [California Here I Come](../src/openbook/california_here_i_come.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 4, 20, 24, 32; Notice; Page |
| [Call Me](../src/openbook/call_me.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Call Me Irresponsible](../src/openbook/call_me_irresponsible.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 12, 35; Notice; Page; Ties: 30 |
| [Caminito](../src/openbook/caminito.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Can I Forget You, Or Will My Heart Remind Me?](../src/openbook/can_i_forget_you_or_will_my_heart_remind_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Can't Get Out Of This Mood](../src/openbook/cant_get_out_of_this_mood.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 7, 8, 10, 14, 21, 26, 30, 40, 43, 47, 57, 58; Notice; Index |
| [Can't Get Used To Losing You](../src/openbook/cant_get_used_to_losing_you.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 17 |
| [Can't Help Falling in Love](../src/openbook/cant_help_falling_in_love.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Can't Smile Without You](../src/openbook/cant_smile_without_you.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Can't We Be Friends?](../src/openbook/cant_we_be_friends.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 16, 23, 24, 32, 33; Notice |
| [Can't We Talk It Over](../src/openbook/cant_we_talk_it_over.ly.tera) | Initial 328 | M, S, B | Notice |
| [Canadian Sunset](../src/openbook/canadian_sunset.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: "D.C." at 50 |
| [Careless](../src/openbook/careless.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Careless Love](../src/openbook/careless_love.ly.tera) | Initial 328 | M, S, B | - |
| [Carolina in the Morning](../src/openbook/carolina_in_the_morning.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 14, 16; Notice; Page |
| [Cast Your Fate To The Wind](../src/openbook/cast_your_fate_to_the_wind.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 39 |
| [Cecilia (does your mother know you're out)](../src/openbook/cecilia_does_your_mother_know_youre_out.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Cement Mixer](../src/openbook/cement_mixer.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Centerpiece](../src/openbook/centerpiece.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Chain Of Fools](../src/openbook/chain_of_fools.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Chameleon](../src/openbook/chameleon.ly.tera) | Initial 328 | M, S, B | Notice |
| [Chances Are](../src/openbook/chances_are.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 9, 36; Notice; Page |
| [Change Partners](../src/openbook/change_partners.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 32, 36; Notice; Page |
| [Chanson D'Amour](../src/openbook/chanson_damour.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 17; Notice; Page |
| [Chantilly Lace](../src/openbook/chantilly_lace.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 32 |
| [Charade](../src/openbook/charade.ly.tera) | Initial 328 | M, S, B | - |
| [Charlie Brown](../src/openbook/charlie_brown.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "3 To Coda" at 11, "D.C. al Coda" at 21, coda at 22, "Fine" at 26 |
| [Chattanooga Choo-Choo](../src/openbook/chattanooga_choo_choo.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Che Bandoneon](../src/openbook/che_bandoneon.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Cherry Pink And Apple Blossom White](../src/openbook/cherry_pink_and_apple_blossom_white.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: segno at 2, "To Coda" at 7, "D.S. al Coda" at 24, coda at 25 |
| [Chi-baba chi-baba](../src/openbook/chi_baba_chi_baba.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Chicago](../src/openbook/chicago.ly.tera) | Initial 328 | M, S, B | - |
| [China Boy](../src/openbook/china_boy.ly.tera) | Initial 328 | M, S, B | - |
| [Chinatown, My Chinatown](../src/openbook/chinatown_my_chinatown.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Chique](../src/openbook/chique.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Chloe](../src/openbook/chloe.ly.tera) | Initial 328 | M, S, B | Spacing: 10 |
| [Choucoune](../src/openbook/choucoune.ly.tera) | Initial 328 | M, S, B | - |
| [Christmas Time Is Here](../src/openbook/christmas_time_is_here.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Ciao, ciao, bambino](../src/openbook/ciao_ciao_bambino.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Cielito Lindo](../src/openbook/cielito_lindo.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Ciribiribin](../src/openbook/ciribiribin.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Civilization (Bongo, Bongo, Bongo)](../src/openbook/civilization_bongo_bongo_bongo.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Clap yo' hands](../src/openbook/clap_yo_hands.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Clarinet polka](../src/openbook/clarinet_polka.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Clementine](../src/openbook/clementine.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Close Enough For Love](../src/openbook/close_enough_for_love.ly.tera) | Initial 328 | M, S, B | Spacing: 11, 12 |
| [Close to You](../src/openbook/close_to_you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 2, 18, 32; Notice; Page |
| [Cold Duck Time](../src/openbook/cold_duck_time.ly.tera) | Initial 328 | M, S, B | Notice |
| [Colonel Bogey](../src/openbook/colonel_bogey.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Color My World](../src/openbook/color_my_world.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: segno at 17, "To Coda" at 32, "D.S. al Coda" at 48, coda at 49 |
| [Colour My World](../src/openbook/colour_my_world.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Come Closer To Me](../src/openbook/come_closer_to_me.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Come Dance With Me](../src/openbook/come_dance_with_me.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 12; Notice; Index |
| [Come Fly With Me](../src/openbook/come_fly_with_me.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Come On Home](../src/openbook/come_on_home.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Route: "After solos D.S. al Coda ( no repeat )" at 33 |
| [Come Saturday Morning](../src/openbook/come_saturday_morning.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Come To Me, Bend To Me](../src/openbook/come_to_me_bend_to_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Come, Josephine, In My Flying Machine](../src/openbook/come_josephine_in_my_flying_machine.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 63, 65; Notice; Page |
| [Comedy Tonight](../src/openbook/comedy_tonight.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 18; Notice; Page |
| [Como Fue](../src/openbook/como_fue.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 13 |
| [Consider Yourself](../src/openbook/consider_yourself.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Constantly](../src/openbook/constantly.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Cool Blues](../src/openbook/cool_blues.ly.tera) | Initial 328 | M, S, B | Notice |
| [Copacabana (At The Copa)](../src/openbook/copacabana_at_the_copa.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Coquette](../src/openbook/coquette.ly.tera) | Initial 328 | M, S, B | - |
| [Corner Pocket](../src/openbook/corner_pocket.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Cotton Fields](../src/openbook/cotton_fields.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Count Your Blessings](../src/openbook/count_your_blessings.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Page |
| [Cow-Cow Boogie](../src/openbook/cow_cow_boogie.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Crazy He Calls Me](../src/openbook/crazy_he_calls_me.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Cross Over The Bridge](../src/openbook/cross_over_the_bridge.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Cross Your Heart](../src/openbook/cross_your_heart.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Cry](../src/openbook/cry.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Cuando Calienta el Sol](../src/openbook/cuando_calienta_el_sol.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 7, 8; Notice; Page |
| [Cuanto Le Gusta](../src/openbook/cuanto_le_gusta.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Cuban Love Song](../src/openbook/cuban_love_song.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 56 |
| [Cuddle Up A Little Closer, Lovey Mine](../src/openbook/cuddle_up_a_little_closer_lovey_mine.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 4, 12; Notice; Index |
| [Cèst si bon](../src/openbook/cest_si_bon.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Daddy's Little Girl](../src/openbook/daddys_little_girl.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 32; Notice; Page; Endings: 32 |
| [Daddy, Don't You Walk So Fast](../src/openbook/daddy_dont_you_walk_so_fast.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Daisy Bell](../src/openbook/daisy_bell.ly.tera) | Initial 328 | M, S, B | - |
| [Dance With A Dolly](../src/openbook/dance_with_a_dolly.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Dance, Little Lady](../src/openbook/dance_little_lady.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Dancing In The Dark](../src/openbook/dancing_in_the_dark.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 31; Notice; Page |
| [Dancing With Tears In My Eyes](../src/openbook/dancing_with_tears_in_my_eyes.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Danny Boy](../src/openbook/danny_boy.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Danse norvégienne](../src/openbook/danse_norvegienne.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 13; Notice; Page |
| [Dansero](../src/openbook/dansero.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Dardanella](../src/openbook/dardanella.ly.tera) | Initial 328 | M, S, B | - |
| [Dark Eyes](../src/openbook/dark_eyes.ly.tera) | Initial 328 | M, S, B | - |
| [Darktown Strutters' Ball](../src/openbook/darktown_strutters_ball.ly.tera) | Initial 328 | M, S, B | - |
| [Darling Lili](../src/openbook/darling_lili.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 16; Notice; Index; Endings: 38 |
| [Darling, Je vous aime beaucoup](../src/openbook/darling_je_vous_aime_beaucoup.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 9; Notice; Page |
| [Day by Day](../src/openbook/day_by_day.ly.tera) | Initial 328 | M, S, B | Notice |
| [Day Dream](../src/openbook/day_dream.ly.tera) | Initial 328 | M, S, B | - |
| [Day in, Day out](../src/openbook/day_in_day_out.ly.tera) | Initial 328 | M, S, B | Notice |
| [Daybreak](../src/openbook/daybreak.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Dear Heart](../src/openbook/dear_heart.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Dear Hearts And Gentle People](../src/openbook/dear_hearts_and_gentle_people.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Deck the Halls](../src/openbook/deck_the_halls.ly.tera) | Initial 328 | M, S, B | - |
| [Dedicated To You](../src/openbook/dedicated_to_you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 6, 14, 16, 20, 32; Notice; Page |
| [Deep In A Dream](../src/openbook/deep_in_a_dream.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 9, 31; Notice; Index |
| [Deep In My Heart](../src/openbook/deep_in_my_heart.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Deep Night](../src/openbook/deep_night.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Deep Purple](../src/openbook/deep_purple.ly.tera) | Initial 328 | M, S, B | - |
| [Deixa](../src/openbook/deixa.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Detour Ahead](../src/openbook/detour_ahead.ly.tera) | Initial 328 | M, S, B, A, E | Notice |
| [Detroit City (I Wanna Go Home)](../src/openbook/detroit_city_i_wanna_go_home.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "To Coda" at 14, "D.S. al Coda" at 25, coda at 26 |
| [Diamonds Are A Girls Best Friend](../src/openbook/diamonds_are_a_girls_best_friend.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 26, 33, 52; Notice; Index; Endings: 50 |
| [Diane](../src/openbook/diane.ly.tera) | Initial 328 | M, S, B | - |
| [Did I Remember?](../src/openbook/did_i_remember.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 7, 8, 24; Notice; Index |
| [Did You Ever See A Dream Walking?](../src/openbook/did_you_ever_see_a_dream_walking.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 13; Notice; Page; Endings: 32 |
| [Didn't We](../src/openbook/didnt_we.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Dig](../src/openbook/dig.ly.tera) | Initial 328 | M, S, B | Notice; Route: to coda at 30, coda at 33 |
| [Diga, Diga, Doo](../src/openbook/diga_diga_doo.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Dippermouth Blues](../src/openbook/dippermouth_blues.ly.tera) | Initial 328 | M, S, B | - |
| [Dites - Moi](../src/openbook/dites_moi.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Dixie](../src/openbook/dixie.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Do I Hear A Waltz](../src/openbook/do_i_hear_a_waltz.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Do I Love You?](../src/openbook/do_i_love_you.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Do I Worry?](../src/openbook/do_i_worry.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 3, 11; Notice; Index; Endings: forward repeat assumed at 1 |
| [Do It Again!](../src/openbook/do_it_again.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Ties: 11 |
| [Do-Re-Mi](../src/openbook/do_re_mi.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Does Your Heart Beat For Me](../src/openbook/does_your_heart_beat_for_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Dolores](../src/openbook/dolores.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Don'cha Go 'Way Mad](../src/openbook/doncha_go_way_mad.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Don't Be Cruel](../src/openbook/dont_be_cruel.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Don't Be That Way](../src/openbook/dont_be_that_way.ly.tera) | Initial 328 | M, S, B | Spacing: 2, 4, 6, 8, 10, 12, 14, 16, 26, 28, 30, 32 |
| [Don't Bring Lulu](../src/openbook/dont_bring_lulu.ly.tera) | Initial 328 | M, S, B | - |
| [Don't Cry Out Loud](../src/openbook/dont_cry_out_loud.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Don't Fence Me In](../src/openbook/dont_fence_me_in.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 9, 24; Notice; Page |
| [Don't Go To Strangers](../src/openbook/dont_go_to_strangers.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 15, 31; Notice |
| [Don't Rain On My Parade](../src/openbook/dont_rain_on_my_parade.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 7, 8, 15, 42, 49, 50, 51; Notice; Page |
| [Don't Sit Under The Apple Tree](../src/openbook/dont_sit_under_the_apple_tree.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Don't Smoke in Bed](../src/openbook/dont_smoke_in_bed.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 16, 18, 20, 24, 32, 34, 36, 40; Notice; Page |
| [Don't Worry 'Bout Me](../src/openbook/dont_worry_bout_me.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 34, 35; Notice; Page |
| [Don't You Know I Care](../src/openbook/dont_you_know_i_care.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Doodle-Doo-Doo](../src/openbook/doodle_doo_doo.ly.tera) | Initial 328 | M, S, B | - |
| [Down Among The Sheltering Palms](../src/openbook/down_among_the_sheltering_palms.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Down In The Depths](../src/openbook/down_in_the_depths.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Endings: 54; Ties: 15, 23, 24 |
| [Down With Love](../src/openbook/down_with_love.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Down Yonder](../src/openbook/down_yonder.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 63; Ties: 41, 43 |
| [Dr Jazz](../src/openbook/dr_jazz.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Dream](../src/openbook/dream.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Dream a Little Dream of Me](../src/openbook/dream_a_little_dream_of_me.ly.tera) | Initial 328 | M, S, B | - |
| [Dream Dancing](../src/openbook/dream_dancing.ly.tera) | Initial 328 | M, S, B | Spacing: 52; Notice |
| [Dreamsville](../src/openbook/dreamsville.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 6, 14, 30; Notice; Page |
| [Drifting and Dreaming](../src/openbook/drifting_and_dreaming.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Drink to Me Only with Thine Eyes](../src/openbook/drink_to_me_only_with_thine_eyes.ly.tera) | Initial 328 | M, S, B | - |
| [E preciso dizer adeus](../src/openbook/e_preciso_dizer_adeus.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Easter Parade](../src/openbook/easter_parade.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 16, 32; Notice; Page |
| [Easy Street](../src/openbook/easy_street.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Ebb Tide](../src/openbook/ebb_tide.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Edelweiss](../src/openbook/edelweiss.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Egyptian Fantasy](../src/openbook/egyptian_fantasy.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 15, 17, 18, 20, 21, 23, 25, 26, 28, 29, 32; Notice; Index |
| [Eight Days A Week](../src/openbook/eight_days_a_week.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: to coda at 16, D.S. at 25, coda at 26 |
| [Either It's Love Or It Isn't](../src/openbook/either_its_love_or_it_isnt.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 2, 8, 12, 16, 20, 28, 32; Notice; Index; Ties: 31 |
| [El Choclo](../src/openbook/el_choclo.ly.tera) | Initial 328 | M, S, B | Endings: 25, 34 |
| [El Cumbanchero](../src/openbook/el_cumbanchero.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: segno at 2, coda at 16, "To Coda" at 16, "D.S. al Coda" at 34, "Coda" at 36 |
| [El Relicario](../src/openbook/el_relicario.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Eleanor Rigby](../src/openbook/eleanor_rigby.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Elmer's Tune](../src/openbook/elmers_tune.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Elvira](../src/openbook/elvira.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Embraceable You](../src/openbook/embraceable_you.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 12, 16, 20, 24, 31, 32 |
| [Emily](../src/openbook/emily.ly.tera) | Initial 328 | M, S, B | - |
| [Endless Love](../src/openbook/endless_love.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: to coda at 22, D.S. at 38, coda at 39 |
| [Endlessly](../src/openbook/endlessly.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Enjoy Yourself](../src/openbook/enjoy_yourself.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [Estate](../src/openbook/estate.ly.tera) | Initial 328 | M, S, B | Notice |
| [Eternally](../src/openbook/eternally.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 35; Notice; Page; Endings: 33 |
| [Ev'rything I Love](../src/openbook/evrything_i_love.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 47, 50; Notice; Page |
| [Ev'rything I've Got (Belongs To You)](../src/openbook/evrything_ive_got_belongs_to_you.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Route: segno at 9, "To Coda" at 60, "D.S. al Coda" at 64, coda at 65; Endings: 61 |
| [Evergreen](../src/openbook/evergreen.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 44; Notice; Page |
| [Every Night About This Time](../src/openbook/every_night_about_this_time.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Everybody Loves Somebody Sometime](../src/openbook/everybody_loves_somebody_sometime.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 8, 20, 24, 32; Notice; Page |
| [Everything I Have Is Yours](../src/openbook/everything_i_have_is_yours.ly.tera) | Initial 328 | M, S, B | Spacing: 16 |
| [Everywhere You Go](../src/openbook/everywhere_you_go.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Exodus](../src/openbook/exodus.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Faith Can Move Mountains](../src/openbook/faith_can_move_mountains.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Faithful Forever](../src/openbook/faithful_forever.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 31 |
| [Falling In Love Again](../src/openbook/falling_in_love_again.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Far Away Places](../src/openbook/far_away_places.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 15, 16, 31, 32; Notice; Page |
| [Farmer's Market](../src/openbook/farmers_market.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 6, Fine at 28 |
| [Fascinating Rhythm](../src/openbook/fascinating_rhythm.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 24 |
| [Fascination](../src/openbook/fascination.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 8, 24; Notice; Page |
| [Feel Like Makin' Love](../src/openbook/feel_like_makin_love.ly.tera) | Initial 328 | M, S, B | - |
| [Feeling Good](../src/openbook/feeling_good.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 5, 10, 12, 15, 17, 22, 28, 33, 34, 35; Notice; Page |
| [Feelings](../src/openbook/feelings.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Feudin' And Fightin'](../src/openbook/feudin_and_fightin.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Fields of Gold](../src/openbook/fields_of_gold.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 40, 41, 55, 56, 57, 58; Notice; Page |
| [Fine And Dandy](../src/openbook/fine_and_dandy.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 32, 33; Notice; Page |
| [Fit As A Fiddle](../src/openbook/fit_as_a_fiddle.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 15, 24, 32, 33; Notice; Index; Endings: 31 |
| [Five Foot Two, Eyes of Blue](../src/openbook/five_foot_two_eyes_of_blue.ly.tera) | Initial 328 | M, S, B | - |
| [Five Long Years](../src/openbook/five_long_years.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Fly Away](../src/openbook/fly_away.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "D.C.alCoda" at 37, "Coda" at 38 |
| [Follow me](../src/openbook/follow_me.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Fools rush in](../src/openbook/fools_rush_in.ly.tera) | Initial 328 | M, S, B | Notice |
| [For Heaven's Sake](../src/openbook/for_heavens_sake.ly.tera) | Initial 328 | M, S, B | Spacing: 21; Notice |
| [For Me and My Gal](../src/openbook/for_me_and_my_gal.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 4, 16, 20; Notice; Page |
| [For The Good Times](../src/openbook/for_the_good_times.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 34; Notice; Page |
| [For You](../src/openbook/for_you.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 3 |
| [Forever](../src/openbook/forever.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Forty Second Street](../src/openbook/forty_second_street.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 4, 11, 28; Notice; Page |
| [Four on Six](../src/openbook/four_on_six.ly.tera) | Initial 328 | M, S, B | Notice |
| [Frenesi](../src/openbook/frenesi.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 32; Notice; Page |
| [Friendly Persuasion](../src/openbook/friendly_persuasion.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Frim Fram Sauce](../src/openbook/frim_fram_sauce.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 2, 3, 4, 5, 6, 7, 10, 12, 13, 14, 15, 16, 18, 20, 21, 22, 23, 25, 26, 27, 29, 30, 31, 32, 34, 36, 37, 38, 39; Notice; Index |
| [From A Distance](../src/openbook/from_a_distance.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [From Here To Eternity](../src/openbook/from_here_to_eternity.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 32; Notice; Index; Ties: 32 |
| [Full Moon And Empty Arms](../src/openbook/full_moon_and_empty_arms.ly.tera) | Initial 328 | M, S, B | Spacing: 3, 7, 13, 19, 23, 31; Notice |
| [Fun To Be Fooled](../src/openbook/fun_to_be_fooled.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Fungii Mama](../src/openbook/fungii_mama.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: segno at 1, coda at 24, coda at 26; Ties: 12 |
| [Funny girl](../src/openbook/funny_girl.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [G. I. Jive](../src/openbook/g_i_jive.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Gentle On My Mind](../src/openbook/gentle_on_my_mind.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 4; Notice; Page; Endings: 34 |
| [Georgy Girl](../src/openbook/georgy_girl.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 36; Notice; Page; Ties: 26 |
| [Get Happy](../src/openbook/get_happy.ly.tera) | Initial 328 | M, S, B | Spacing: 33 |
| [Get Me to the Church on Time](../src/openbook/get_me_to_the_church_on_time.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Get Out And Get Under The Moon](../src/openbook/get_out_and_get_under_the_moon.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 4, 12, 16, 20, 28, 32, 44; Notice; Index |
| [Get Out Those Old Records](../src/openbook/get_out_those_old_records.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Gigi](../src/openbook/gigi.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Gimme A Little Kiss, Will Ya, Huh?](../src/openbook/gimme_a_little_kiss_will_ya_huh.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Gingerbread Boy](../src/openbook/gingerbread_boy.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Girl Of My Dreams (I Love You)](../src/openbook/girl_of_my_dreams_i_love_you.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 24, 34; Notice; Page |
| [Girls Just Want to Have Fun](../src/openbook/girls_just_want_to_have_fun.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: segno at 5, "To Coda" at 12, "D.S. al Coda" at 31, coda at 32 |
| [Give Me the Simple Life](../src/openbook/give_me_the_simple_life.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Give My Regards To Broadway](../src/openbook/give_my_regards_to_broadway.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Glad To Be Unhappy](../src/openbook/glad_to_be_unhappy.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 23; Notice; Page |
| [God Rest Ye Merry, Gentlemen](../src/openbook/god_rest_ye_merry_gentlemen.ly.tera) | Initial 328 | M, S, B | - |
| [Going My Way](../src/openbook/going_my_way.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Golden Earrings](../src/openbook/golden_earrings.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Golliwog's Cakewalk](../src/openbook/golliwog_s_cakewalk.ly.tera) | Initial 328 | M, S, B | - |
| [Gonna Build A Mountain](../src/openbook/gonna_build_a_mountain.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Good Luck Charm](../src/openbook/good_luck_charm.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Good morning](../src/openbook/good_morning.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Good Morning Heartache](../src/openbook/good_morning_heartache.ly.tera) | Initial 328 | M, S, B | Spacing: 8 |
| [Goodbye](../src/openbook/goodbye.ly.tera) | Initial 328 | M, S, B | Spacing: 18; Notice |
| [Goodnight My Love](../src/openbook/goodnight_my_love.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Goodnight Sweetheart](../src/openbook/goodnight_sweetheart.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Goody Goody](../src/openbook/goody_goody.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Granada](../src/openbook/granada.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 81, 82, 83; Notice; Index |
| [Great Balls of Fire](../src/openbook/great_balls_of_fire.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 11 |
| [Great Day](../src/openbook/great_day.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Green Eyes](../src/openbook/green_eyes.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 24, 32; Notice; Page |
| [Gregory is Here](../src/openbook/gregory_is_here.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 23 |
| [Groove Merchant](../src/openbook/groove_merchant.ly.tera) | Initial 328 | M, S, B | Notice |
| [Guantanamera](../src/openbook/guantanamera.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 21; Notice; Page; Route: to coda at 7, coda at 21 |
| [Guess I'll Hang My Tears Out To Dry](../src/openbook/guess_ill_hang_my_tears_out_to_dry.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 4, 12, 28; Notice; Page |
| [Guys And Dolls](../src/openbook/guys_and_dolls.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 24, 34; Notice; Page |
| [Gypsy In My Soul](../src/openbook/gypsy_in_my_soul.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Hands Across The Table](../src/openbook/hands_across_the_table.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Happiness Is A Thing Called Joe](../src/openbook/happiness_is_a_thing_called_joe.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 17; Notice; Page |
| [Happy Days Are Here Again](../src/openbook/happy_days_are_here_again.ly.tera) | Initial 328 | M, S, B | Route: segno at 3, Fine at 19 |
| [Happy Holiday](../src/openbook/happy_holiday.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Harbor Lights](../src/openbook/harbor_lights.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Hard Times Come Again No More](../src/openbook/hard_times_come_again_no_more.ly.tera) | Initial 328 | M, S, B | - |
| [Haunted Ballroom](../src/openbook/haunted_ballroom.ly.tera) | Initial 328 | M, S, B | Notice; Route: Fine at 8, D.C. at 24 |
| [Hava Nagilah](../src/openbook/hava_nagilah.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: "Fine" at 8, "D.C. al Fine" at 32; Ties: 3 |
| [Have You Ever Been Lonely](../src/openbook/have_you_ever_been_lonely.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 12, 16, 24, 32, 34; Notice; Page; Endings: 32 |
| [Have You Looked Into Your Heart](../src/openbook/have_you_looked_into_your_heart.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Have Yourself A Merry Little Christmas](../src/openbook/have_yourself_a_merry_little_christmas.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [He Was Too Good To Me](../src/openbook/he_was_too_good_to_me.ly.tera) | Initial 328 | M, S, B | Spacing: 6, 16, 20, 23, 25, 27, 32, 36, 39, 40, 45; Notice |
| [Heartaches](../src/openbook/heartaches.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Heat Wave](../src/openbook/heat_wave.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Heaven Can Wait](../src/openbook/heaven_can_wait.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 7, 15, 16, 20, 24, 32, 33; Notice; Index; Endings: 31 |
| [Helena Polka](../src/openbook/helena_polka.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Hello! Ma Baby](../src/openbook/hello_ma_baby.ly.tera) | Initial 328 | M, S, B | - |
| [Hello, Goodbye](../src/openbook/hello_goodbye.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Here In My Arms](../src/openbook/here_in_my_arms.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Here Lies Love](../src/openbook/here_lies_love.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Here There and Everywhere](../src/openbook/here_there_and_everywhere.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 4, 6, 19; Notice; Page |
| [Hey Good Lookin'](../src/openbook/hey_good_lookin.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Hey there](../src/openbook/hey_there.ly.tera) | Initial 328 | M, S, B | Route: to coda at 5, coda at 17 |
| [Hey, Look Me Over](../src/openbook/hey_look_me_over.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Hi-Lili Hi-Lo](../src/openbook/hi_lili_hi_lo.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [High Hopes](../src/openbook/high_hopes.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 12 |
| [High Noon](../src/openbook/high_noon.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Hindustan](../src/openbook/hindustan.ly.tera) | Initial 328 | M, S, B | - |
| [Hokey Pokey](../src/openbook/hokey_pokey.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Hold Me](../src/openbook/hold_me.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Home](../src/openbook/home.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 1, 2, 3, 4, 30, 31, 32; Notice; Page; Route: segno at 13, to coda at 21, D.S. at 33, coda at 34 |
| [Honey](../src/openbook/honey.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 14; Notice; Page |
| [Hound Dog](../src/openbook/hound_dog.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [House Of Blue Lights](../src/openbook/house_of_blue_lights.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [House of Jade](../src/openbook/house_of_jade.ly.tera) | Initial 328 | M, S, B | Notice |
| [How About You](../src/openbook/how_about_you.ly.tera) | Initial 328 | M, S, B | Notice; Endings: 50 |
| [How Am I To Know](../src/openbook/how_am_i_to_know.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [How Are Things in Glocca Morra?](../src/openbook/how_are_things_in_glocca_morra.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 2, 4, 8, 10, 12, 19; Notice; Page |
| [How Can You Mend A Broken Heart](../src/openbook/how_can_you_mend_a_broken_heart.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 25 |
| [How Come You Do Me Like You Do?](../src/openbook/how_come_you_do_me_like_you_do.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [How Deep Is Your Love](../src/openbook/how_deep_is_your_love.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [How Do You Keep The Music Playing](../src/openbook/how_do_you_keep_the_music_playing.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 16; Notice; Page |
| [How Green Was My Valley](../src/openbook/how_green_was_my_valley.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 8; Ties: 26 |
| [How Long Has This Been Going On?](../src/openbook/how_long_has_this_been_going_on.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 10, 14, 18 |
| [How My Heart Sings](../src/openbook/how_my_heart_sings.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: segno at 2, "To Coda" at 9, "D.S. al Coda" at 25, coda at 26 |
| [How Soon](../src/openbook/how_soon.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [How To Handle A Woman](../src/openbook/how_to_handle_a_woman.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [How You Gonna Keep 'Em Down On The Farm?](../src/openbook/how_you_gonna_keep_em_down_on_the_farm.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Hurt So Bad](../src/openbook/hurt_so_bad.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Hymn To Freedom](../src/openbook/hymn_to_freedom.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 32; Notice; Index |
| [I Ain't Gonna Give Nobody None Of My Jelly Roll](../src/openbook/i_aint_gonna_give_nobody_none_of_my_jelly_roll.ly.tera) | Initial 328 | M, S, B | - |
| [I Ain't Got Nobody](../src/openbook/i_aint_got_nobody.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 23, 24, 31, 47, 49; Notice; Page |
| [I Ain't Got Nothin' But The Blues](../src/openbook/i_aint_got_nothin_but_the_blues.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 16, 34; Notice; Page |
| [I Apologise](../src/openbook/i_apologise.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I Can Dream, Can't I?](../src/openbook/i_can_dream_cant_i.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [I Can't Begin To Tell You](../src/openbook/i_cant_begin_to_tell_you.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 9, 16, 32, 34; Notice; Index; Endings: 32; Ties: 35 |
| [I Can't Believe That You're in Love with Me](../src/openbook/i_cant_believe_that_youre_in_love_with_me.ly.tera) | Initial 328 | M, S, B | - |
| [I Can't Help It](../src/openbook/i_cant_help_it.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I Can't Stop Loving You](../src/openbook/i_cant_stop_loving_you.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 32 |
| [I Could Have Told You](../src/openbook/i_could_have_told_you.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 34; Notice; Index; Endings: 32 |
| [I Couldn't Sleep A Wink Last Night](../src/openbook/i_couldnt_sleep_a_wink_last_night.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I Didn't Know About You](../src/openbook/i_didnt_know_about_you.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 15, 16 |
| [I Don't See Me In Your Eyes Anymore](../src/openbook/i_dont_see_me_in_your_eyes_anymore.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Don't Want To Walk Without You](../src/openbook/i_dont_want_to_walk_without_you.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 28; Notice; Index |
| [I Double Dare You](../src/openbook/i_double_dare_you.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I Feel A Song Comin' On](../src/openbook/i_feel_a_song_comin_on.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 2, 15, 18, 30, 42; Notice; Index |
| [I Found A Million Dollar Baby (in a Five and Ten Cent Store)](../src/openbook/i_found_a_million_dollar_baby_in_a_five_and_ten_cent_store.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I Get A Kick Out Of You](../src/openbook/i_get_a_kick_out_of_you.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 15, 20, 27, 52; Notice |
| [I Get Along Without You Very Well](../src/openbook/i_get_along_without_you_very_well.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I Get Ideas](../src/openbook/i_get_ideas.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Got A Right To Sing the Blues](../src/openbook/i_got_a_right_to_sing_the_blues.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [I Got It Bad And That Ain't Good](../src/openbook/i_got_it_bad_and_that_aint_good.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 5, 24, 32; Notice; Page |
| [I Got the Sun in the Mornin'](../src/openbook/i_got_the_sun_in_the_mornin.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Ties: 1, 9, 10, 15, 16, 23 |
| [I Guess I'll Have To Change My Plan](../src/openbook/i_guess_ill_have_to_change_my_plan.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I Guess I'll Have To Dream The Rest](../src/openbook/i_guess_ill_have_to_dream_the_rest.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 22, 26, 40, 44; Notice; Index |
| [I Had The Craziest Dream](../src/openbook/i_had_the_craziest_dream.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 25; Notice; Page |
| [I Hadn't Anyone Till You](../src/openbook/i_hadnt_anyone_till_you.ly.tera) | Initial 328 | M, S, B | - |
| [I Have But One Heart](../src/openbook/i_have_but_one_heart.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 19; Notice; Index |
| [I Have Dreamed](../src/openbook/i_have_dreamed.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [I Hear A Dream](../src/openbook/i_hear_a_dream.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 13, 37; Notice; Index |
| [I Hear a Rhapsody](../src/openbook/i_hear_a_rhapsody.ly.tera) | Initial 328 | M, S, B | Spacing: 21 |
| [I Hear Music](../src/openbook/i_hear_music.ly.tera) | Initial 328 | M, S, B | Notice |
| [I Heard You Cried Last Night (And So Did I)](../src/openbook/i_heard_you_cried_last_night_and_so_did_i.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [I Just Want To Make Love To You](../src/openbook/i_just_want_to_make_love_to_you.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [I Know That You Know](../src/openbook/i_know_that_you_know.ly.tera) | Initial 328 | M, S, B | - |
| [I Know Why (and so do you)](../src/openbook/i_know_why_and_so_do_you.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I Left My Heart At The Stage Door Canteen](../src/openbook/i_left_my_heart_at_the_stage_door_canteen.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 15, 47, 49; Notice; Index |
| [I Like The Likes Of You](../src/openbook/i_like_the_likes_of_you.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [I Love A Piano](../src/openbook/i_love_a_piano.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Love You And Don't You Forget It](../src/openbook/i_love_you_and_dont_you_forget_it.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 30, "D.C. al Coda" at 66, "Coda" at 67 |
| [I Married An Angel](../src/openbook/i_married_an_angel.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I may be wrong](../src/openbook/i_may_be_wrong.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I Never Has Seen Snow](../src/openbook/i_never_has_seen_snow.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 44, 45, 50, 51; Notice; Index; Ties: 9, 43 |
| [I Only Have Eyes For You](../src/openbook/i_only_have_eyes_for_you.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 8, 53; Notice |
| [I Remember It Well](../src/openbook/i_remember_it_well.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: Fine at 32 |
| [I Remember You](../src/openbook/i_remember_you.ly.tera) | Initial 328 | M, S, B | Spacing: 23, 35, 36, 37, 38; Notice |
| [I Say A Little Prayer](../src/openbook/i_say_a_little_prayer.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [I Surrender, Dear](../src/openbook/i_surrender_dear.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 20, 24, 32; Notice |
| [I Talk To The Trees](../src/openbook/i_talk_to_the_trees.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I Thought About You](../src/openbook/i_thought_about_you.ly.tera) | Initial 328 | M, S, B | Spacing: 8; Notice |
| [I Told Ya I Love Ya Now Get Out](../src/openbook/i_told_ya_i_love_ya_now_get_out.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 57, 58; Notice; Page |
| [I Understand](../src/openbook/i_understand.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 8, 32; Notice; Index |
| [I Used To Be Color Blind](../src/openbook/i_used_to_be_color_blind.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Walk A Little Faster](../src/openbook/i_walk_a_little_faster.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I Wanna Be Around](../src/openbook/i_wanna_be_around.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 24, 32; Notice; Page |
| [I Wanna Be Loved](../src/openbook/i_wanna_be_loved.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 34; Notice; Index |
| [I Wanna Be Loved by You](../src/openbook/i_wanna_be_loved_by_you.ly.tera) | Initial 328 | M, S, B, V, E, P | Route: Fine at 9, D.C. at 18 |
| [I Want A Girl](../src/openbook/i_want_a_girl.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 35; Notice; Page |
| [I Want A Little Girl](../src/openbook/i_want_a_little_girl.ly.tera) | Initial 328 | M, S, B | Notice |
| [I Want to Be Happy](../src/openbook/i_want_to_be_happy.ly.tera) | Initial 328 | M, S, B | Spacing: 23, 24, 31, 32 |
| [I Want You, I Need You, I Love You](../src/openbook/i_want_you_i_need_you_i_love_you.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [I Was Doing All Right](../src/openbook/i_was_doing_all_right.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I Whistle A Happy Tune](../src/openbook/i_whistle_a_happy_tune.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [I Will Say Goodbye](../src/openbook/i_will_say_goodbye.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Will Survive](../src/openbook/i_will_survive.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [I Wish I Didn't Love You So](../src/openbook/i_wish_i_didnt_love_you_so.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 1, 3, 5, 7, 9, 11, 13, 15, 25, 27, 31; Notice; Page; Endings: 31 |
| [I Wish I Knew](../src/openbook/i_wish_i_knew.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 40; Notice; Page |
| [I Wish I Knew How It Would Feel To Be Free](../src/openbook/i_wish_i_knew_how_it_would_feel_to_be_free.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [I Wish I Were In Love Again](../src/openbook/i_wish_i_were_in_love_again.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 17; Notice; Page |
| [I Wished On The Moon](../src/openbook/i_wished_on_the_moon.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 5, 21; Notice; Page |
| [I Won't Cry Anymore](../src/openbook/i_wont_cry_anymore.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Won't Send Roses](../src/openbook/i_wont_send_roses.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [I Wonder What's Become Of Sally](../src/openbook/i_wonder_whats_become_of_sally.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Wonder Where My Baby Is Tonight](../src/openbook/i_wonder_where_my_baby_is_tonight.ly.tera) | Initial 328 | M, S, B | - |
| [I Wonder Who's Kissing Her Now](../src/openbook/i_wonder_whos_kissing_her_now.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I Write the Songs](../src/openbook/i_write_the_songs.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [I'd Climb The Highest Mountain](../src/openbook/id_climb_the_highest_mountain.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [I'll Be Home For Christmas](../src/openbook/ill_be_home_for_christmas.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [I'll Build A Stairway To Paradise](../src/openbook/ill_build_a_stairway_to_paradise.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 16, 17; Notice; Page |
| [I'll Buy That Dream](../src/openbook/ill_buy_that_dream.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I'll Dance At Your Wedding](../src/openbook/ill_dance_at_your_wedding.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 36 |
| [I'll Never Fall In Love Again](../src/openbook/ill_never_fall_in_love_again.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I'll Never Say Never Again](../src/openbook/ill_never_say_never_again.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 16; Notice; Index |
| [I'll Never Stop Loving You](../src/openbook/ill_never_stop_loving_you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 5, 6, 24; Notice; Page |
| [I'll See You Again](../src/openbook/ill_see_you_again.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I'll See You In My Dreams](../src/openbook/ill_see_you_in_my_dreams.ly.tera) | Initial 328 | M, S, B | - |
| [I'll String Along With You](../src/openbook/ill_string_along_with_you.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I'm A Fool To Want You](../src/openbook/im_a_fool_to_want_you.ly.tera) | Initial 328 | M, S, B | Spacing: 16; Notice |
| [I'm All Smiles](../src/openbook/im_all_smiles.ly.tera) | Initial 328 | M, S, B | - |
| [I'm Always Chasing Rainbows](../src/openbook/im_always_chasing_rainbows.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 20, 27; Notice; Page |
| [I'm an Old Cowhand](../src/openbook/im_an_old_cowhand.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I'm confessin'](../src/openbook/im_confessin.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I'm Forever Blowing Bubbles](../src/openbook/im_forever_blowing_bubbles.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [I'm Getting Sentimental Over You](../src/openbook/im_getting_sentimental_over_you.ly.tera) | Initial 328 | M, S, B | - |
| [I'm Getting Tired So I Can Sleep](../src/openbook/im_getting_tired_so_i_can_sleep.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I'm Gonna Live Till I Die](../src/openbook/im_gonna_live_till_i_die.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I'm In the Mood for Love](../src/openbook/im_in_the_mood_for_love.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 18, 24; Notice |
| [I'm Just A Lucky So And So](../src/openbook/im_just_a_lucky_so_and_so.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [I'm Just Wild About Harry](../src/openbook/im_just_wild_about_harry.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I'm Looking Over A Four Leaf Clover](../src/openbook/im_looking_over_a_four_leaf_clover.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I'm Making Believe](../src/openbook/im_making_believe.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I'm Nobody's Baby](../src/openbook/im_nobodys_baby.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 6; Notice; Index; Endings: 32 |
| [I'm Putting All My Eggs In One Basket](../src/openbook/im_putting_all_my_eggs_in_one_basket.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 18, 26 |
| [I'm Stepping Out With A Memory Tonight](../src/openbook/im_stepping_out_with_a_memory_tonight.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I'm Through With Love](../src/openbook/im_through_with_love.ly.tera) | Initial 328 | M, S, B | Spacing: 9, 17 |
| [I'm Walking Behind You](../src/openbook/im_walking_behind_you.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [I'm Yours](../src/openbook/im_yours.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [I've Found a New Baby](../src/openbook/ive_found_a_new_baby.ly.tera) | Initial 328 | M, S, B | - |
| [I've Got A Crush On You](../src/openbook/ive_got_a_crush_on_you.ly.tera) | Initial 328 | M, S, B | Spacing: 9, 18, 19 |
| [I've Got a Gal In Kalamazoo](../src/openbook/ive_got_a_gal_in_kalamazoo.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 11; Notice; Index |
| [I've Got Five Dollars](../src/openbook/ive_got_five_dollars.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 24, 33, 34; Notice; Index |
| [I've Got My Love To Keep me Warm](../src/openbook/ive_got_my_love_to_keep_me_warm.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 16, 19, 27, 42, 44; Notice; Page; Route: segno at 2, D.S. at 43, Fine at 44 |
| [I've Got The World On  A String](../src/openbook/ive_got_the_world_on_a_string.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 16; Notice |
| [I've Never Been In Love Before](../src/openbook/ive_never_been_in_love_before.ly.tera) | Initial 328 | M, S, B | Spacing: 2, 3, 8, 9, 10, 18, 20, 21, 25, 26, 27; Notice |
| [I've Told Ev'ry Little Star](../src/openbook/ive_told_evry_little_star.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Ida (Sweet As Apple Cider)](../src/openbook/ida_sweet_as_apple_cider.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Idaho](../src/openbook/idaho.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [If](../src/openbook/if.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "To Coda" at 16, coda at 26 |
| [If (They Made Me A King)](../src/openbook/if_they_made_me_a_king.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 16, 31, 32, 33; Notice; Page; Endings: 31 |
| [If He Walked Into My Life](../src/openbook/if_he_walked_into_my_life.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [If I Could Be With You (One Hour Tonight)](../src/openbook/if_i_could_be_with_you_one_hour_tonight.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [If I Didn't Care](../src/openbook/if_i_didnt_care.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 2, 4, 18, 20; Notice; Index |
| [If I Fell](../src/openbook/if_i_fell.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [If I Give My Heart To You](../src/openbook/if_i_give_my_heart_to_you.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [If I Had A Hammer](../src/openbook/if_i_had_a_hammer.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [If I Had You](../src/openbook/if_i_had_you.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 8, 16, 24, 31, 33 |
| [If I Love Again](../src/openbook/if_i_love_again.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [If I Loved You](../src/openbook/if_i_loved_you.ly.tera) | Initial 328 | M, S, B | Notice |
| [If I Ruled The World](../src/openbook/if_i_ruled_the_world.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [If I Should Lose You](../src/openbook/if_i_should_lose_you.ly.tera) | Initial 328 | M, S, B | Spacing: 16, 32; Notice |
| [If I Were A Rich Man (from Fiddler On The Roof)](../src/openbook/if_i_were_a_rich_man_from_fiddler_on_the_roof.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 1, coda at 7, D.S. at 37, coda at 38 |
| [If My Friends Could See Me Now](../src/openbook/if_my_friends_could_see_me_now.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [If This Isn't Love](../src/openbook/if_this_isnt_love.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [If You Are But A Dream](../src/openbook/if_you_are_but_a_dream.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 23 |
| [If You Go](../src/openbook/if_you_go.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [If You Knew Susie](../src/openbook/if_you_knew_susie.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [If You Love Me, Really Love Me](../src/openbook/if_you_love_me_really_love_me.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [If You Never Come To Me](../src/openbook/if_you_never_come_to_me.ly.tera) | Initial 328 | M, S, B | Notice |
| [If You Were The Only Girl In The World](../src/openbook/if_you_were_the_only_girl_in_the_world.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [In A Mellow Tone](../src/openbook/in_a_mellow_tone.ly.tera) | Initial 328 | M, S, B | - |
| [In Apple Blossom Time](../src/openbook/in_apple_blossom_time.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [In Love in Vain](../src/openbook/in_love_in_vain.ly.tera) | Initial 328 | M, S, B | Notice |
| [In the Chapel In The Moonlight](../src/openbook/in_the_chapel_in_the_moonlight.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [In the Cool, Cool, Cool Of The Evening](../src/openbook/in_the_cool_cool_cool_of_the_evening.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 17; Notice; Page |
| [In the Wee Small Hours of the Morning](../src/openbook/in_the_wee_small_hours_of_the_morning.ly.tera) | Initial 328 | M, S, B | Spacing: 9, 13, 15 |
| [Indian Love Call](../src/openbook/indian_love_call.ly.tera) | Initial 328 | M, S, B | - |
| [Indian Summer](../src/openbook/indian_summer.ly.tera) | Initial 328 | M, S, B | Notice |
| [Innamorata (Sweetheart)](../src/openbook/innamorata_sweetheart.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 16, 33; Notice; Index |
| [Interlude](../src/openbook/interlude.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Interplay](../src/openbook/interplay.ly.tera) | Initial 328 | M, S, B | Notice |
| [Is It True What They Say About Dixie](../src/openbook/is_it_true_what_they_say_about_dixie.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Isfahan](../src/openbook/isfahan.ly.tera) | Initial 328 | M, S, B | Notice |
| [Isle Of Capri](../src/openbook/isle_of_capri.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Isn't It A Pity](../src/openbook/isnt_it_a_pity.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 6, 12, 30, 47, 48; Notice; Page |
| [Isn't She Lovely](../src/openbook/isnt_she_lovely.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Isn't This A Lovely Day](../src/openbook/isnt_this_a_lovely_day.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Israel](../src/openbook/israel.ly.tera) | Initial 328 | M, S, B | Notice |
| [Istanbul](../src/openbook/istanbul.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [It Ain't What You Do (It's The Way That You Do It)](../src/openbook/it_aint_what_you_do_its_the_way_that_you_do_it.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 17, 31, 33, 41; Notice; Index |
| [It All Depends On You](../src/openbook/it_all_depends_on_you.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 7, 15, 16, 31; Notice; Page; Endings: 31 |
| [It Can't Be Wrong](../src/openbook/it_cant_be_wrong.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [It Could Happen To You](../src/openbook/it_could_happen_to_you.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 12, 24, 28, 31, 33; Notice |
| [It Had Better Be Tonight (Meglio Stasera)](../src/openbook/it_had_better_be_tonight_meglio_stasera.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 55 |
| [It Had To Be You](../src/openbook/it_had_to_be_you.ly.tera) | Initial 328 | M, S, B | Spacing: 2, 4, 8, 12, 18, 20, 24, 32, 34 |
| [It Happened In Monterey](../src/openbook/it_happened_in_monterey.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 9, 13, 32; Notice; Index; Endings: 32 |
| [It Looks Like Rain In Cherry Blossom Lane](../src/openbook/it_looks_like_rain_in_cherry_blossom_lane.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [It Must Be Him](../src/openbook/it_must_be_him.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [It Only Happens When I Dance With You](../src/openbook/it_only_happens_when_i_dance_with_you.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 35; Notice; Page |
| [It Only Takes A Moment](../src/openbook/it_only_takes_a_moment.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 2, to coda at 31, D.S. at 49, coda at 50 |
| [It Started All Over Again](../src/openbook/it_started_all_over_again.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [It Was A Very Good Year](../src/openbook/it_was_a_very_good_year.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [It Was Written in the Stars](../src/openbook/it_was_written_in_the_stars.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 4, 8, 13, 16, 21; Notice; Page |
| [It's A Great Day For The Irish](../src/openbook/its_a_great_day_for_the_irish.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [It's A Lovely Day Today](../src/openbook/its_a_lovely_day_today.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 32; Notice; Page |
| [It's a Lovely Day Tomorrow](../src/openbook/its_a_lovely_day_tomorrow.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [It's A Most Unusual Day](../src/openbook/its_a_most_unusual_day.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [It's A Pity To Say Goodnight](../src/openbook/its_a_pity_to_say_goodnight.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 7 |
| [It's A Sin To Tell A Lie](../src/openbook/its_a_sin_to_tell_a_lie.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [It's A Wonderful World](../src/openbook/its_a_wonderful_world.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 12, 16; Notice; Index |
| [It's Almost Tomorrow](../src/openbook/its_almost_tomorrow.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 10 |
| [It's Always You](../src/openbook/its_always_you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 5, 13, 29; Notice; Page |
| [It's Been A Long Long Time](../src/openbook/its_been_a_long_long_time.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 12; Notice; Page |
| [It's Been So Long](../src/openbook/its_been_so_long.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [It's De-lovely](../src/openbook/its_de_lovely.ly.tera) | Initial 328 | M, S, B | - |
| [It's Easy To Remember](../src/openbook/its_easy_to_remember.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 35; Notice; Page |
| [It's Impossible](../src/openbook/its_impossible.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [It's Nice To Go Trav'ling](../src/openbook/its_nice_to_go_travling.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 24, 48; Notice; Index |
| [It's Only Make Believe](../src/openbook/its_only_make_believe.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [It's So Peaceful In The Country](../src/openbook/its_so_peaceful_in_the_country.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Ties: 20, 21 |
| [It's You Or No One](../src/openbook/its_you_or_no_one.ly.tera) | Initial 328 | M, S, B | Spacing: 31; Notice |
| [J'attendrai](../src/openbook/jattendrai.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Ja-Da](../src/openbook/ja_da.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 8, 16 |
| [Jardin d'Hiver](../src/openbook/jardin_dhiver.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Java Jive](../src/openbook/java_jive.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 22, 23 |
| [Jazz Baby](../src/openbook/jazz_baby.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Jealous](../src/openbook/jealous.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 8 |
| [Jealousy (Jalousie)](../src/openbook/jealousy_jalousie.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 1, 9 |
| [Jeanie with the Light Brown Hair](../src/openbook/jeanie_with_the_light_brown_hair.ly.tera) | Initial 328 | M, S, B | - |
| [Jeannine, I Dream Of Lilac Time](../src/openbook/jeannine_i_dream_of_lilac_time.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Jeepers Creepers](../src/openbook/jeepers_creepers.ly.tera) | Initial 328 | M, S, B | Notice |
| [Jelly Roll](../src/openbook/jelly_roll.ly.tera) | Initial 328 | M, S, B | Notice |
| [Jezebel](../src/openbook/jezebel.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 9, 13, 19, 20, 21, 30 |
| [Jingle Bells](../src/openbook/jingle_bells.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Jive Samba](../src/openbook/jive_samba.ly.tera) | Initial 328 | M, S, B | Notice; Route: segno at 5, coda at 21, D.S. at 21, coda at 22 |
| [Johnny Come Lately](../src/openbook/johnny_come_lately.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Joy Spring](../src/openbook/joy_spring.ly.tera) | Initial 328 | M, S, B | Notice |
| [Joy To The World](../src/openbook/joy_to_the_world.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Jubilee Stomp](../src/openbook/jubilee_stomp.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [JuJu](../src/openbook/juju.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Jump Monk](../src/openbook/jump_monk.ly.tera) | Initial 328 | M, S, B | Notice |
| [June in January](../src/openbook/june_in_january.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 21, 32, 34; Notice; Page |
| [Just A Closer Walk With Thee](../src/openbook/just_a_closer_walk_with_thee.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Just A Gigolo](../src/openbook/just_a_gigolo.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Just A Girl That Men Forget](../src/openbook/just_a_girl_that_men_forget.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 64 |
| [Just a Little Lovin'](../src/openbook/just_a_little_lovin.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Just Like A Butterfly That's Caught In The Rain](../src/openbook/just_like_a_butterfly_thats_caught_in_the_rain.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Just Squeeze Me](../src/openbook/just_squeeze_me.ly.tera) | Initial 328 | M, S, B | - |
| [Just The Way You Are](../src/openbook/just_the_way_you_are.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: segno at 89, "voice tacet on D.S." at 89, coda at 100, "D.S. al Coda" at 106, coda at 107, "Coda" at 107 |
| [Just You, Just Me](../src/openbook/just_you_just_me.ly.tera) | Initial 328 | M, S, B | Spacing: 18 |
| [K-K-K-Katy](../src/openbook/k_k_k_katy.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 20, 24; Notice; Page |
| [Keep It a Secret](../src/openbook/keep_it_a_secret.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Killing Me Softly](../src/openbook/killing_me_softly.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [King Of The Road](../src/openbook/king_of_the_road.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: Fine at 16, D.C. at 25 |
| [Kiss Me Again](../src/openbook/kiss_me_again.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 37 |
| [Kiss Of Fire](../src/openbook/kiss_of_fire.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Kiss the Boys Goodbye](../src/openbook/kiss_the_boys_goodbye.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 6 |
| [Kisses Sweeter Than Wine](../src/openbook/kisses_sweeter_than_wine.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 18 |
| [L-O-V-E](../src/openbook/l_o_v_e.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [La Cachila](../src/openbook/la_cachila.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [La Comparsa](../src/openbook/la_comparsa.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [La Cumparsita](../src/openbook/la_cumparsita.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: "(fine)" at 18, "D.C.alfine" at 34 |
| [La Gloria Eres Tu](../src/openbook/la_gloria_eres_tu.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: segno at 5, "FINE" at 39, "D.S. al Fine" at 40 |
| [La Javanaise](../src/openbook/la_javanaise.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 22 |
| [La Paloma](../src/openbook/la_paloma.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [La vie en rose](../src/openbook/la_vie_en_rose.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 14, 26, 27; Notice; Page |
| [Lady](../src/openbook/lady.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: segno at 3, "To Coda" at 16, "D.S. al Coda" at 24, coda at 26 |
| [Lady Of Spain](../src/openbook/lady_of_spain.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Lady Sings The Blues](../src/openbook/lady_sings_the_blues.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 32; Notice; Page |
| [Lady, Play Your Mandolin](../src/openbook/lady_play_your_mandolin.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 20 |
| [Lambeth Walk](../src/openbook/lambeth_walk.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 19, 25, 43 |
| [Last Night On The Back Porch](../src/openbook/last_night_on_the_back_porch.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Last Night When We Were Young](../src/openbook/last_night_when_we_were_young.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Lazy River](../src/openbook/lazy_river.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Lazybones](../src/openbook/lazybones.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Le Temps des Cerises](../src/openbook/le_temps_des_cerises.ly.tera) | Initial 328 | M, S, B | - |
| [Lean Baby](../src/openbook/lean_baby.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Learnin' The Blues](../src/openbook/learnin_the_blues.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 56; Notice; Page |
| [Leave Me Alone](../src/openbook/leave_me_alone.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Leaving on a Jet Plane](../src/openbook/leaving_on_a_jet_plane.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Lester Leaps In](../src/openbook/lester_leaps_in.ly.tera) | Initial 328 | M, S, B | Notice |
| [Let A Smile Be Your Umbrella](../src/openbook/let_a_smile_be_your_umbrella.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Let It Be Me](../src/openbook/let_it_be_me.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 21; Notice; Index |
| [Let Me Call You Sweetheart](../src/openbook/let_me_call_you_sweetheart.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Let Me Entertain You](../src/openbook/let_me_entertain_you.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 7, 38; Notice; Page |
| [Let Me Go Lover](../src/openbook/let_me_go_lover.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Let Me Sing and I'm Happy](../src/openbook/let_me_sing_and_im_happy.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14, 18, 19, 22, 23, 24, 25, 26, 27, 28, 29, 30; Notice; Page |
| [Let The Rest Of The World Go By](../src/openbook/let_the_rest_of_the_world_go_by.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Let's Do It (Let's Fall in Love)](../src/openbook/lets_do_it_lets_fall_in_love.ly.tera) | Initial 328 | M, S, B | - |
| [Let's Face The Music And Dance](../src/openbook/lets_face_the_music_and_dance.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 13, 55, 56, 57; Notice; Page |
| [Let's Get Lost](../src/openbook/lets_get_lost.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 25, 42; Notice; Page |
| [Let's Misbehave](../src/openbook/lets_misbehave.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 16, 32, 34; Notice; Index |
| [Let's Take An Old Fashioned Walk](../src/openbook/lets_take_an_old_fashioned_walk.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Let's Take the Long Way Home](../src/openbook/lets_take_the_long_way_home.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Like A Lover](../src/openbook/like_a_lover.ly.tera) | Initial 328 | M, S, B | Notice |
| [Limehouse Blues](../src/openbook/limehouse_blues.ly.tera) | Initial 328 | M, S, B | - |
| [Lipstick On Your Collar](../src/openbook/lipstick_on_your_collar.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Listen Here](../src/openbook/listen_here.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 30; Notice; Page |
| [Little Arrows](../src/openbook/little_arrows.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "D.S.a.Coda" at 48; Endings: 45 |
| [Little B's Poem](../src/openbook/little_bs_poem.ly.tera) | Initial 328 | M, S, B | Notice |
| [Little Green Apples](../src/openbook/little_green_apples.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Little Rootie Tootie](../src/openbook/little_rootie_tootie.ly.tera) | Initial 328 | M, S, B | Notice |
| [Little White Lies](../src/openbook/little_white_lies.ly.tera) | Initial 328 | M, S, B | Spacing: 33 |
| [Little Willie Leaps](../src/openbook/little_willie_leaps.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Liza (All the Clouds'll Roll Away)](../src/openbook/liza_all_the_cloudsll_roll_away.ly.tera) | Initial 328 | M, S, B | Spacing: 15, 16, 18, 22, 26, 30, 34, 35, 38, 39, 46, 50 |
| [Lollipops And Roses](../src/openbook/lollipops_and_roses.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 15, coda at 16, "D.C. al Coda" at 32, coda at 33, "Coda" at 33 |
| [Lonnie's Lament](../src/openbook/lonnies_lament.ly.tera) | Initial 328 | M, S, B, A, E | Notice |
| [Look To The Rainbow](../src/openbook/look_to_the_rainbow.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Look To Your Heart](../src/openbook/look_to_your_heart.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 35; Notice; Index |
| [Lookin' For Love](../src/openbook/lookin_for_love.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Lost](../src/openbook/lost.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: segno at 17, to coda at 24, D.S. at 39, coda at 40 |
| [Lotus Blossom](../src/openbook/lotus_blossom.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Louise](../src/openbook/louise.ly.tera) | Initial 328 | M, S, B | Spacing: 16 |
| [Love Changes Everything](../src/openbook/love_changes_everything.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 19 |
| [Love In Bloom](../src/openbook/love_in_bloom.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 31 |
| [Love Is A Many Splendored Thing](../src/openbook/love_is_a_many_splendored_thing.ly.tera) | Initial 328 | M, S, B | - |
| [Love Is Blue](../src/openbook/love_is_blue.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Love Is Just Around The Corner](../src/openbook/love_is_just_around_the_corner.ly.tera) | Initial 328 | M, S, B | Spacing: 6, 14, 32; Notice |
| [Love Is The Sweetest Thing](../src/openbook/love_is_the_sweetest_thing.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 24; Notice; Page |
| [Love Is The Tender Trap](../src/openbook/love_is_the_tender_trap.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 24; Notice; Index |
| [Love Letters](../src/openbook/love_letters.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 12, 16, 24, 31; Notice; Page |
| [Love Letters In The Sand](../src/openbook/love_letters_in_the_sand.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Love Look Away](../src/openbook/love_look_away.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Love Makes The World Go Round](../src/openbook/love_makes_the_world_go_round.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Love Me Or Leave Me](../src/openbook/love_me_or_leave_me.ly.tera) | Initial 328 | M, S, B | Spacing: 15, 24, 32, 33 |
| [Love Me Tender](../src/openbook/love_me_tender.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Love Of My Life](../src/openbook/love_of_my_life.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 24, 32; Notice; Index |
| [Love Story](../src/openbook/love_story.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Love With the Proper Stranger](../src/openbook/love_with_the_proper_stranger.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 18, 26; Notice; Index |
| [Love You Madly](../src/openbook/love_you_madly.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Love, You Didn't Do Right By Me](../src/openbook/love_you_didnt_do_right_by_me.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 15, 29; Notice; Index |
| [Lovely Hula Hands](../src/openbook/lovely_hula_hands.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Lovely Lady](../src/openbook/lovely_lady.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Lovely To Look At](../src/openbook/lovely_to_look_at.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 15; Notice; Page |
| [Lover](../src/openbook/lover.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Lover, Come Back To Me](../src/openbook/lover_come_back_to_me.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Lucky to Be Me](../src/openbook/lucky_to_be_me.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Lulu's Back in Town](../src/openbook/lulus_back_in_town.ly.tera) | Initial 328 | M, S, B | Spacing: 17; Notice |
| [Ma he's making eyes at me](../src/openbook/ma_hes_making_eyes_at_me.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Ma première guitare](../src/openbook/ma_premiere_guitare.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [MacNamara's Band](../src/openbook/macnamaras_band.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Mad About Him, Sad Without Him,](../src/openbook/mad_about_him_sad_without_him.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 12; Notice; Page |
| [Magic Is The Moonlight](../src/openbook/magic_is_the_moonlight.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 12, 24, 32, 34; Notice; Page |
| [Mairzy Doats](../src/openbook/mairzy_doats.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Make Believe](../src/openbook/make_believe.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Make It Easy On Yourself](../src/openbook/make_it_easy_on_yourself.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Make The World Go Away](../src/openbook/make_the_world_go_away.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Make The World Your Own](../src/openbook/make_the_world_your_own.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Makin' Whoopee](../src/openbook/makin_whoopee.ly.tera) | Initial 328 | M, S, B | Spacing: 19; Route: segno at 2 |
| [Mala Femmena](../src/openbook/mala_femmena.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 15; Notice; Page |
| [Mam'selle](../src/openbook/mamselle.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Mamacita](../src/openbook/mamacita.ly.tera) | Initial 328 | M, S, B | - |
| [Mambo Inn](../src/openbook/mambo_inn.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Mame](../src/openbook/mame.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 7, 16, 35, 36; Notice; Page; Ties: 22 |
| [Manana](../src/openbook/manana.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 24; Ties: 23 |
| [Mandy](../src/openbook/mandy.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 5, to coda at 15, D.S. at 27, coda at 28 |
| [Manhattan Serenade](../src/openbook/manhattan_serenade.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 16, 28, 31, 32, 33; Notice; Index; Endings: 31 |
| [Manoir De Mes Rêves](../src/openbook/manoir_de_mes_reves.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Marcheta](../src/openbook/marcheta.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Maria](../src/openbook/maria.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Maria Elena](../src/openbook/maria_elena.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 24, 32; Notice; Page; Endings: 32 |
| [Marie](../src/openbook/marie.ly.tera) | Initial 328 | M, S, B | - |
| [Marta](../src/openbook/marta.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Mary Lou](../src/openbook/mary_lou.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Mas Que Nada](../src/openbook/mas_que_nada.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Massachusetts (The Lights Went Out)](../src/openbook/massachusetts_the_lights_went_out.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Matchmaker](../src/openbook/matchmaker.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [May You Always](../src/openbook/may_you_always.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Maybe](../src/openbook/maybe.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 7, 23, 31; Notice; Index |
| [Maybe This Time](../src/openbook/maybe_this_time.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 32, 36, 49; Notice; Index |
| [Maybe You'll Be There](../src/openbook/maybe_youll_be_there.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 9, 11, 13, 15, 17, 19, 21, 23, 35, 37, 39, 41, 42; Notice; Index |
| [Me And My Shadow](../src/openbook/me_and_my_shadow.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Meet Me Tonight In Dreamland](../src/openbook/meet_me_tonight_in_dreamland.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Meet The Flintstones](../src/openbook/meet_the_flintstones.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Mele Kalikimaka](../src/openbook/mele_kalikimaka.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Melody Of Love](../src/openbook/melody_of_love.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Memories](../src/openbook/memories.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 4; Notice; Page |
| [Memphis Blues](../src/openbook/memphis_blues.ly.tera) | Initial 328 | M, S, B | - |
| [Michelle](../src/openbook/michelle.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 38; Notice; Page; Route: segno at 13, to coda at 22, coda at 28 |
| [Midnight Mood](../src/openbook/midnight_mood.ly.tera) | Initial 328 | M, S, B | Notice; Route: Fine at 23 |
| [Midnight Train to Georgia](../src/openbook/midnight_train_to_georgia.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: segno at 16, "To Coda" at 31, "D.S. al Coda" at 47, coda at 48 |
| [Mimi](../src/openbook/mimi.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Mind If I Make Love To You](../src/openbook/mind_if_i_make_love_to_you.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Minnie the Moocher](../src/openbook/minnie_the_moocher.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Minority](../src/openbook/minority.ly.tera) | Initial 328 | M, S, B | Notice |
| [Minuano (Six Eight)](../src/openbook/minuano_six_eight.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "To Coda" at 25, coda at 27 |
| [Misirlou](../src/openbook/misirlou.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Miss Otis Regrets](../src/openbook/miss_otis_regrets.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Miss You](../src/openbook/miss_you.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Mission: Impossible Theme](../src/openbook/mission_impossible_theme.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Mister Sandman](../src/openbook/mister_sandman.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Misterioso](../src/openbook/misterioso.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Miyako](../src/openbook/miyako.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Mo' Better Blues](../src/openbook/mo_better_blues.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 6, 14; Notice; Index |
| [Moment to Moment](../src/openbook/moment_to_moment.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Moments Like This](../src/openbook/moments_like_this.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Moments To Remember](../src/openbook/moments_to_remember.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Mona Lisa](../src/openbook/mona_lisa.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 5; Notice; Page |
| [Monk's Dream](../src/openbook/monks_dream.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Monk's Mood](../src/openbook/monks_mood.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 22 |
| [Moon and Sand](../src/openbook/moon_and_sand.ly.tera) | Initial 328 | M, S, B | Spacing: 1, 5, 7, 8, 15, 19, 29, 31, 32, 39, 40 |
| [Moon Over Miami](../src/openbook/moon_over_miami.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 20, 24; Notice; Page |
| [Moon Song](../src/openbook/moon_song.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Moondance](../src/openbook/moondance.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Moonlight And Shadows](../src/openbook/moonlight_and_shadows.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 31 |
| [Moonlight Becomes You](../src/openbook/moonlight_becomes_you.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 7, 8, 15, 33; Notice; Page |
| [Moonlight Savings Time](../src/openbook/moonlight_savings_time.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Moonlight Serenade](../src/openbook/moonlight_serenade.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 6, 7, 14, 18, 27, 28, 34; Notice; Page |
| [Morning](../src/openbook/morning.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Mother Machree](../src/openbook/mother_machree.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Mountain Greenery](../src/openbook/mountain_greenery.ly.tera) | Initial 328 | M, S, B | - |
| [Mr Wonderful](../src/openbook/mr_wonderful.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Mr. Lucky](../src/openbook/mr_lucky.ly.tera) | Initial 328 | M, S, B | - |
| [Music Makers](../src/openbook/music_makers.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Music! Music! Music!](../src/openbook/music_music_music.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Music, Maestro, Please](../src/openbook/music_maestro_please.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 16 |
| [Muskrat Ramble](../src/openbook/muskrat_ramble.ly.tera) | Initial 328 | M, S, B | - |
| [My Baby Just Cares For Me](../src/openbook/my_baby_just_cares_for_me.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 23, 28, 31 |
| [My Blue Heaven](../src/openbook/my_blue_heaven.ly.tera) | Initial 328 | M, S, B | - |
| [My Bonnie Lies over the Ocean](../src/openbook/my_bonnie_lies_over_the_ocean.ly.tera) | Initial 328 | M, S, B | - |
| [My Buddy](../src/openbook/my_buddy.ly.tera) | Initial 328 | M, S, B | - |
| [My Cup Runneth Over](../src/openbook/my_cup_runneth_over.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [My Darling, My Darling](../src/openbook/my_darling_my_darling.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [My Future Just Passed](../src/openbook/my_future_just_passed.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 16, 20, 24; Notice; Index |
| [My Girl](../src/openbook/my_girl.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 45; Notice; Page |
| [My Heart Cries For You](../src/openbook/my_heart_cries_for_you.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [My Heart Stood Still](../src/openbook/my_heart_stood_still.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 15, 24, 31, 32 |
| [My Heart Tells Me](../src/openbook/my_heart_tells_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [My Ideal](../src/openbook/my_ideal.ly.tera) | Initial 328 | M, S, B | Spacing: 6, 12, 28 |
| [My Kind Of Girl](../src/openbook/my_kind_of_girl.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 62, 66; Notice; Index |
| [My Kind of Town](../src/openbook/my_kind_of_town.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [My Life](../src/openbook/my_life.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [My Little Brown Book](../src/openbook/my_little_brown_book.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [My Love, Forgive Me](../src/openbook/my_love_forgive_me.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 16, 24, 32, 40, 48, 50; Notice; Page |
| [My Mammy](../src/openbook/my_mammy.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [My Man](../src/openbook/my_man.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 30 |
| [My Mother's Eyes](../src/openbook/my_mothers_eyes.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 7, 15, 16, 20, 24; Notice; Index |
| [My Old Flame](../src/openbook/my_old_flame.ly.tera) | Initial 328 | M, S, B | Notice |
| [My Own True Love](../src/openbook/my_own_true_love.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 2, 4, 6, 8, 10, 12, 14, 16, 26, 28, 30, 32, 33; Notice; Page |
| [My Reverie](../src/openbook/my_reverie.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 36; Notice; Index; Endings: 35 |
| [My Silent Love](../src/openbook/my_silent_love.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 7, 8, 16, 20, 24, 31, 32, 33; Notice; Page |
| [My Way](../src/openbook/my_way.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [My Wild Irish Rose](../src/openbook/my_wild_irish_rose.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Ménilmontant](../src/openbook/menilmontant.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 4, 8, 32, 36 |
| [Nagasaki](../src/openbook/nagasaki.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Nancy](../src/openbook/nancy.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Ne Me Quitte Pas](../src/openbook/ne_me_quitte_pas.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Near You](../src/openbook/near_you.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Never Let Me Go](../src/openbook/never_let_me_go.ly.tera) | Initial 328 | M, S, B | Spacing: 27; Notice |
| [Never Never Will I Marry](../src/openbook/never_never_will_i_marry.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Route: segno at 9, coda at 24, "To Coda last time" at 24, "D.S." at 32, coda at 33, "Coda" at 33 |
| [Never On Sunday](../src/openbook/never_on_sunday.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: Fine at 19, D.S. at 35 |
| [Nice 'N' Easy](../src/openbook/nice_n_easy.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 15, 16, 24, 31, 35, 36, 37; Notice |
| [Night Train](../src/openbook/night_train.ly.tera) | Initial 328 | M, S, B | Notice; Route: D.C. at 32, Fine at 44 |
| [Nightmare](../src/openbook/nightmare.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 36; Notice; Page |
| [Nina Never Knew](../src/openbook/nina_never_knew.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 12, 16; Notice; Index |
| [No Love No Nothin'](../src/openbook/no_love_no_nothin.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [No Me Esqueca](../src/openbook/no_me_esqueca.ly.tera) | Initial 328 | M, S, B | - |
| [No Moe](../src/openbook/no_moe.ly.tera) | Initial 328 | M, S, B | Notice |
| [No One But You](../src/openbook/no_one_but_you.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 32; Ties: 25 |
| [No Other Love](../src/openbook/no_other_love.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [No Two People](../src/openbook/no_two_people.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [No. 1 Green Street](../src/openbook/no_1_green_street.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 3, 5, 13; Notice; Index |
| [Nobody But You](../src/openbook/nobody_but_you.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 5, 7, 10, 12, 13, 20, 25, 26, 27, 28; Notice; Index; Endings: 59 |
| [Nobody Does It Better](../src/openbook/nobody_does_it_better.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 18, to coda at 23, D.S. at 27, coda at 28 |
| [Nobody Else but Me](../src/openbook/nobody_else_but_me.ly.tera) | Initial 328 | M, S, B | Notice |
| [Nobody Knows TheTrouble I've Seen](../src/openbook/nobody_knows_thetrouble_ive_seen.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Nobody Knows You When You're Down and Out](../src/openbook/nobody_knows_you_when_youre_down_and_out.ly.tera) | Initial 328 | M, S, B | - |
| [Nobody's Heart](../src/openbook/nobodys_heart.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 1, Fine at 34, D.S. at 66 |
| [Nobody's Sweetheart](../src/openbook/nobodys_sweetheart.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Non Dimenticar](../src/openbook/non_dimenticar.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 6 |
| [Norwegian Wood](../src/openbook/norwegian_wood.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Nostalgia in Times Square](../src/openbook/nostalgia_in_times_square.ly.tera) | Initial 328 | M, S, B | Notice; Endings: 13 |
| [Now It Can Be Told](../src/openbook/now_it_can_be_told.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Nuages](../src/openbook/nuages.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [O Christmas Tree](../src/openbook/o_christmas_tree.ly.tera) | Initial 328 | M, S, B | - |
| [O Sole Mio](../src/openbook/o_sole_mio.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Oh How I Miss You Tonight](../src/openbook/oh_how_i_miss_you_tonight.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Oh My Darling, Clementine](../src/openbook/oh_my_darling_clementine.ly.tera) | Initial 328 | M, S, B | - |
| [Oh My Pa-Pa](../src/openbook/oh_my_pa_pa.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Oh, Johnny! Oh, Johnny! Oh!](../src/openbook/oh_johnny_oh_johnny_oh.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Oh, Lady Be Good!](../src/openbook/oh_lady_be_good.ly.tera) | Initial 328 | M, S, B | Spacing: 31, 33 |
| [Oh, You Crazy Moon](../src/openbook/oh_you_crazy_moon.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 12, 28; Notice; Page |
| [Okie from Muskogee](../src/openbook/okie_from_muskogee.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Oklahoma](../src/openbook/oklahoma.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 39, 47, 51, 56; Notice; Page |
| [Old Cape Cod](../src/openbook/old_cape_cod.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Ole Buttermilk Sky](../src/openbook/ole_buttermilk_sky.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1; Ties: 12 |
| [On A Misty Night](../src/openbook/on_a_misty_night.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 7, 15, 30, 31; Notice; Page; Route: segno at 1, to coda at 28, D.S. at 32, coda at 33 |
| [On and On](../src/openbook/on_and_on.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [On Broadway](../src/openbook/on_broadway.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 4; Notice; Page |
| [On the Alamo](../src/openbook/on_the_alamo.ly.tera) | Initial 328 | M, S, B | - |
| [On The Atchison, Topeka And The Santa Fe](../src/openbook/on_the_atchison_topeka_and_the_santa_fe.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 37 |
| [On The Road Again](../src/openbook/on_the_road_again.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [On The Street Of Dreams](../src/openbook/on_the_street_of_dreams.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 16, 20, 24, 32; Notice; Index |
| [Once in a Lifetime](../src/openbook/once_in_a_lifetime.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Once In A While](../src/openbook/once_in_a_while.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 7, 8, 12, 15, 24, 28, 31; Notice |
| [Once In Love With Amy](../src/openbook/once_in_love_with_amy.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Once Upon A Dream](../src/openbook/once_upon_a_dream.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Once Upon A Time](../src/openbook/once_upon_a_time.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 12, 13, 14; Notice; Index; Endings: 11 |
| [One](../src/openbook/one.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 16; Notice; Page |
| [One Alone](../src/openbook/one_alone.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [One At A Time](../src/openbook/one_at_a_time.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [One Dozen Roses](../src/openbook/one_dozen_roses.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 32 |
| [One For My Baby](../src/openbook/one_for_my_baby.ly.tera) | Initial 328 | M, S, B | Spacing: 5, 13, 21, 25, 29, 37, 45, 49, 53, 56, 59; Notice |
| [One In A Million](../src/openbook/one_in_a_million.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 56; Notice; Page |
| [One Kiss](../src/openbook/one_kiss.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [One Moment Worth Years](../src/openbook/one_moment_worth_years.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [One Night Of Love](../src/openbook/one_night_of_love.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Only five minutes more](../src/openbook/only_five_minutes_more.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Ties: 28, 29, 30 |
| [Only Forever](../src/openbook/only_forever.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Ties: 24, 25 |
| [Only Trust Your Heart](../src/openbook/only_trust_your_heart.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Only You](../src/openbook/only_you.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 2, 13, 18, 32; Notice; Page |
| [Our Day Will Come](../src/openbook/our_day_will_come.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Our Delight](../src/openbook/our_delight.ly.tera) | Initial 328 | M, S, B | Notice |
| [Our Love Affair](../src/openbook/our_love_affair.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 52 |
| [Out Of My Dreams](../src/openbook/out_of_my_dreams.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: Fine at 44, D.C. at 78 |
| [Out of This World](../src/openbook/out_of_this_world.ly.tera) | Initial 328 | M, S, B | - |
| [P. S. I Love You](../src/openbook/p_s_i_love_you.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 28; Notice; Page |
| [Pagan Love Song](../src/openbook/pagan_love_song.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Pannonica](../src/openbook/pannonica.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Papa Loves Mambo](../src/openbook/papa_loves_mambo.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Paper Roses](../src/openbook/paper_roses.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: coda at 38 |
| [Paperback Writer](../src/openbook/paperback_writer.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Paradise](../src/openbook/paradise.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 15; Notice; Index |
| [Paris is a Lonely Town](../src/openbook/paris_is_a_lonely_town.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 24, 43; Notice; Index |
| [Paris Loves Lovers](../src/openbook/paris_loves_lovers.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Parking Lot Blues](../src/openbook/parking_lot_blues.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Pass Me By](../src/openbook/pass_me_by.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Passion Flower](../src/openbook/passion_flower.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Pearly Shells](../src/openbook/pearly_shells.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "Coda" at 26 |
| [Peg O' My Heart](../src/openbook/peg_o_my_heart.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Pennsylvania 6-5000](../src/openbook/pennsylvania_6_5000.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Pennsylvania Polka](../src/openbook/pennsylvania_polka.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Penny Arcade](../src/openbook/penny_arcade.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 8 |
| [Pent-Up House](../src/openbook/pent_up_house.ly.tera) | Initial 328 | M, S, B | Notice |
| [Penthouse Serenade](../src/openbook/penthouse_serenade.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Perfidia](../src/openbook/perfidia.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Petite Fleur](../src/openbook/petite_fleur.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 17, 33, 35, 37, 39; Notice; Page |
| [Phase Dance](../src/openbook/phase_dance.ly.tera) | Initial 328 | M, S, B | Notice |
| [Piano Man](../src/openbook/piano_man.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 89; Notice; Page |
| [Picnic](../src/openbook/picnic.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 2, 3, 10, 11, 16, 26, 27; Notice; Page; Endings: 32 |
| [Pigalle](../src/openbook/pigalle.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Play A Simple Melody](../src/openbook/play_a_simple_melody.ly.tera) | Initial 328 | M, S, B | - |
| [Please](../src/openbook/please.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 7, 15; Notice; Page |
| [Please Be Kind](../src/openbook/please_be_kind.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Please Don't Talk About Me When I'm Gone](../src/openbook/please_dont_talk_about_me_when_im_gone.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 15, 31, 33; Notice; Page |
| [Please Please Me](../src/openbook/please_please_me.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Pocketful of Miracles](../src/openbook/pocketful_of_miracles.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Poetry in Motion](../src/openbook/poetry_in_motion.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Por Una Cabeza](../src/openbook/por_una_cabeza.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 4, 14, 15, 16, 17, 25, 32; Notice; Index; Endings: 32 |
| [Praise The Lord And Pass The Ammunition](../src/openbook/praise_the_lord_and_pass_the_ammunition.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Pretend](../src/openbook/pretend.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Pretty Baby](../src/openbook/pretty_baby.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Pretty Blue Eyes](../src/openbook/pretty_blue_eyes.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Prisoner Of Love](../src/openbook/prisoner_of_love.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 24; Notice; Index |
| [Promise Me You'll Remember](../src/openbook/promise_me_youll_remember.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 1, 1, 2, 3, 3, 4, 4, 5, 5, 6, 7, 7, 8, 8, 9, 9, 10, 11, 11, 12, 13, 14, 14, 14, 15, 15, 15, 16, 16, 17, 17, 17, 18, 19, 19, 19, 20, 21, 21, 21, 22, 22, 23, 24, 24, 25, 25, 26, 27, 27, 28, 28, 29, 29, 30, 31, 31, 32, 32, 49; Notice; Page; Route: segno at 25, "To Coda" at 39, "D.S. al Coda" at 49, coda at 50 |
| [Puff, The Magic Dragon](../src/openbook/puff_the_magic_dragon.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Pussy Cat Dues](../src/openbook/pussy_cat_dues.ly.tera) | Initial 328 | M, S, B | Notice |
| [Put The Blame On Mame](../src/openbook/put_the_blame_on_mame.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 15, 23, 26; Notice; Index; Endings: forward repeat assumed at 1; Ties: 15 |
| [Put Your Arms Around Me, Honey](../src/openbook/put_your_arms_around_me_honey.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Put Your Dreams Away](../src/openbook/put_your_dreams_away.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 4, 41; Notice; Page |
| [Puttin' on the Ritz](../src/openbook/puttin_on_the_ritz.ly.tera) | Initial 328 | M, S, B | Spacing: 16, 23, 31, 48, 49 |
| [Quando, Quando, Quando (Tell Me When)](../src/openbook/quando_quando_quando_tell_me_when.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Que reste-t-il de nos amours?](../src/openbook/que_reste_t_il_de_nos_amours.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 25, 49; Notice; Page |
| [Que Sera, Sera](../src/openbook/que_sera_sera.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Question Mark](../src/openbook/question_mark.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: segno at 2, Fine at 5, D.S. at 14 |
| [Rags To Riches](../src/openbook/rags_to_riches.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 4, 8, 12, 16, 28; Notice; Index |
| [Ragtime Cowboy Joe](../src/openbook/ragtime_cowboy_joe.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Rainbow Connection](../src/openbook/rainbow_connection.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Raindrops](../src/openbook/raindrops.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 13, 28; Notice; Page |
| [Ramblin' Rose](../src/openbook/ramblin_rose.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Rambling Rose](../src/openbook/rambling_rose.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Ready To Take A Chance Again](../src/openbook/ready_to_take_a_chance_again.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 9, 10, 48, 49; Notice; Page; Route: segno at 19, "To Coda" at 27, "D.S. al Coda" at 39, coda at 40 |
| [Recado Bossa](../src/openbook/recado_bossa.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Recorda-Me](../src/openbook/recorda_me.ly.tera) | Initial 328 | M, S, B | Notice |
| [Red Roses for a Blue Lady](../src/openbook/red_roses_for_a_blue_lady.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Release Me](../src/openbook/release_me.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Remember](../src/openbook/remember.ly.tera) | Initial 328 | M, S, B | - |
| [Remind Me](../src/openbook/remind_me.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 2, to coda at 23, D.S. at 41, coda at 42 |
| [Return To Me](../src/openbook/return_to_me.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 16, 32, 34; Notice; Index; Endings: 32 |
| [Return To Sender](../src/openbook/return_to_sender.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 16 |
| [Reverie](../src/openbook/reverie.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Rhinestone Cowboy](../src/openbook/rhinestone_cowboy.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Rhythm-a-Ning](../src/openbook/rhythm_a_ning.ly.tera) | Initial 328 | M, S, B | Notice |
| [Rico Vacilon](../src/openbook/rico_vacilon.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Right Here Waiting](../src/openbook/right_here_waiting.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Rivers of Babylon](../src/openbook/rivers_of_babylon.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Rocky Mountain High](../src/openbook/rocky_mountain_high.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "D.S. al Coda" at 57, coda at 58 |
| [Rocky Top](../src/openbook/rocky_top.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Room Full Of Roses](../src/openbook/room_full_of_roses.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Rosalie](../src/openbook/rosalie.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 34, 36, 38; Notice; Page; Endings: 31 |
| [Rose of Washington Square](../src/openbook/rose_of_washington_square.ly.tera) | Initial 328 | M, S, B | - |
| [Roses Of Picardy](../src/openbook/roses_of_picardy.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 21; Notice; Page |
| [Ruby](../src/openbook/ruby.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Runaway](../src/openbook/runaway.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Runnin' Wild](../src/openbook/runnin_wild.ly.tera) | Initial 328 | M, S, B | - |
| [Russian Lullaby](../src/openbook/russian_lullaby.ly.tera) | Initial 328 | M, S, B | - |
| [S'posin'](../src/openbook/sposin.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Sabor A Mi](../src/openbook/sabor_a_mi.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Samba triste](../src/openbook/samba_triste.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 13 |
| [Sambinha](../src/openbook/sambinha.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [San Antonio Rose](../src/openbook/san_antonio_rose.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [San Fernando Valley](../src/openbook/san_fernando_valley.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [San Francisco](../src/openbook/san_francisco.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 15, 20, 24; Notice; Page |
| [San Francisco Bay Blues](../src/openbook/san_francisco_bay_blues.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Sand In My Shoes](../src/openbook/sand_in_my_shoes.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 1, 2, 4, 11, 26, 37, 38; Notice; Index |
| [Sandu](../src/openbook/sandu.ly.tera) | Initial 328 | M, S, B | Notice; Route: to coda at 10, coda at 28 |
| [Santa Claus Is Coming To Town](../src/openbook/santa_claus_is_coming_to_town.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Santa Lucia](../src/openbook/santa_lucia.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Saturday Night](../src/openbook/saturday_night.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 3, 7, 19, 23, 28; Notice; Index |
| [Save the Last Dance for Me](../src/openbook/save_the_last_dance_for_me.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 66; Notice; Page |
| [Save Your Love For Me](../src/openbook/save_your_love_for_me.ly.tera) | Initial 328 | M, S, B | - |
| [Say It Isn't So](../src/openbook/say_it_isnt_so.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 31; Notice; Page; Endings: 31; Ties: 15 |
| [Say It Over And Over Again](../src/openbook/say_it_over_and_over_again.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Say It With Music](../src/openbook/say_it_with_music.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Scatter-Brain](../src/openbook/scatter_brain.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Scotch and Soda](../src/openbook/scotch_and_soda.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Sealed With a Kiss](../src/openbook/sealed_with_a_kiss.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Secret Love](../src/openbook/secret_love.ly.tera) | Initial 328 | M, S, B | Notice |
| [See See Rider](../src/openbook/see_see_rider.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 19, 20, 23, 24, 25, 26; Notice; Page |
| [See You Later, Alligator](../src/openbook/see_you_later_alligator.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Seems Like Old Times](../src/openbook/seems_like_old_times.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 9, 16, 48, 50; Notice; Page |
| [Self-Portrait in Three Colors](../src/openbook/self_portrait_in_three_colors.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 2, 4, 5, 16, 17; Notice; Page; Ties: 11 |
| [Send In The Clowns](../src/openbook/send_in_the_clowns.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 18; Notice; Page |
| [Sent For You Yesterday](../src/openbook/sent_for_you_yesterday.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 12; Notice; Index |
| [Sentimental Me](../src/openbook/sentimental_me.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Senza Fine](../src/openbook/senza_fine.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [September in the Rain](../src/openbook/september_in_the_rain.ly.tera) | Initial 328 | M, S, B, V, E, P | Spacing: 8, 20 |
| [Serenade In Blue](../src/openbook/serenade_in_blue.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 7, 8, 15, 30; Notice; Page |
| [Serenata](../src/openbook/serenata.ly.tera) | Initial 328 | M, S, B | - |
| [Seventy Six Trombones](../src/openbook/seventy_six_trombones.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Sh-Boom (Life Could Be A Dream)](../src/openbook/sh_boom_life_could_be_a_dream.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Shadow Waltz](../src/openbook/shadow_waltz.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Shadows In The Moonlight](../src/openbook/shadows_in_the_moonlight.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Shall we Dance](../src/openbook/shall_we_dance.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Shangri-La](../src/openbook/shangri_la.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 4, 22, 35; Notice; Index |
| [Shchedryk](../src/openbook/shchedryk.ly.tera) | Initial 328 | M, S, B | - |
| [She](../src/openbook/she.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 9; Notice; Page; Route: segno at 1, "To Coda" at 7, "D.S. al Coda" at 19, coda at 20; Endings: 8 |
| [She Believes In Me](../src/openbook/she_believes_in_me.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [She Loves Me](../src/openbook/she_loves_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [She Reminds Me Of You](../src/openbook/she_reminds_me_of_you.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Sheila](../src/openbook/sheila.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Shine On Harvest Moon](../src/openbook/shine_on_harvest_moon.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Shoe Shine Boy](../src/openbook/shoe_shine_boy.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Should I](../src/openbook/should_i.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Si tu savais](../src/openbook/si_tu_savais.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Siboney](../src/openbook/siboney.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Silhouettes](../src/openbook/silhouettes.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Silver Bells](../src/openbook/silver_bells.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 36 |
| [Silver Dollar](../src/openbook/silver_dollar.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Simone](../src/openbook/simone.ly.tera) | Initial 328 | M, S, B | Notice |
| [Since I Fell For You](../src/openbook/since_i_fell_for_you.ly.tera) | Initial 328 | M, S, B | Spacing: 1, 3, 5, 7, 9, 11, 13, 26, 28, 30, 33 |
| [Since I Met You Baby](../src/openbook/since_i_met_you_baby.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Sing](../src/openbook/sing.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Sing You Sinners](../src/openbook/sing_you_sinners.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Sing, Sing, Sing](../src/openbook/sing_sing_sing.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Singing In The Rain](../src/openbook/singing_in_the_rain.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 32; Notice; Index |
| [Singing The Blues](../src/openbook/singing_the_blues.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 29 |
| [Sixteen Going On Seventeen](../src/openbook/sixteen_going_on_seventeen.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 4, 18; Notice; Page |
| [Skokiaan](../src/openbook/skokiaan.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Sleepy Lagoon](../src/openbook/sleepy_lagoon.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Sleepy Time Gal](../src/openbook/sleepy_time_gal.ly.tera) | Initial 328 | M, S, B | Spacing: 32 |
| [Sleigh Ride](../src/openbook/sleigh_ride.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Slow Hot Wind](../src/openbook/slow_hot_wind.ly.tera) | Initial 328 | M, S, B | Notice |
| [Small Fry](../src/openbook/small_fry.ly.tera) | Initial 328 | M, S, B | Notice |
| [Smile](../src/openbook/smile.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 16, 33; Notice; Page |
| [Smiles](../src/openbook/smiles.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 16, 32; Notice; Page; Endings: 32 |
| [Smilin' Through](../src/openbook/smilin_through.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: segno at 6, "Fine" at 20, "D.S. al Fine" at 37 |
| [Smooch](../src/openbook/smooch.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Snuggled On Your Shoulder](../src/openbook/snuggled_on_your_shoulder.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [So Blue](../src/openbook/so_blue.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [So Danco Samba](../src/openbook/so_danco_samba.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [So Deep Is The Night (aka Tristesse)](../src/openbook/so_deep_is_the_night_aka_tristesse.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [So In Love](../src/openbook/so_in_love.ly.tera) | Initial 328 | M, S, B | - |
| [So Many Stars](../src/openbook/so_many_stars.ly.tera) | Initial 328 | M, S, B | Spacing: 36; Notice |
| [So Rare](../src/openbook/so_rare.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 36; Notice; Page |
| [So What's New](../src/openbook/so_whats_new.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 10; Ties: 18 |
| [Social Call](../src/openbook/social_call.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Soft Lights And Sweet Music](../src/openbook/soft_lights_and_sweet_music.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 17, 31, 32, 35, 36, 51, 52; Notice; Page |
| [Soft Shoe Song](../src/openbook/soft_shoe_song.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Route: segno at 2, "D.S. al Coda" at 17, coda at 18 |
| [Softly, As I Leave You](../src/openbook/softly_as_i_leave_you.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 15, 32; Notice; Page; Endings: 24 |
| [Solamente una Vez](../src/openbook/solamente_una_vez.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 9; Notice; Page; Route: coda at 29, coda at 34 |
| [Some Other Blues](../src/openbook/some_other_blues.ly.tera) | Initial 328 | M, S, B | Notice |
| [Some Other Time](../src/openbook/some_other_time.ly.tera) | Initial 328 | M, S, B | Spacing: 32, 40 |
| [Some Sunday Morning](../src/openbook/some_sunday_morning.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 9; Notice; Index; Route: "To Coda" at 12, "D.C. al Coda" at 24, coda at 25 |
| [Some Sunny Day](../src/openbook/some_sunny_day.ly.tera) | Initial 328 | M, S, B | - |
| [Somebody Else Is Taking My Place](../src/openbook/somebody_else_is_taking_my_place.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Somebody Loves Me](../src/openbook/somebody_loves_me.ly.tera) | Initial 328 | M, S, B | Spacing: 29 |
| [Somebody Stole My Gal](../src/openbook/somebody_stole_my_gal.ly.tera) | Initial 328 | M, S, B | - |
| [Someday](../src/openbook/someday.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Someone to Light up My Life](../src/openbook/someone_to_light_up_my_life.ly.tera) | Initial 328 | M, S, B | - |
| [Someone's Rocking My Dreamboat](../src/openbook/someones_rocking_my_dreamboat.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Something Good](../src/openbook/something_good.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Something I Dreamed Last Night](../src/openbook/something_i_dreamed_last_night.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 16, 18, 20; Notice; Page |
| [Something To Live For](../src/openbook/something_to_live_for.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Something To Remember You By](../src/openbook/something_to_remember_you_by.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 4, 8, 12, 18, 23, 28, 32, 33; Notice; Index; Endings: 31 |
| [Something Wonderful](../src/openbook/something_wonderful.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 41; Notice; Page |
| [Something's Gotta Give](../src/openbook/somethings_gotta_give.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Sometimes I Feel Like a Motherless Child](../src/openbook/sometimes_i_feel_like_a_motherless_child.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Somewhere](../src/openbook/somewhere.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 35 |
| [Somewhere Along The Way](../src/openbook/somewhere_along_the_way.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Somewhere In The Night](../src/openbook/somewhere_in_the_night.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Somewhere, My Love](../src/openbook/somewhere_my_love.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 23 |
| [Song of India](../src/openbook/song_of_india.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 6; Notice; Index |
| [Song Sung Blue](../src/openbook/song_sung_blue.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: "To Coda" at 10, "D.C. al Coda" at 20, coda at 21 |
| [Sonnymoon for Two](../src/openbook/sonnymoon_for_two.ly.tera) | Initial 328 | M, S, B | Notice |
| [Soon](../src/openbook/soon.ly.tera) | Initial 328 | M, S, B | - |
| [Soon It's Gonna Rain](../src/openbook/soon_its_gonna_rain.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 24; Notice; Page |
| [Spanish Eyes](../src/openbook/spanish_eyes.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Speak No Evil](../src/openbook/speak_no_evil.ly.tera) | Initial 328 | M, S, B | Notice |
| [Speak Softly Love (Godfather Love Theme)](../src/openbook/speak_softly_love_godfather_love_theme.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Speedball](../src/openbook/speedball.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Spring Is Here](../src/openbook/spring_is_here.ly.tera) | Initial 328 | M, S, B | Spacing: 33 |
| [St James Infirmary Blues](../src/openbook/st_james_infirmary_blues.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [St. Louis Blues](../src/openbook/st_louis_blues.ly.tera) | Initial 328 | M, S, B | Spacing: 52, 53, 56, 57 |
| [Stairway To The Stars](../src/openbook/stairway_to_the_stars.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 8, 16, 20, 24 |
| [Stand By Me](../src/openbook/stand_by_me.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 48 |
| [Star Spangled Banner](../src/openbook/star_spangled_banner.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Stardreams](../src/openbook/stardreams.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Stars Fell On Alabama](../src/openbook/stars_fell_on_alabama.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 8, 9, 32 |
| [Starting With You](../src/openbook/starting_with_you.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 3 |
| [Stay](../src/openbook/stay.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Stay With Me](../src/openbook/stay_with_me.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Stayin' Alive](../src/openbook/stayin_alive.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 19 |
| [Steppin' Out With My Baby](../src/openbook/steppin_out_with_my_baby.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Sticks](../src/openbook/sticks.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Straight, No Chaser](../src/openbook/straight_no_chaser.ly.tera) | Initial 328 | M, S, B | Notice |
| [Strange Meadowlark](../src/openbook/strange_meadowlark.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Strange Music (from Song Of Norway)](../src/openbook/strange_music_from_song_of_norway.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Ties: 21 |
| [Stranger In Paradise](../src/openbook/stranger_in_paradise.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Stranger On The Shore](../src/openbook/stranger_on_the_shore.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 4, 6, 8, 16, 20, 28, 36, 37; Notice; Page; Ties: 7 |
| [Streets of Laredo](../src/openbook/streets_of_laredo.ly.tera) | Initial 328 | M, S, B | - |
| [Strode Rode](../src/openbook/strode_rode.ly.tera) | Initial 328 | M, S, B | Notice |
| [Strollin'](../src/openbook/strollin.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 1, to coda at 30, D.S. at 33, coda at 34 |
| [Stumbling](../src/openbook/stumbling.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Suddenly It's Spring](../src/openbook/suddenly_its_spring.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Sugar Blues](../src/openbook/sugar_blues.ly.tera) | Initial 328 | M, S, B | - |
| [Suicide is Painless](../src/openbook/suicide_is_painless.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Sultry Serenade](../src/openbook/sultry_serenade.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Summer song](../src/openbook/summer_song.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8; Notice; Index |
| [Summer Wind](../src/openbook/summer_wind.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 31, 47; Notice; Page |
| [Sunday](../src/openbook/sunday.ly.tera) | Initial 328 | M, S, B | - |
| [Sunday in New York](../src/openbook/sunday_in_new_york.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8, 24; Notice; Page |
| [Sunday, Monday or Always](../src/openbook/sunday_monday_or_always.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Sunny](../src/openbook/sunny.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 8; Notice; Page |
| [Sunrise, Sunset](../src/openbook/sunrise_sunset.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Sunshine on My Shoulders](../src/openbook/sunshine_on_my_shoulders.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Superstar](../src/openbook/superstar.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 17, to coda at 23, segno at 35, D.S. at 35, coda at 36 |
| [Suspicion](../src/openbook/suspicion.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 78; Notice; Page |
| [Swanee](../src/openbook/swanee.ly.tera) | Initial 328 | M, S, B | - |
| [Sway](../src/openbook/sway.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Sweet Georgia Bright](../src/openbook/sweet_georgia_bright.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "D.C. al Coda" at 14, "Repeat head in/out After solos, D.C. al coda" at 18, coda at 19 |
| [Sweet Gingerbread Man](../src/openbook/sweet_gingerbread_man.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Route: "Fine" at 20, "D.C. al Fine, no repeat" at 30; Ties: 14 |
| [Sweet Home Alabama](../src/openbook/sweet_home_alabama.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 9; Notice; Page; Route: segno at 27, "D.S." at 42 |
| [Sweet Lorraine](../src/openbook/sweet_lorraine.ly.tera) | Initial 328 | M, S, B | - |
| [Sweetheart Of All My Dreams](../src/openbook/sweetheart_of_all_my_dreams.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Swing 39](../src/openbook/swing_39.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Swingin' Down The Lane](../src/openbook/swingin_down_the_lane.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 24; Notice; Index; Endings: 32 |
| [Swinging On A Star](../src/openbook/swinging_on_a_star.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 9, 19, 27, 29, 30, 32; Notice; Page |
| [Symphony](../src/openbook/symphony.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 7 |
| [Taboo](../src/openbook/taboo.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Take Love Easy](../src/openbook/take_love_easy.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 4, 12, 28; Notice; Index |
| [Take Me In Your Arms](../src/openbook/take_me_in_your_arms.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Take Me Out to the Ball Game](../src/openbook/take_me_out_to_the_ball_game.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 31, forward repeat assumed at 1 |
| [Take My Breath Away](../src/openbook/take_my_breath_away.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: segno at 6, "To Coda" at 23, "D.S. al Coda" at 51, "Coda" at 52 |
| [Takes Two To Tango](../src/openbook/takes_two_to_tango.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Route: segno at 2, "Fine" at 9, "repeat 4 times, thenD.S. al fine" at 17 |
| [Taking A Chance On Love](../src/openbook/taking_a_chance_on_love.ly.tera) | Initial 328 | M, S, B | Spacing: 8 |
| [Tales From The Vienna Woods](../src/openbook/tales_from_the_vienna_woods.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Tangerine](../src/openbook/tangerine.ly.tera) | Initial 328 | M, S, B | Notice |
| [Tarantella](../src/openbook/tarantella.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Tea for Two](../src/openbook/tea_for_two.ly.tera) | Initial 328 | M, S, B | - |
| [Teach Me Tonight](../src/openbook/teach_me_tonight.ly.tera) | Initial 328 | M, S, B | Spacing: 16, 32, 34 |
| [Tears (For Souvenirs)](../src/openbook/tears_for_souvenirs.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Tears in Heaven](../src/openbook/tears_in_heaven.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Tears on My Pillow](../src/openbook/tears_on_my_pillow.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 7, 8, 10; Notice; Page |
| [Teddy Bear](../src/openbook/teddy_bear.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 34, 35; Notice; Page |
| [Temptation](../src/openbook/temptation.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 47 |
| [Ten Cents A Dance](../src/openbook/ten_cents_a_dance.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 16, 20; Notice; Page |
| [Tender Is The Night](../src/openbook/tender_is_the_night.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Tennessee Waltz](../src/openbook/tennessee_waltz.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Endings: 32 |
| [Thank God I'm A Country Boy](../src/openbook/thank_god_im_a_country_boy.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Thank Heaven For Little Girls](../src/openbook/thank_heaven_for_little_girls.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 16, 28; Notice; Page |
| [Thanks A Million](../src/openbook/thanks_a_million.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Thanks For The Memory](../src/openbook/thanks_for_the_memory.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 16, 32, 37; Notice; Page |
| [That Certain Feeling](../src/openbook/that_certain_feeling.ly.tera) | Initial 328 | M, S, B | - |
| [That Lucky Old Sun](../src/openbook/that_lucky_old_sun.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [That Old Black Magic](../src/openbook/that_old_black_magic.ly.tera) | Initial 328 | M, S, B | Notice |
| [That Old Feeling](../src/openbook/that_old_feeling.ly.tera) | Initial 328 | M, S, B | Spacing: 16, 28, 32 |
| [That Old Gang Of Mine](../src/openbook/that_old_gang_of_mine.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [That Ole Devil Called Love](../src/openbook/that_ole_devil_called_love.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 16, 24, 40, 41; Notice; Page |
| [That Sunday (That Summer)](../src/openbook/that_sunday_that_summer.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 9; Notice; Page |
| [That's a Plenty](../src/openbook/thats_a_plenty.ly.tera) | Initial 328 | M, S, B | Route: Fine at 10, D.C. at 26 |
| [That's Amore](../src/openbook/thats_amore.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [That's My Desire](../src/openbook/thats_my_desire.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 32; Notice; Index; Endings: 32 |
| [That's My Weakness Now](../src/openbook/thats_my_weakness_now.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [That's What Friends Are For](../src/openbook/thats_what_friends_are_for.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Anniversary Song](../src/openbook/the_anniversary_song.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 48; Notice; Page; Route: Fine at 33, D.C. at 50 |
| [The Anniversary Waltz](../src/openbook/the_anniversary_waltz.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Band Played On](../src/openbook/the_band_played_on.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 31 |
| [The Best Of Times](../src/openbook/the_best_of_times.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The Best Thing For You](../src/openbook/the_best_thing_for_you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 7, 35; Notice; Page |
| [The Best Things Happen While You're Dancing](../src/openbook/the_best_things_happen_while_youre_dancing.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The Birth of the Blues](../src/openbook/the_birth_of_the_blues.ly.tera) | Initial 328 | M, S, B | Spacing: 20, 34 |
| [The Boy Next Door](../src/openbook/the_boy_next_door.ly.tera) | Initial 328 | M, S, B | Spacing: 32, 33; Notice |
| [The Boys' Night Out](../src/openbook/the_boys_night_out.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 29 |
| [The Burgundy Street Blues](../src/openbook/burgundystreet_blues.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; the imported melody is a different tune, see the Doc part |
| [The Chicken](../src/openbook/the_chicken.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: segno at 5, "Fine" at 16 |
| [The Christmas Waltz](../src/openbook/the_christmas_waltz.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 40; Notice; Page |
| [The Coffee Song](../src/openbook/the_coffee_song.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The Continental](../src/openbook/the_continental.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Dipsy Doodle](../src/openbook/the_dipsy_doodle.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The Entertainer](../src/openbook/the_entertainer.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The Face I Love](../src/openbook/the_face_i_love.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The Flat Foot Floogie](../src/openbook/the_flat_foot_floogie.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Folks Who Live on the Hill](../src/openbook/the_folks_who_live_on_the_hill.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 24; Notice; Page |
| [The Greatest Love Of All](../src/openbook/the_greatest_love_of_all.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Green Leaves Of Summer](../src/openbook/the_green_leaves_of_summer.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The Happy Wanderer](../src/openbook/the_happy_wanderer.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Hard Way](../src/openbook/the_hard_way.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 3, 5, 13, 15, 27, 31, 33, 38; Notice; Index |
| [The Hawaiian Wedding Song](../src/openbook/the_hawaiian_wedding_song.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Heather on the Hill](../src/openbook/the_heather_on_the_hill.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 2, 4, 10, 12, 24, 26, 28, 32; Notice; Page |
| [The Hour Of Parting](../src/openbook/the_hour_of_parting.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The House I Live In](../src/openbook/the_house_i_live_in.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The Impossible Dream](../src/openbook/the_impossible_dream.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The Inch Worm](../src/openbook/the_inch_worm.ly.tera) | Initial 328 | M, S, B | Notice; Route: Fine at 10 |
| [The Irish Washerwoman](../src/openbook/the_irish_washerwoman.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The Japanese Sandman](../src/openbook/the_japanese_sandman.ly.tera) | Initial 328 | M, S, B | - |
| [The Lady's In Love With You](../src/openbook/the_ladys_in_love_with_you.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The Lamplighter's Serenade](../src/openbook/the_lamplighters_serenade.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The Late Late Show](../src/openbook/the_late_late_show.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Little Drummer Boy](../src/openbook/the_little_drummer_boy.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Loco-motion](../src/openbook/the_loco_motion.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Look Of Love](../src/openbook/the_look_of_love.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Love Nest](../src/openbook/the_love_nest.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Lullaby Of Broadway](../src/openbook/the_lullaby_of_broadway.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 29, 30, 37, 38; Notice; Page |
| [The Man on the Flying Trapeze](../src/openbook/the_man_on_the_flying_trapeze.ly.tera) | Initial 328 | M, S, B | - |
| [The Midnight Sun Will Never Set](../src/openbook/the_midnight_sun_will_never_set.ly.tera) | Initial 328 | M, S, B | Spacing: 2, 4, 19, 21; Notice |
| [The Moon Of Manakoora](../src/openbook/the_moon_of_manakoora.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Moon Was Yellow](../src/openbook/the_moon_was_yellow.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 24; Notice; Index |
| [The Moontrane](../src/openbook/the_moontrane.ly.tera) | Initial 328 | M, S, B | Notice |
| [The Most Beautiful Girl in the World](../src/openbook/the_most_beautiful_girl_in_the_world.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The Music Goes Round and Round](../src/openbook/the_music_goes_round_and_round.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The Night Has A Thousand Eyes](../src/openbook/the_night_has_a_thousand_eyes.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The Night Is Young And You're So Beautiful](../src/openbook/the_night_is_young_and_youre_so_beautiful.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8; Notice; Index |
| [The Night We Called It A Day](../src/openbook/the_night_we_called_it_a_day.ly.tera) | Initial 328 | M, S, B | Spacing: 17, 21; Notice |
| [The Odd Couple](../src/openbook/the_odd_couple.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The Old Piano Roll Blues](../src/openbook/the_old_piano_roll_blues.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [The Old Rugged Cross](../src/openbook/the_old_rugged_cross.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The One I Love Belongs To Somebody Else](../src/openbook/the_one_i_love_belongs_to_somebody_else.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The Poor People Of Paris](../src/openbook/the_poor_people_of_paris.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The Rose Tattoo](../src/openbook/the_rose_tattoo.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 50, 51; Notice; Index |
| [The Second Time Around](../src/openbook/the_second_time_around.ly.tera) | Initial 328 | M, S, B | - |
| [The Secret Of Christmas](../src/openbook/the_secret_of_christmas.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 12, 16; Notice; Index |
| [The Simple Life](../src/openbook/the_simple_life.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The Single Petal Of A Rose](../src/openbook/the_single_petal_of_a_rose.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 1, Fine at 16, D.S. at 40 |
| [The Song Is Ended](../src/openbook/the_song_is_ended.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The Sound of Music](../src/openbook/the_sound_of_music.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The South American Way](../src/openbook/the_south_american_way.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The Story Of My Life](../src/openbook/the_story_of_my_life.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [The Stripper](../src/openbook/the_stripper.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 30; Notice; Page; Endings: 29 |
| [The Summer Knows](../src/openbook/the_summer_knows.ly.tera) | Initial 328 | M, S, B | - |
| [The Sweetest Sounds](../src/openbook/the_sweetest_sounds.ly.tera) | Initial 328 | M, S, B | Spacing: 16; Notice |
| [The Sweetheart Of Sigma Chi](../src/openbook/the_sweetheart_of_sigma_chi.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 8, 13, 16, 17, 23, 24, 31, 34; Notice; Page |
| [The Sweetheart Tree](../src/openbook/the_sweetheart_tree.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 32; Notice; Index |
| [The Swingin' Shepherd Blues](../src/openbook/the_swingin_shepherd_blues.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Things I Love](../src/openbook/the_things_i_love.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The Third Man Theme](../src/openbook/the_third_man_theme.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [The Trolley Song](../src/openbook/the_trolley_song.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The Trouble With Hello Is Goodbye](../src/openbook/the_trouble_with_hello_is_goodbye.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 7, 8; Notice; Index |
| [The Twelfth Of Never](../src/openbook/the_twelfth_of_never.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Very Thought Of You](../src/openbook/the_very_thought_of_you.ly.tera) | Initial 328 | M, S, B | Spacing: 13; Notice |
| [The Way He Makes Me Feel](../src/openbook/the_way_he_makes_me_feel.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [The Way We Were](../src/openbook/the_way_we_were.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 39, 41; Notice; Page |
| [The Whiffenpoof Song](../src/openbook/the_whiffenpoof_song.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [The White Cliffs of Dover](../src/openbook/the_white_cliffs_of_dover.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [The White World Of Winter](../src/openbook/the_white_world_of_winter.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 16; Notice; Index |
| [The Wind Beneath My Wings](../src/openbook/the_wind_beneath_my_wings.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [The Windmills Of Your Mind](../src/openbook/the_windmills_of_your_mind.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Ties: 38 |
| [Them There Eyes](../src/openbook/them_there_eyes.ly.tera) | Initial 328 | M, S, B | - |
| [Theme from Ice Castles](../src/openbook/theme_from_ice_castles.ly.tera) | Batch 7 (149) | M, S, B, E | Spacing: 8, 8, 9, 9, 10, 10, 10, 11, 11, 13, 19, 20, 20, 22, 23, 29, 29, 30, 30, 31, 31, 31, 32, 32, 34, 36, 38, 41, 41; Notice; Page; Route: segno at 18; Endings: 12 |
| [Theme From New York, New York](../src/openbook/theme_from_new_york_new_york.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [There Goes My Heart](../src/openbook/there_goes_my_heart.ly.tera) | Initial 328 | M, S, B | Spacing: 12, 32, 34; Notice |
| [There Goes That Song Again](../src/openbook/there_goes_that_song_again.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Ties: 28 |
| [There! I've Said It Again](../src/openbook/there_ive_said_it_again.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 9; Notice; Page |
| [There's A Rainbow 'Round My Shoulder](../src/openbook/theres_a_rainbow_round_my_shoulder.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [There's No Business Like Show Business](../src/openbook/theres_no_business_like_show_business.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [There's No You](../src/openbook/theres_no_you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 24; Notice; Page |
| [They Call The Wind Maria](../src/openbook/they_call_the_wind_maria.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 28; Notice; Index; Endings: 26, 28 |
| [They Say It's Wonderful](../src/openbook/they_say_its_wonderful.ly.tera) | Initial 328 | M, S, B | Spacing: 31; Notice |
| [They're Either Too Young Or Too Old](../src/openbook/theyre_either_too_young_or_too_old.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Things Ain't What They Used to Be](../src/openbook/things_aint_what_they_used_to_be.ly.tera) | Initial 328 | M, S, B | Notice; Route: to coda at 10, D.C. at 24, coda at 25 |
| [Thinking Of You](../src/openbook/thinking_of_you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 1, 9, 16, 23, 25; Notice; Page |
| [This Could Be The Start Of Something Big](../src/openbook/this_could_be_the_start_of_something_big.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [This Funny World](../src/openbook/this_funny_world.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [This Guy's In Love](../src/openbook/this_guys_in_love.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 25; Notice; Page; Ties: 23 |
| [This Heart of Mine](../src/openbook/this_heart_of_mine.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [This I Dig of You](../src/openbook/this_i_dig_of_you.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 8, 24 |
| [This Is All I Ask](../src/openbook/this_is_all_i_ask.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [This Magic Moment](../src/openbook/this_magic_moment.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [This Masquerade](../src/openbook/this_masquerade.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 3, D.S. at 34, coda at 35 |
| [This Nearly Was Mine](../src/openbook/this_nearly_was_mine.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page; Route: "To Coda" at 10, "D.C. al Coda" at 32, coda at 33 |
| [Those Were The Days](../src/openbook/those_were_the_days.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 1, 2, 4, 5, 6; Notice; Page; Endings: 32 |
| [Thou Swell](../src/openbook/thou_swell.ly.tera) | Initial 328 | M, S, B | - |
| [Three Coins In The Fountain](../src/openbook/three_coins_in_the_fountain.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 8, 20, 31, 32, 33, 34; Notice; Page |
| [Three Little Words](../src/openbook/three_little_words.ly.tera) | Initial 328 | M, S, B | - |
| [Through A Long And Sleepless Night](../src/openbook/through_a_long_and_sleepless_night.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index |
| [Ticket To Ride](../src/openbook/ticket_to_ride.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Tiger Rag](../src/openbook/tiger_rag.ly.tera) | Initial 328 | M, S, B | - |
| [Till](../src/openbook/till.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 31, 33; Notice; Page |
| [Till I Waltz Again With You](../src/openbook/till_i_waltz_again_with_you.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Till The End Of Time](../src/openbook/till_the_end_of_time.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Till Then](../src/openbook/till_then.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Till There Was You](../src/openbook/till_there_was_you.ly.tera) | Initial 328 | M, S, B | Notice |
| [Till We Meet Again](../src/openbook/till_we_meet_again.ly.tera) | Initial 328 | M, S, B | - |
| [Time after time](../src/openbook/time_after_time.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Time on My Hands](../src/openbook/time_on_my_hands.ly.tera) | Initial 328 | M, S, B | Spacing: 31, 33 |
| [Time Was](../src/openbook/time_was.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 15, 31; Notice |
| [Tiny Bubbles](../src/openbook/tiny_bubbles.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Tip Toe Through The Tulips With Me](../src/openbook/tip_toe_through_the_tulips_with_me.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [To Each His Own](../src/openbook/to_each_his_own.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [To Life](../src/openbook/to_life.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [To Love Again (From Nocturne in Eb Major)](../src/openbook/to_love_again_from_nocturne_in_eb_major.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [To Love Somebody](../src/openbook/to_love_somebody.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [To You](../src/openbook/to_you.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 15, 16, 32; Notice; Index |
| [Tom Dooley](../src/openbook/tom_dooley.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Tonight](../src/openbook/tonight.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [Too Close For Comfort](../src/openbook/too_close_for_comfort.ly.tera) | Initial 328 | M, S, B | Notice |
| [Too Late Now](../src/openbook/too_late_now.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 8; Notice; Page |
| [Too Marvelous For Words](../src/openbook/too_marvelous_for_words.ly.tera) | Initial 328 | M, S, B | Notice |
| [Too Young](../src/openbook/too_young.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [Too-ra-loo-ra-loo-ral](../src/openbook/too_ra_loo_ra_loo_ral.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Toot, Toot, Tootsie](../src/openbook/toot_toot_tootsie.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 3, 5, 7, 20, 36, 48, 52; Notice; Page |
| [Topsy](../src/openbook/topsy.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 8, 28; Notice; Page |
| [Town Without Pity](../src/openbook/town_without_pity.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Tricotism](../src/openbook/tricotism.ly.tera) | Initial 328 | M, S, B | Notice |
| [Trouble In Mind](../src/openbook/trouble_in_mind.ly.tera) | Initial 328 | M, S, B | - |
| [Trouble Is A Man](../src/openbook/trouble_is_a_man.ly.tera) | Initial 328 | M, S, B | Spacing: 9 |
| [True Blue Lou](../src/openbook/true_blue_lou.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [True Love](../src/openbook/true_love.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Try A Little Tenderness](../src/openbook/try_a_little_tenderness.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 32; Notice; Page |
| [Try To Remember](../src/openbook/try_to_remember.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Tu Mi Delirio](../src/openbook/tu_mi_delirio.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: "D.C." at 43 |
| [Turn Out the Stars](../src/openbook/turn_out_the_stars.ly.tera) | Initial 328 | M, S, B | - |
| [Turn! Turn! Turn!](../src/openbook/turn_turn_turn.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Twilight Time](../src/openbook/twilight_time.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 5, 8, 10; Notice; Page; Route: segno at 1, "To Coda" at 6, "D.S. al Coda" at 18, coda at 19; Endings: 7 |
| [Two Different Worlds](../src/openbook/two_different_worlds.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Two for the Road](../src/openbook/two_for_the_road.ly.tera) | Initial 328 | M, S, B | - |
| [Two Guitars](../src/openbook/two_guitars.ly.tera) | Initial 328 | M, S, B | - |
| [Two Sleepy People](../src/openbook/two_sleepy_people.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 32; Notice; Page |
| [Tzena, Tzena, Tzena](../src/openbook/tzena_tzena_tzena.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Ugly Beauty](../src/openbook/ugly_beauty.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Ukulele Lady](../src/openbook/ukulele_lady.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Under Paris Skies](../src/openbook/under_paris_skies.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: "D.C. al Coda" at 33, coda at 34 |
| [Underneath The Arches](../src/openbook/underneath_the_arches.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Unless It's You](../src/openbook/unless_its_you.ly.tera) | Initial 328 | M, S, B | - |
| [Until It's Time For You To Go](../src/openbook/until_its_time_for_you_to_go.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page; Route: Fine at 16, D.C. at 49 |
| [Up Jumped Spring](../src/openbook/up_jumped_spring.ly.tera) | Initial 328 | M, S, B | Notice |
| [Upper Manhattan Medical Group](../src/openbook/upper_manhattan_medical_group.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: "To Coda" at 23, "D.C. al Coda" at 27, coda at 28 |
| [Viper's Dream](../src/openbook/vipers_dream.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Virgo](../src/openbook/virgo.ly.tera) | Initial 328 | M, S, B | Notice |
| [Vodka](../src/openbook/vodka.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Volare](../src/openbook/volare.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Volver](../src/openbook/volver.ly.tera) | Batch 8 (34) | M, S, B, E | Notice; Index; Route: coda at 37, "D.C. al Coda" at 38, coda at 39 |
| [Wabash Blues](../src/openbook/wabash_blues.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Wait Till the Sun Shines Nellie](../src/openbook/wait_till_the_sun_shines_nellie.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Ties: 25, 32 |
| [Wake The Town And Tell The People](../src/openbook/wake_the_town_and_tell_the_people.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 8 |
| [Wake Up, Little Susie](../src/openbook/wake_up_little_susie.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "D.C. al Coda" at 45, coda at 46; Ties: 11 |
| [Walk On By](../src/openbook/walk_on_by.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Walk Right In](../src/openbook/walk_right_in.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Waltz New](../src/openbook/waltz_new.ly.tera) | Initial 328 | M, S, B | Route: to coda at 31, D.C. at 32, coda at 33 |
| [Waltzing Matilda](../src/openbook/waltzing_matilda.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Warm Valley](../src/openbook/warm_valley.ly.tera) | Initial 328 | M, S, B | - |
| [We Just Couldn't Say Goodbye](../src/openbook/we_just_couldnt_say_goodbye.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [We Need A Little Christmas](../src/openbook/we_need_a_little_christmas.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [We Three (My Echo, My Shadow and Me)](../src/openbook/we_three_my_echo_my_shadow_and_me.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 32; Ties: 30, 31 |
| [We Wish You a Merry Christmas](../src/openbook/we_wish_you_a_merry_christmas.ly.tera) | Initial 328 | M, S, B | - |
| [We'll Be Together Again](../src/openbook/well_be_together_again.ly.tera) | Initial 328 | M, S, B | Spacing: 9, 33; Notice |
| [We'll Meet Again](../src/openbook/well_meet_again.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
| [We're All Alone](../src/openbook/were_all_alone.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [We're In The Money](../src/openbook/were_in_the_money.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [We've Only Just Begun](../src/openbook/weve_only_just_begun.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 13, 17, 19, 20, 21, 22, 23, 24, 25, 36, 37, 38, 39, 40, 41, 42, 43, 44; Notice; Page |
| [Wearing Of The Green](../src/openbook/wearing_of_the_green.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Wedding Bells](../src/openbook/wedding_bells.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Wedding March](../src/openbook/wedding_march.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: segno at 1, "Fine" at 8, "D.S. al Fine" at 16 |
| [Weekend In New England](../src/openbook/weekend_in_new_england.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Route: segno at 10, "Fine" at 20, "D.C. al Fine" at 39 |
| [Weep No More](../src/openbook/weep_no_more.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 25; Notice; Index; Ties: 14 |
| [Well, Did You Evah?](../src/openbook/well_did_you_evah.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [What A Little Moonlight Can Do](../src/openbook/what_a_little_moonlight_can_do.ly.tera) | Initial 328 | M, S, B | Spacing: 10, 58; Notice |
| [What Am I Here For](../src/openbook/what_am_i_here_for.ly.tera) | Initial 328 | M, S, B | - |
| [What Are You Doing New Year's Eve?](../src/openbook/what_are_you_doing_new_years_eve.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 24, 32; Notice; Index |
| [What Are You Doing the Rest of Your Life?](../src/openbook/what_are_you_doing_the_rest_of_your_life.ly.tera) | Initial 328 | M, S, B | Spacing: 43 |
| [What Can I Say After I Say I'm Sorry](../src/openbook/what_can_i_say_after_i_say_im_sorry.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 16; Notice; Index; Endings: 31 |
| [What did I have that I dont have?](../src/openbook/what_did_i_have_that_i_dont_have.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 23; Notice; Page; Route: to coda at 5, D.C. at 24, coda at 25 |
| [What Do You Want To Make Those Eyes At Me For?](../src/openbook/what_do_you_want_to_make_those_eyes_at_me_for.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [What I Did For Love](../src/openbook/what_i_did_for_love.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [What is There to Say](../src/openbook/what_is_there_to_say.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [What Is This Thing Called Love?](../src/openbook/what_is_this_thing_called_love.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 12 |
| [What Now, My Love?](../src/openbook/what_now_my_love.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 20 |
| [What The World Needs Now Is Love](../src/openbook/what_the_world_needs_now_is_love.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [What Will I Tell My Heart](../src/openbook/what_will_i_tell_my_heart.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [What'll I Do?](../src/openbook/whatll_i_do.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [What's The Use Of Wonderin'](../src/openbook/whats_the_use_of_wonderin.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 4, 9, 14, 19, 28, 37, 39; Notice; Index; Endings: forward repeat assumed at 1 |
| [Whatever Lola Wants](../src/openbook/whatever_lola_wants.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [When a Man Loves a Woman](../src/openbook/when_a_man_loves_a_woman.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page; Ties: 2, 10, 13, 27, 32, 40, 46, 53, 61 |
| [When Day Is Done](../src/openbook/when_day_is_done.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [When Did I Fall In Love](../src/openbook/when_did_i_fall_in_love.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [When I Look In Your Eyes](../src/openbook/when_i_look_in_your_eyes.ly.tera) | Initial 328 | M, S, B | Spacing: 7, 8, 15, 23 |
| [When I Lost You](../src/openbook/when_i_lost_you.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [When I Take My Sugar To Tea](../src/openbook/when_i_take_my_sugar_to_tea.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [When I Was Young](../src/openbook/when_i_was_young.ly.tera) | Batch 8 (34) | M, S, B, E | Spacing: 26, 30, 32; Notice; Index |
| [When Irish Eyes Are Smiling](../src/openbook/when_irish_eyes_are_smiling.ly.tera) | Initial 328 | M, S, B | - |
| [When It's Sleepy Time Down South](../src/openbook/when_its_sleepy_time_down_south.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [When lights are low](../src/openbook/when_lights_are_low.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [When October Goes](../src/openbook/when_october_goes.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [When Sunny Gets Blue](../src/openbook/when_sunny_gets_blue.ly.tera) | Initial 328 | M, S, B | Spacing: 5, 9, 13, 17, 29, 33, 34; Notice |
| [When The Red Red Robin](../src/openbook/when_the_red_red_robin.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [When the Saints Go Marching In](../src/openbook/when_the_saints_go_marching_in.ly.tera) | Initial 328 | M, S, B | - |
| [When The Sun Comes Out](../src/openbook/when_the_sun_comes_out.ly.tera) | Initial 328 | M, S, B | Spacing: 36; Notice |
| [When The Swallows Come Back To Capistrano](../src/openbook/when_the_swallows_come_back_to_capistrano.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [When the Wind Was Green](../src/openbook/when_the_wind_was_green.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [When the World Was Young](../src/openbook/when_the_world_was_young.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 34, 36; Notice; Page |
| [When You Wore a Tulip](../src/openbook/when_you_wore_a_tulip.ly.tera) | Initial 328 | M, S, B | - |
| [When You're Smiling](../src/openbook/when_youre_smiling.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 32; Notice; Page |
| [When Your Hair Has Turned To Silver](../src/openbook/when_your_hair_has_turned_to_silver.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Where Are You?](../src/openbook/where_are_you.ly.tera) | Initial 328 | M, S, B | - |
| [Where Do I Begin](../src/openbook/where_do_i_begin.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Where Do You Start](../src/openbook/where_do_you_start.ly.tera) | Batch 5 (100) | M, S, B, E | Notice; Page |
| [Where is Your Heart](../src/openbook/where_is_your_heart.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Where Love Has Gone](../src/openbook/where_love_has_gone.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Where the Blue of the Night](../src/openbook/where_the_blue_of_the_night.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Where the Boys Are](../src/openbook/where_the_boys_are.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Where's That Rainbow](../src/openbook/wheres_that_rainbow.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Whispering](../src/openbook/whispering.ly.tera) | Initial 328 | M, S, B | - |
| [Whispering Grass](../src/openbook/whispering_grass.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Whistle While You Work](../src/openbook/whistle_while_you_work.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [White Christmas](../src/openbook/white_christmas.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 31, 33; Notice; Page |
| [Who Are We To Say](../src/openbook/who_are_we_to_say.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: "To Coda" at 6, coda at 7, "D.C. al Coda" at 31, "Coda" at 33 |
| [Who Cares](../src/openbook/who_cares.ly.tera) | Initial 328 | M, S, B | - |
| [Who's Sorry Now](../src/openbook/whos_sorry_now.ly.tera) | Initial 328 | M, S, B | - |
| [Why Can't You Behave](../src/openbook/why_cant_you_behave.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 12, 28, 44; Notice; Index; Endings: 47 |
| [Why Don't You Do Right](../src/openbook/why_dont_you_do_right.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Why Try To Change Me Now](../src/openbook/why_try_to_change_me_now.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Why Was I Born](../src/openbook/why_was_i_born.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 6, 15, 22; Notice; Page |
| [Wichita Lineman](../src/openbook/wichita_lineman.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page |
| [Wild Is The Wind](../src/openbook/wild_is_the_wind.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 8, 16, 20, 28; Notice; Index |
| [Winter Weather](../src/openbook/winter_weather.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 3, 4, 7, 8, 9, 11, 12, 14, 15, 16; Notice; Index |
| [Winter Wonderland](../src/openbook/winter_wonderland.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Wish You Were Here](../src/openbook/wish_you_were_here.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 16; Notice; Page |
| [Wishing](../src/openbook/wishing.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [With a Song in My Heart](../src/openbook/with_a_song_in_my_heart.ly.tera) | Initial 328 | M, S, B | Spacing: 15, 16, 26, 31 |
| [With Every Breath I Take](../src/openbook/with_every_breath_i_take.ly.tera) | Initial 328 | M, S, B | Notice |
| [With The Wind And The Rain In Your Hair](../src/openbook/with_the_wind_and_the_rain_in_your_hair.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [With These Hands](../src/openbook/with_these_hands.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Without a Song](../src/openbook/without_a_song.ly.tera) | Initial 328 | M, S, B | Spacing: 16, 21 |
| [Wives And Lovers](../src/openbook/wives_and_lovers.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Wonderful Copenhagen](../src/openbook/wonderful_copenhagen.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Wonderful One](../src/openbook/wonderful_one.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [Woody 'n' You](../src/openbook/woody_n_you.ly.tera) | Initial 328 | M, S, B | - |
| [Words](../src/openbook/words.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Would You](../src/openbook/would_you.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Written on the Wind](../src/openbook/written_on_the_wind.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [Wunderbar](../src/openbook/wunderbar.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [Yellow Bird](../src/openbook/yellow_bird.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Yellow Days](../src/openbook/yellow_days.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Yes or No](../src/openbook/yes_or_no.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page; Route: segno at 2, coda at 13, coda at 34 |
| [Yes Sir, That's My Baby](../src/openbook/yes_sir_thats_my_baby.ly.tera) | Initial 328 | M, S, B | - |
| [Yes We Have No Bananas](../src/openbook/yes_we_have_no_bananas.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [Yesterday](../src/openbook/yesterday.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [You](../src/openbook/you.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 7, 15, 16, 41; Notice; Page |
| [You Always Hurt The One You Love](../src/openbook/you_always_hurt_the_one_you_love.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [You And The Night And The Music](../src/openbook/you_and_the_night_and_the_music.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 4, 12, 21, 25, 29; Notice; Page |
| [You Are Beautiful](../src/openbook/you_are_beautiful.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 24, 32, 36; Notice; Page |
| [You Are My Lucky Star](../src/openbook/you_are_my_lucky_star.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [You Are My Sunshine](../src/openbook/you_are_my_sunshine.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [You Are So Beautiful](../src/openbook/you_are_so_beautiful.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [You are the sunshine of my life](../src/openbook/you_are_the_sunshine_of_my_life.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [You Are Too Beautiful](../src/openbook/you_are_too_beautiful.ly.tera) | Initial 328 | M, S, B | Spacing: 4, 8, 12, 15, 16, 24, 28, 31, 32 |
| [You Belong To Me](../src/openbook/you_belong_to_me.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 21; Notice; Index; Ties: 10 |
| [You Belong To My Heart](../src/openbook/you_belong_to_my_heart.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [You Brought A New Kind Of Love To Me](../src/openbook/you_brought_a_new_kind_of_love_to_me.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 16, 34; Notice; Page |
| [You Can Depend On Me](../src/openbook/you_can_depend_on_me.ly.tera) | Batch 1 (200) | M, S, B, E | Spacing: 16; Notice; Page |
| [You Can't Be True Dear](../src/openbook/you_cant_be_true_dear.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [You Do Something to Me](../src/openbook/you_do_something_to_me.ly.tera) | Initial 328 | M, S, B | Spacing: 17, 31, 32 |
| [You Don't Know Me](../src/openbook/you_dont_know_me.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [You Hit The Spot](../src/openbook/you_hit_the_spot.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [You Keep Coming Back Like A Song](../src/openbook/you_keep_coming_back_like_a_song.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index; Endings: 32 |
| [You Leave Me Breathless](../src/openbook/you_leave_me_breathless.ly.tera) | Batch 2 (200) | M, S, B, E | Notice; Page |
| [You Light Up My Life](../src/openbook/you_light_up_my_life.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [You Look Good To Me](../src/openbook/you_look_good_to_me.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 14, 15; Notice; Index |
| [You Make Me Feel Brand New](../src/openbook/you_make_me_feel_brand_new.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [You Make Me Feel So Young](../src/openbook/you_make_me_feel_so_young.ly.tera) | Initial 328 | M, S, B | Spacing: 2, 10, 20, 31, 33 |
| [You Must Believe In Spring](../src/openbook/you_must_believe_in_spring.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 16 |
| [You Must Have Been A Beautiful Baby](../src/openbook/you_must_have_been_a_beautiful_baby.ly.tera) | Batch 5 (100) | M, S, B, E | Spacing: 13; Notice; Page |
| [You Need Hands](../src/openbook/you_need_hands.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Endings: 32 |
| [You Needed Me](../src/openbook/you_needed_me.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "D.S.alCoda" at 38, "Coda" at 39 |
| [You Only Live Twice](../src/openbook/you_only_live_twice.ly.tera) | Batch 6 (200) | M, S, B, E | Spacing: 31; Notice; Index |
| [You Oughta Be In Pictures](../src/openbook/you_oughta_be_in_pictures.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [You Say You Care](../src/openbook/you_say_you_care.ly.tera) | Initial 328 | M, S, B | Notice |
| [You Stepped Out Of A Dream](../src/openbook/you_stepped_out_of_a_dream.ly.tera) | Initial 328 | M, S, B | - |
| [You Took Advantage Of Me](../src/openbook/you_took_advantage_of_me.ly.tera) | Initial 328 | M, S, B | Spacing: 8, 24, 32 |
| [You Were Meant For Me](../src/openbook/you_were_meant_for_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [You Won't See Me](../src/openbook/you_wont_see_me.ly.tera) | Batch 7 (149) | M, S, B, E | Notice; Page; Route: "D.C. al Coda" at 28, coda at 29; Ties: 27 |
| [You'd Be Surprised](../src/openbook/youd_be_surprised.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [You'd Better Love Me](../src/openbook/youd_better_love_me.ly.tera) | Batch 2 (200) | M, S, B, E | Spacing: 16, 21, 24; Notice; Page |
| [You'll Never Know](../src/openbook/youll_never_know.ly.tera) | Initial 328 | M, S, B | - |
| [You're Driving Me Crazy](../src/openbook/youre_driving_me_crazy.ly.tera) | Initial 328 | M, S, B | Spacing: 31, 33 |
| [You're Getting To Be A Habit With Me](../src/openbook/youre_getting_to_be_a_habit_with_me.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [You're Just In Love](../src/openbook/youre_just_in_love.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [You're Laughing At Me](../src/openbook/youre_laughing_at_me.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index |
| [You're Looking At Me](../src/openbook/youre_looking_at_me.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Route: coda at 6, "D.C. al Coda" at 18, coda at 19; Endings: forward repeat assumed at 1 |
| [You're My Thrill](../src/openbook/youre_my_thrill.ly.tera) | Batch 1 (200) | M, S, B, E | Notice; Page |
| [You're Sensational](../src/openbook/youre_sensational.ly.tera) | Batch 6 (200) | M, S, B, E | Notice; Index |
| [You're The Top](../src/openbook/youre_the_top.ly.tera) | Initial 328 | M, S, B | Spacing: 16, 32, 34 |
| [You, My Love](../src/openbook/you_my_love.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 30, 31; Notice; Index; Endings: 31 |
| [Your Cheatin' Heart](../src/openbook/your_cheatin_heart.ly.tera) | Batch 4 (100) | M, S, B, E | Notice; Page |
| [Yours](../src/openbook/yours.ly.tera) | Batch 3 (100) | M, S, B, E | Notice; Page |
| [Yours Is My Heart Alone](../src/openbook/yours_is_my_heart_alone.ly.tera) | Initial 328 | M, S, B | Spacing: 7; Notice |
| [Zing! Went The Strings Of My Heart](../src/openbook/zing_went_the_strings_of_my_heart.ly.tera) | Batch 9 (200) | M, S, B, E | Spacing: 7, 8, 15, 16, 18; Notice; Index; Route: "Fine" at 19, "D.C. al Fine" at 27 |
| [Zip-A-Dee-Doo-Dah](../src/openbook/zip_a_dee_doo_dah.ly.tera) | Batch 9 (200) | M, S, B, E | Notice; Index; Endings: forward repeat assumed at 1 |
