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

## Full run

After the pilot, every remaining Real Book 1-3 title missing from the book was attempted; so far 44 kept and 12 skipped.

| Tune | Location | Uncertain readings |
| --- | --- | --- |
| [A Japanese Waltz](../src/openbook/japanese_waltz.ly.tera) | rbk3:155 | extra vertical lines in bars 3 and 24 read as one bar; bar 24 first note E natural (no accidental, no tie seen) |
| [A Lotus on Irish Streams](../src/openbook/lotus_on_irish_streams.ly.tera) | rbk3:179 | m7-8 tied Bb read; m12 second note Bb; m22-24 high ledger notes |
| [Alanjuneally](../src/openbook/alanjuneally.ly.tera) | rbk3:6 | carried accidentals read as sharps in bars 28/29 and intro bar 8; chord placement mm20-21 by position |
| [Autumn in 3](../src/openbook/autumn_in_3.ly.tera) | rbk3:12 | m4 B7sus4->B change on beat 3 vs 2; carried sharps m17 (gis) and m21 (cis); to-Coda sign position; F△7 under E triad/F△7 simplified |
| [Ballad for Anita](../src/openbook/ballad_for_anita.ly.tera) | rbk3:15 | m5 last note read fis by carry; m18 triplet es-d-es; no D.C. printed though coda sign present; chords on beats 1/3 by position |
| [Better Git It In Your Soul](../src/openbook/better_git_it_in_your_soul.ly.tera) | rbk3:26 | intro repeat sign and To Coda placement; slash bars written as rests; second voice in last bars of held f omitted |
| [Beyond The Bluebird](../src/openbook/beyond_the_bluebird.ly.tera) | rbk3:27 | chord symbols inside triplets (bars 3,15,16) placed by symbol position; original has chords of 2/3 beat; final section repeats first 11 bars then new ending |
| [Blue Daniel](../src/openbook/blue_daniel.ly.tera) | rbk3:28 | 3/4 meter deduced from triplet bars; coda signs and playing order as printed, no D.C. printed; sixteenth rests in bars 3,5,6,13,14 read at 400 dpi |
| [Blues Backstage](../src/openbook/blues_backstage.ly.tera) | rbk3:30 | none uncertain; wavy line from long B flat down to E natural written as glissando; chords in bars 2,4 read as held |
| [Bolivia](../src/openbook/bolivia.ly.tera) | rbk3:31 | 4-bar bass intro vamp omitted, only its last pickup note kept; all bars read at 450 dpi with pitch guides |
| [Bop Boy](../src/openbook/bop_boy.ly.tera) | rbk3:34 | measures 23-24 notes uncertain; faint end repeat sign after bar 24 written as repeat of both choruses; some accidentals read by carry rule |
| [Bop Shop](../src/openbook/bop_shop.ly.tera) | rbk3:32 | m2 Cb vs m26 B natural (same sound); m5/m13 6th note E read as Eb by accidental carry; m9 first note A flat; dense chromatic bebop line, accidentals read by eye |
| [Bossa Rokka](../src/openbook/bossa_rokka.ly.tera) | rbk3:36 | last note of first ending could be A sharp; add9 chord rendering; slash bars written as rests; final F sharp shown in parentheses in book |
| [Bud Powell](../src/openbook/bad_powell.ly.tera) | rbk3:38 | last bar of the head page (bar 20) damaged on the scan, last beat guessed; chords of bars 16 and 18 inferred from label positions; Latin section slash bars written as rests; Swing chorus read from page 2 |
| [Busch-Wacked](../src/openbook/busch_wacked.ly.tera) | rbk3:41 | E in measures 3-4 read as E flat (no sign, key signature); D in measure 22 read as natural; three A sections compared by eye with the first, not re-read note by note |
| [Careful](../src/openbook/careful.ly.tera) | rbk3:45 | dense chromatic accidentals read note by note, each worth checking; second sixteenth of measure 13 read as F sharp; accents not transcribed; double bar after pickup omitted |
| [Chariots](../src/openbook/chariots.ly.tera) | rbk3:49 | scan has closing repeat after section C with unclear start, coda sign before last bar; jump order uncertain; intro/solo slashes written as rests |
| [Compensation](../src/openbook/compensation.ly.tera) | rbk3:55 | bar 16 second (low) voice omitted; slash bars written as rests; chord E maj7#11 prints as lyd; tied whole notes into slash bars written plain |
| [Dacapolypso](../src/openbook/dacapolypso.ly.tera) | rbk3:60 | measure 19 barline split (3+1 beats) merged, first two notes may be 16th+dotted 8th; several chord positions off-beat guesses; possible D.C. unmarked; accents/dynamics omitted |
| [Don't Ask Why](../src/openbook/dont_ask_why.ly.tera) | rbk3:66 | measure 10 second 16th read as Ab (no natural sign); measure 23 8th and half may be tied; several off-beat chord positions guessed; two coda signs only marked; accents omitted |
| [Don't Ever Go Away](../src/openbook/dont_ever_go_away.ly.tera) | rbk3:67 | measure 2 third note of the beamed run (D vs Eb) read from a small scan; measures 14,18,22 beamed runs read stepwise |
| [Don't Look Back](../src/openbook/dont_look_back.ly.tera) | rbk3:68 | measure 28 middle note F vs G; measures 21-25 dotted-quarter pitches read from crop; road map (coda sign before 1st ending, coda after 2nd ending) kept in written order |
| [Eternal Triangle](../src/openbook/eternal_triangle.ly.tera) | rbk3:79 | harmonized passages (bars 7-10, 25-26) top voice only; bars 3-4 of second half and bar 14-17 rhythms; chord positions in endings |
| [Father](../src/openbook/father.ly.tera) | rbk3:84 | last-bar rhythm, F-sharp in bar 4, chord positions within bars, ties across systems |
| [Favela](../src/openbook/favela.ly.tera) | rbk3:85 | Bm7/Bb7/Ebmaj7 chord positions, coda slash rhythm, final bar of line 3 |
| [Freight Trane](../src/openbook/freight_trane.ly.tera) | rbk3:88 | bar 12/coda: coda sign wording not printed; m5 tie f' into triplet and fes' in m6 read as printed; articulation dashes/dots omitted |
| [French Waltz](../src/openbook/french_waltz.ly.tera) | rbk3:89 | grace-note pitches in bars 4,12,29,39,41,43 from tiny noteheads; bar 17 (2nd ending) tie from bar 15 not engraved; Em(maj7) in bar 2 |
| [Friday the 13th](../src/openbook/friday_the_13th.ly.tera) | rbk3:90 | style marking printed 'Ned Bright' read as Med. Bright; 1st X parenthesised pickup notes kept as plain notes with text |
| [From Now On](../src/openbook/from_now_on.ly.tera) | rbk3:91 | Latin interlude placement unclear (written after tune); all pitches read with pitch grid, no uncertain bars |
| [From the Heart](../src/openbook/from_the_heart.ly.tera) | rbk3:92 | bars 37-42 melody staff absent (bass section), written as rests; bar 6 last note C vs E in bar 2; chord anticipations written one per bar; coda signs unexplained |
| [Funkallero](../src/openbook/funkallero.ly.tera) | rbk3:96 | bar 9 two-note chords and bar 15 four-note cluster: only top note kept; solo-only parenthesised chords omitted; chord beats in bars 10-12 best reading; coda signs unexplained |
| [Got a Match?](../src/openbook/got_a_match.ly.tera) | rbk3:103 | bar 12 last two notes (a' g') unclear; bars 14-16 two-note chords: top note only; staccato/accents omitted |
| [Hot House](../src/openbook/hot_house.ly.tera) | rbk3:113 | A-naturals after A-flat read as A-flat (m5,11,23,29); m18 and m21 final G read as G-flat; m24 first note read as quarter; m20 first note E-flat |
| [I Need You Here](../src/openbook/i_need_you_here.ly.tera) | rbk3:122 | m13 stray dot after first quarter ignored; m14 last eighth read as F sharp by carry; chord change positions within bars estimated |
| [Julian](../src/openbook/julian.ly.tera) | rbk3:162 | chord split positions inside bars (esp. bar 4 Fm7 3 beats + Bb7); final turnaround bar flats/A-flat read as printed; gis' repeated by accidental carry in A-maj7 bar |
| [Ladies in Mercedes](../src/openbook/ladies_in_mercedes.ly.tera) | rbk3:164 | form (32-bar repeat then coda vamp) taken from signs; tempo marking only 'Salsa' |
| [Loud-Zee](../src/openbook/loud_zee.ly.tera) | rbk3:180 | m25-28 tied whole notes C4 vs B3 (ledger) |
| [Mayreh](../src/openbook/mayreh.ly.tera) | rbk3:191 | m11 triplet third note des vs d; coda navigation text absent |
| [Mi Boj a Samba](../src/openbook/mi_boj_a_samba.ly.tera) | rbk3:194 | low notes (b3/a3) have no clear ledger lines; last row ending unmarked |
| [Now He Beats The Drum-Now He Stops](../src/openbook/now_he_beats_the_drum_now_he_stops.ly.tera) | rbk3:215 | m13 chord split; m17 8vb dyad; m18 G+7 start |
| [Passport](../src/openbook/passport.ly.tera) | rbk3:234 | 2nd ending bar 2 chord assumed Bb maj7; some low-register pitches (G3/F#3/G#3) read by ledger counting |
| [The Loop](../src/openbook/the_loop.ly.tera) | rbk3:178 | m12 first note Bb (no accidental on scan; m28 has natural); m39 quadruplet dot ignored |
| [The Meaning of the Blues](../src/openbook/meaning_of_the_blues.ly.tera) | rbk3:192 | none noted; proofread against scan |
| [The Monster and the Flower](../src/openbook/monster_the_flower.ly.tera) | rbk3:200 | B bars 10-13 ces/c natural readings; tie over B repeat omitted; coda navigation text absent |

Skipped (not in the book):

| Tune | Book | Reason |
| --- | --- | --- |
| Angela | rbk3 | scan too smeared: about 8 of 20 bars are dense 16th runs with unreadable heads and accidentals |
| Armando's Rhumba | rbk3 | rhythm of several bars (those marked 3) does not add up on the scan; two-note chords, segno/coda/D.S. over two pages; too uncertain |
| Avalon Place | rbk3 | stacked chord voicings in the figure plus dense chromatic runs with many accidentals; melody not reliably separable |
| Beside Myself | rbk3 | piano arrangement with block-chord voicings under/over the melody, ad-lib intro and slashed solo bars, continues on next page; melody not cleanly separable |
| Celia | rbk3 | two-page written-out solo (Celia p.1-2, ~50 bars) with dense chromatic 16th runs, many accidentals and triplets; cannot be read reliably by eye |
| Cool Eyes | rbk3 | two-page (rbk3:56-57) written-out bop solo of about 60 bars with dense chromatic runs, ledger-line notes and a second voice; not reliably readable by eye |
| Double Clutching | rbk3 | two-staff two-voice duet (blues, each system has two interlocking melody staves); no separable single melody line |
| Gaviota | rbk3 | three pages, piano two-staff intro and interlude plus a long melody with triplets and tied bars; not attempted |
| Gnu Blu | rbk3 | bars 7-10 are four-note block-chord voicings (about a third of the tune); top line not reliably separable by eye |
| H & H | rbk3 | written in block-chord voicings throughout; melody not separable by eye |
| Heartsong | rbk3 | voiced multi-note chords through much of the tune and two-staff-style repeats/endings; melody not cleanly separable |
| High Wire The Aerialist | rbk3 | three pages (~60 bars) with two-voice passages and a free coda; too long to transcribe reliably |
