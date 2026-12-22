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
| [52nd Street Theme](../src/openbook/f/fifty_second_street_theme.ly.tera) | rbk2:93 | bridge accidentals; measures 9, 14, 16 |
| [Emanon](../src/openbook/e/emanon.ly.tera) | rbk3:73 | none |
| [Godchild](../src/openbook/g/godchild.ly.tera) | rbk3:100 | measure 2 rhythm; chord positions in measures |
| [Hackensack](../src/openbook/h/hackensack.ly.tera) | rbk2:131 | none recorded |
| [Lament](../src/openbook/l/lament.ly.tera) | rbk1:257 | key signature; measures 3, 6, 14, 16; coda/Fine layout |
| [Little Sunflower](../src/openbook/l/little_sunflower.ly.tera) | rbk2:216 | measures 1, 4, 5 |
| [Old Folks](../src/openbook/o/old_folks.ly.tera) | rbk3:218 | chord positions in measures |
| [Seven Steps To Heaven](../src/openbook/s/seven_steps_to_heaven.ly.tera) | rbk1:379 | intro bars 3-5; measures 9-12, 14 |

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

After the pilot, every remaining Real Book 1-3 title missing from the book was attempted; so far 368 kept and 119 skipped.

| Tune | Location | Uncertain readings |
| --- | --- | --- |
| [728](../src/openbook/7/728.ly.tera) | rbk2:312 | none |
| [A Day In Vienna](../src/openbook/a/a_day_in_vienna.ly.tera) | rbk2:71 | A bars 3/11 beat 3 dotted quarter inferred to complete 4/4; A bar 12 beat 2-3 cramped; B bar 2 beat 4 A3 vs C4 |
| [A Flower Is A Lonesome Thing](../src/openbook/a/a_flower_is_a_lonesome_thing.ly.tera) | rbk2:101 | B2/B4 rests and B6 triplet adjusted to fill 4/4 |
| [A Japanese Waltz](../src/openbook/j/japanese_waltz.ly.tera) | rbk3:155 | extra vertical lines in bars 3 and 24 read as one bar; bar 24 first note E natural (no accidental, no tie seen) |
| [A Little Chicago Fire](../src/openbook/a/a_little_chicago_fire.ly.tera) | rbk2:215 | A bar 6 (Ebmi7/Ab) and A' bar 6: last two eighths read as c'8 bes8 (matching the Bb scan); A bar 7 and A' bar 7 beat 4: written as an X-notehead (ghost note) on c'4 tied into the following bar; transcribed as a regular notehead c'4; B bar 6 (Dbmi7 Gb13): last two eighths read as ces'8 bes8 (verify against recording) |
| [A Lotus on Irish Streams](../src/openbook/l/lotus_on_irish_streams.ly.tera) | rbk3:179 | m7-8 tied Bb read; m12 second note Bb; m22-24 high ledger notes |
| [A New Thing](../src/openbook/a/a_new_thing.ly.tera) | rbk2:262 | B bars 2,4 beat 4 quarters; B bar 6 aes''2; D bar 1 g'2 to complete 4/4 |
| [A Remark You Made](../src/openbook/a/a_remark_you_made.ly.tera) | rbk2:304 | A bar 8 low cue omitted; A bar 10 beat 4 double dots; A bar 17 rhythm ambiguous; B bar 24 pickup at clef change |
| [A Walkin' Thing](../src/openbook/a/a_walkin_thing.ly.tera) | rbk2:381 | A/C bars 1 & 5 beats 3-4 read as dotted quarter + eighth to fill 4/4 |
| [Ablution](../src/openbook/a/ablution.ly.tera) | rbk2:1 | bars 4, 10, 28 missing dots added for 4/4; bar 15 b'4 confirmed via Bb scan; bar 23 ais'4 |
| [Affirmation](../src/openbook/a/affirmation.ly.tera) | rbk2:2 | bars 3 and 7 beat 3-4 rest/pickup; bars 8-9 around coda; bar 17 Gmi7 beat; coda vamp |
| [Alanjuneally](../src/openbook/a/alanjuneally.ly.tera) | rbk3:6 | carried accidentals read as sharps in bars 28/29 and intro bar 8; chord placement mm20-21 by position |
| [Alfie's Theme](../src/openbook/a/alfies_theme.ly.tera) | rbk2:4 | A bars 7-8 |
| [All God's Chillun Got Rhythm](../src/openbook/a/all_gods_chillun_got_rhythm.ly.tera) | rbk2:6 | bar 16/18 extraneous sharp+notehead artifact |
| [Altoitis](../src/openbook/a/altoitis.ly.tera) | rbk2:7 | A/A' bar 3 G7 natural sign, B bar 4 triplet B3 |
| [Another Star](../src/openbook/a/another_star.ly.tera) | rbk2:8 | bass intro rhythm, A bars 2/6 16th syncopations, D bar 12 tie/bar 14 rhythm |
| [April](../src/openbook/a/april.ly.tera) | rbk2:10 | A bars 1-2, 9, 12, 14-15, B bars 18, 21-22, C bars 27-28 |
| [April Skies](../src/openbook/a/april_skies.ly.tera) | rbk2:9 | A bars 2/9 beat count, A bar 12 right-margin eighths, B bar 16 D.C. eighths |
| [Autumn in 3](../src/openbook/a/autumn_in_3.ly.tera) | rbk3:12 | m4 B7sus4->B change on beat 3 vs 2; carried sharps m17 (gis) and m21 (cis); to-Coda sign position; F△7 under E triad/F△7 simplified |
| [Backstage Sally](../src/openbook/b/backstage_sally.ly.tera) | rbk2:14 | bar 6 chromatic alterations, bars 9-10 dotted rhythms, bar 15 triplet |
| [Bags And Trane](../src/openbook/b/bags_and_trane.ly.tera) | rbk2:15 | upper melody staff only; bars 2/4/8 triplet pickups as r4+eighth |
| [Ballad for Anita](../src/openbook/b/ballad_for_anita.ly.tera) | rbk3:15 | m5 last note read fis by carry; m18 triplet es-d-es; no D.C. printed though coda sign present; chords on beats 1/3 by position |
| [Barbara](../src/openbook/b/barbara.ly.tera) | rbk2:18 | bar 2 padded with r2. for missing beats; bar 10 beats 1-3 |
| [Beethoven's Blue 3rd](../src/openbook/b/beethovens_blue_3rd.ly.tera) | rbk2:20 | bars 1, 3, 11 have 3 beats in scan, completed to 4/4 |
| [Better Git It In Your Soul](../src/openbook/b/better_git_it_in_your_soul.ly.tera) | rbk3:26 | intro repeat sign and To Coda placement; slash bars written as rests; second voice in last bars of held f omitted |
| [Beyond All Limits](../src/openbook/b/beyond_all_limits.ly.tera) | rbk2:23 | bar 2 sharps from A'; bar 6/30 A#4 vs Bb book B4; bar 7/31 G5 vs D5 |
| [Beyond The Bluebird](../src/openbook/b/beyond_the_bluebird.ly.tera) | rbk3:27 | chord symbols inside triplets (bars 3,15,16) placed by symbol position; original has chords of 2/3 beat; final section repeats first 11 bars then new ending |
| [Bill's Hit Tune](../src/openbook/b/bills_hit_tune.ly.tera) | rbk2:405 | bar 2 and bar 26 accidentals, coda final barline added (cross-checked with Bb) |
| [Black Monday](../src/openbook/b/black_monday.ly.tera) | rbk1:app2 | bar 5 padded to 2/2; bar 18 accidentals ambiguous; 1st/2nd endings without printed repeat dots |
| [Blue Daniel](../src/openbook/b/blue_daniel.ly.tera) | rbk3:28 | 3/4 meter deduced from triplet bars; coda signs and playing order as printed, no D.C. printed; sixteenth rests in bars 3,5,6,13,14 read at 400 dpi |
| [Blue Seven](../src/openbook/b/blue_seven.ly.tera) | rbk2:33 | bar 9 articulation of tied/slurred A4 eighths (cross-checked with Bb) |
| [Blue Silver](../src/openbook/b/blue_silver.ly.tera) | rbk2:35 | bar 1/21 E4 natural, bars 9-12 swing triplet notation, bar 20 dotted quarter |
| [Blues A La Mode](../src/openbook/b/blues_a_la_mode.ly.tera) | rbk2:32 | bar 12 turnaround pickup parenthesized (cross-checked with Bb) |
| [Blues Backstage](../src/openbook/b/blues_backstage.ly.tera) | rbk3:30 | none uncertain; wavy line from long B flat down to E natural written as glissando; chords in bars 2,4 read as held |
| [Blues Connotation](../src/openbook/b/blues_connotation.ly.tera) | rbk2:32 | no chords (doChords = false), bar 8 bend slur (cross-checked with Bb) |
| [Blues For Philly Joe](../src/openbook/b/blues_for_philly_joe.ly.tera) | rbk2:34 | bar 5 C4 missing ledger line, bar 8 slur/tie and final Bb3, bar 12 low ledger lines |
| [Blues For Wood](../src/openbook/b/blues_for_wood.ly.tera) | rbk2:34 | 3-flat key sig as printed, bar 2 & 6 tied eighths on beat 3, bar 5 D5 |
| [Bolivia](../src/openbook/b/bolivia.ly.tera) | rbk3:31 | 4-bar bass intro vamp omitted, only its last pickup note kept; all bars read at 450 dpi with pitch guides |
| [Boogie Stop Shuffle](../src/openbook/b/boogie_stop_shuffle.ly.tera) | rbk2:38 | doChords=false; top voice on chord hits/dim harmony; bars 42 & 46 |
| [Booker's Waltz](../src/openbook/b/bookers_waltz.ly.tera) | rbk2:39 | bars 4 & 20 beat 1 F4 nat vs Bb book F#4 |
| [Bop Boy](../src/openbook/b/bop_boy.ly.tera) | rbk3:34 | measures 23-24 notes uncertain; faint end repeat sign after bar 24 written as repeat of both choruses; some accidentals read by carry rule |
| [Bop Shop](../src/openbook/b/bop_shop.ly.tera) | rbk3:32 | m2 Cb vs m26 B natural (same sound); m5/m13 6th note E read as Eb by accidental carry; m9 first note A flat; dense chromatic bebop line, accidentals read by eye |
| [Bossa Rokka](../src/openbook/b/bossa_rokka.ly.tera) | rbk3:36 | last note of first ending could be A sharp; add9 chord rendering; slash bars written as rests; final F sharp shown in parentheses in book |
| [Brazilian Beat](../src/openbook/b/brazilian_beat.ly.tera) | rbk2:41 | Intro 2-bar repeat slashes, B bar 15 rhythm adjusted from 7/8 to 4/4 |
| [Brian's Song](../src/openbook/b/brians_song.ly.tera) | rbk2:42 | B m.5 B#4; C m.5 and End m.4 unprinted naturals on C5/G4 |
| [Bright Boy](../src/openbook/b/bright_boy.ly.tera) | rbk2:43 | A m.5/m.6, A' m.4, Coda m.2/m.3 cramped triplets and syncopated Bb4 rhythm |
| [Bright Moments](../src/openbook/b/bright_moments.ly.tera) | rbk2:44 | m.5 rhythm of Bb4-C5 before tied A4; 2nd ending m.4 beat slash + A4 |
| [Brown Skin Girl](../src/openbook/b/brown_skin_girl.ly.tera) | rbk2:46 | A/B odd bars final note un-dotted on scan; B m.8 parenthesized rests and 2/4 D.C. bar |
| [Bud Powell](../src/openbook/b/bad_powell.ly.tera) | rbk3:38 | last bar of the head page (bar 20) damaged on the scan, last beat guessed; chords of bars 16 and 18 inferred from label positions; Latin section slash bars written as rests; Swing chorus read from page 2 |
| [Bud's Bubble](../src/openbook/b/buds_bubble.ly.tera) | rbk2:48 | first A m.5-8 chords supplied from final A and Bb scan; B slash-notation bridge as rests |
| [Bunko](../src/openbook/b/bunko.ly.tera) | rbk2:49 | A/C bars 1-3,7 and B bars 3,7-8 rhythms adjusted from 6-7 eighths to 4/4 |
| [Busch-Wacked](../src/openbook/b/busch_wacked.ly.tera) | rbk3:41 | E in measures 3-4 read as E flat (no sign, key signature); D in measure 22 read as natural; three A sections compared by eye with the first, not re-read note by note |
| [Byrdlike](../src/openbook/b/byrdlike.ly.tera) | rbk2:407 | bars 6 and 8 upper-line pitches (Eb5/Db5) and opening repeat with no closing repeat |
| [C'est What](../src/openbook/c/cest_what.ly.tera) | rbk2:57 | Intro bar 4 cue in parens; A bars 2,4,6, B bar 5, C bars 5-6 rhythms adjusted to 4/4 |
| [Careful](../src/openbook/c/careful.ly.tera) | rbk3:45 | dense chromatic accidentals read note by note, each worth checking; second sixteenth of measure 13 read as F sharp; accents not transcribed; double bar after pickup omitted |
| [Catch Me](../src/openbook/c/catch_me.ly.tera) | rbk2:56 | C bar 8 A7(#9) // ^ Dmi hit |
| [Chariots](../src/openbook/c/chariots.ly.tera) | rbk3:49 | scan has closing repeat after section C with unclear start, coda sign before last bar; jump order uncertain; intro/solo slashes written as rests |
| [Chasin' The Train](../src/openbook/c/chasin_the_train.ly.tera) | rbk2:62 | title spelling as printed, bar 7 missing 1 beat (added r4 on beat 3) |
| [Cheese Cake](../src/openbook/c/cheese_cake.ly.tera) | rbk2:60 | A/C bars 3-6,12,14 rhythms adjusted to 4/4; B bar 7 A#3 sharp |
| [Circle](../src/openbook/c/circle.ly.tera) | rbk2:61 | A bars 2, 4, 12 and 3rd ending bar 11 have minor rhythmic/accidental ambiguities in the handwriting |
| [Compensation](../src/openbook/c/compensation.ly.tera) | rbk3:55 | bar 16 second (low) voice omitted; slash bars written as rests; chord E maj7#11 prints as lyd; tied whole notes into slash bars written plain |
| [Contemplation](../src/openbook/c/contemplation.ly.tera) | rbk1:app3 | bar 15 last eighth B4 has no natural sign in scan (reads Bb4) |
| [Cookin'](../src/openbook/c/cookin.ly.tera) | rbk2:66 | bar 10 sharp on 3rd eighth (written E4 natural); 1st ending cautionary accidentals |
| [Cork 'N' Bib](../src/openbook/c/cork_n_bib.ly.tera) | rbk2:70 | bars 1 and 5 beat-4 pickup slurred into next bar |
| [Crazeology](../src/openbook/c/crazeology.ly.tera) | rbk2:67 | A bar 1 beaming/rhythm and A bar 3 missing dot completed for 4/4 |
| [Criss Cross](../src/openbook/c/criss_cross.ly.tera) | rbk2:68 | A bars 1-3 triplets written as 16th-note triplets; B bars 1 and 4 dot omitted on C5 half note |
| [Dacapolypso](../src/openbook/d/dacapolypso.ly.tera) | rbk3:60 | measure 19 barline split (3+1 beats) merged, first two notes may be 16th+dotted 8th; several chord positions off-beat guesses; possible D.C. unmarked; accents/dynamics omitted |
| [Decision](../src/openbook/d/decision.ly.tera) | rbk2:408 | 16th-note pickups (C4/Db4 vs F4/G4); bars 4/13 Db4 vs C4; grace notes in bars 3/13 |
| [Dindi](../src/openbook/d/dindi.ly.tera) | rbk2:75 | bar 2 cautionary (b) read as Ab4; bar 14 triplet read as E4-Db4-E4 |
| [Domingo](../src/openbook/d/domingo.ly.tera) | rbk2:76 | A bar 3 dotted quarter inferred; A bar 10 cramped; A 2nd ending bar 4; B bar 4 triplet |
| [Don't Ask Why](../src/openbook/d/dont_ask_why.ly.tera) | rbk3:66 | measure 10 second 16th read as Ab (no natural sign); measure 23 8th and half may be tied; several off-beat chord positions guessed; two coda signs only marked; accents omitted |
| [Don't Ever Go Away](../src/openbook/d/dont_ever_go_away.ly.tera) | rbk3:67 | measure 2 third note of the beamed run (D vs Eb) read from a small scan; measures 14,18,22 beamed runs read stepwise |
| [Don't Look Back](../src/openbook/d/dont_look_back.ly.tera) | rbk3:68 | measure 28 middle note F vs G; measures 21-25 dotted-quarter pitches read from crop; road map (coda sign before 1st ending, coda after 2nd ending) kept in written order |
| [Down For Double](../src/openbook/d/down_for_double.ly.tera) | rbk2:78 | A/A' bar 3 Bb4 staccato restored from Bb edition; A bar 5 rhythm adjusted to match A' bar 5; 8-bar B in slash notation |
| [Duff](../src/openbook/d/duff.ly.tera) | rbk2:70 | pickup grace note read as C5; bars 2/6 Bb4-D5 slurred; Hapton->Hampton Hawes |
| [E.K.'s Blues](../src/openbook/e/eks_blues.ly.tera) | rbk2:92 | bars 3/8 missing eighth flags; bar 9 Eb5 read as half note (dotted quarter in scan) |
| [Eclypso](../src/openbook/e/eclypso.ly.tera) | rbk2:83 | A/A' bar 4 missing eighth flag; bar 7 G4 read as dotted quarter; B 7 bars as printed; B bar 5 last 4 eighths |
| [Einbahnstrasse](../src/openbook/e/einbahnstrasse.ly.tera) | rbk2:92 | A/B bar 1 first two notes read as Bb3; A 2nd ending bar 1 rhythm read as 4 quarters |
| [Elizete](../src/openbook/e/elizete.ly.tera) | rbk1:136 | bars 1-2 quarter before pickup b' vs c''; maj7 chords 7 vs 9; C#4 in first ending bar 14 |
| [Elora](../src/openbook/e/elora.ly.tera) | rbk2:84 | A 2nd ending triplet read as G4-F4-G4; B slash bars written as rests |
| [Enchance](../src/openbook/e/enchance.ly.tera) | rbk2:86 | bar 3 beat 2 Ab4 (from Bb scan); bar 6 chord Ab/B7; bars 28-30 3-bar grand-staff ending |
| [Equipoise](../src/openbook/e/equipoise.ly.tera) | rbk1:140 | bar 4 smudged D5 and bar 16 opening rhythm cross-checked against Bb scan |
| [Eternal Triangle](../src/openbook/e/eternal_triangle.ly.tera) | rbk3:79 | harmonized passages (bars 7-10, 25-26) top voice only; bars 3-4 of second half and bar 14-17 rhythms; chord positions in endings |
| [Evening In Concert](../src/openbook/e/evening_in_concert.ly.tera) | rbk2:88 | bar 10 beat 3 dotted quarter; bars 16 & 22 stray dots omitted; bar 24-25 slur; bar 28 chord F/D7 |
| [Eye Of The Hurricane](../src/openbook/e/eye_of_the_hurricane.ly.tera) | rbk2:90 | bar 1 Fmi7 A4 vs Ab4; bars 7-9 Fmi chord sharps; 2nd ending bars 1-2 triplets |
| [Ezz-thetic](../src/openbook/e/ezz_thetic.ly.tera) | rbk2:91 | Intro bar 1 rhythm; A bar 7 Cm+5 whole note; C bar 4 last note; D bar 6 rhythm |
| [Father](../src/openbook/f/father.ly.tera) | rbk3:84 | last-bar rhythm, F-sharp in bar 4, chord positions within bars, ties across systems |
| [Favela](../src/openbook/f/favela.ly.tera) | rbk3:85 | Bm7/Bb7/Ebmaj7 chord positions, coda slash rhythm, final bar of line 3 |
| [Feels So Good](../src/openbook/f/feels_so_good.ly.tera) | rbk2:94-95 | B bar 12 E5 vs Eb5; C bar 6 rhythm; C bars 11 & 19 G5 whole note; C bars 21-22 final F5 |
| [First Moves](../src/openbook/f/first_moves.ly.tera) | rbk2:96 | A bar 2 beat 3 low quarter note (a4 vs Bb e'4), A bars 1/3 last eighths |
| [First Trip](../src/openbook/f/first_trip.ly.tera) | rbk2:97 | A vs C bar 3 middle notes, A/C bar 7 smudged grace note, B bar 2 half note pitch |
| [Five Brothers](../src/openbook/f/five_brothers.ly.tera) | rbk2:98 | A/C bars 2,4,6 missing dots/duration adjustments, B bar 6 crowded accidentals, B bar 8 beats 3-4 |
| [Five Spot After Dark](../src/openbook/f/five_spot_after_dark.ly.tera) | rbk2:104 | none |
| [Flim Flam](../src/openbook/f/flim_flam.ly.tera) | rbk2:99 | A bars 5 and 21 first eighth pitch (bes'8 vs aes'8) |
| [Fly By Night](../src/openbook/f/fly_by_night.ly.tera) | rbk2:102 | Intro bar 7 rest, A11 middle eighths, B2/B8 triplet |
| [For Minors Only](../src/openbook/f/for_minors_only.ly.tera) | rbk2:108 | bars 1/5 and 2nd ending bar 2 beat durations; bar 12 first note natural |
| [Fox Hunt](../src/openbook/f/fox_hunt.ly.tera) | rbk2:110 | B2/B4/B6 third note duration; B2 last note and B8 dotted quarter |
| [Freddie Froo](../src/openbook/f/freddie_froo.ly.tera) | rbk2:111 | A4/C4, A 1st ending bar 1, B1/B5/B6, C6 beat durations |
| [Free Cell Block 'F'](../src/openbook/f/free_cell_block_f.ly.tera) | rbk2:112 | A bar 6 triplet pitches; B bar 1 beat 5; C Latin quarter-vs-eighth stems; C bar 13 C5 natural |
| [Freight Trane](../src/openbook/f/freight_trane.ly.tera) | rbk3:88 | bar 12/coda: coda sign wording not printed; m5 tie f' into triplet and fes' in m6 read as printed; articulation dashes/dots omitted |
| [French Waltz](../src/openbook/f/french_waltz.ly.tera) | rbk3:89 | grace-note pitches in bars 4,12,29,39,41,43 from tiny noteheads; bar 17 (2nd ending) tie from bar 15 not engraved; Em(maj7) in bar 2 |
| [Friday the 13th](../src/openbook/f/friday_the_13th.ly.tera) | rbk3:90 | style marking printed 'Ned Bright' read as Med. Bright; 1st X parenthesised pickup notes kept as plain notes with text |
| [From Now On](../src/openbook/f/from_now_on.ly.tera) | rbk3:91 | Latin interlude placement unclear (written after tune); all pitches read with pitch grid, no uncertain bars |
| [From the Heart](../src/openbook/f/from_the_heart.ly.tera) | rbk3:92 | bars 37-42 melody staff absent (bass section), written as rests; bar 6 last note C vs E in bar 2; chord anticipations written one per bar; coda signs unexplained |
| [Funk Dumplin'](../src/openbook/f/funk_dumplin.ly.tera) | rbk2:104 | bar 14 rhythm adjusted to fit 4/4; bar 16 fourth note rhythm |
| [Funkallero](../src/openbook/f/funkallero.ly.tera) | rbk3:96 | bar 9 two-note chords and bar 15 four-note cluster: only top note kept; solo-only parenthesised chords omitted; chord beats in bars 10-12 best reading; coda signs unexplained |
| [Funky](../src/openbook/f/funky.ly.tera) | rbk2:116 | none |
| [Games People Play](../src/openbook/g/games_people_play.ly.tera) | rbk2:117 | none |
| [Gaviota](../src/openbook/g/gaviota.ly.tera) | rbk3:98 | intro and C vamp (piano block chords) omitted; A m13/14 bar line moved half beat; Eb/E natural literal at A m6, B m13-14; B m8 c''' |
| [Gentle Wind And Falling Tear](../src/openbook/g/gentle_wind_and_falling_tear.ly.tera) | rbk2:118 | bar 5 d''16 b'16 rhythm; 1st ending bar 8 glissando pitches |
| [Gettin' It Togetha'](../src/openbook/g/gettin_it_togetha.ly.tera) | rbk2:117 | bar 6 tied chord, bar 7 first four eighths vs Bb scan, bar 9-10 E7/C7 natural |
| [Golden Notebooks](../src/openbook/g/golden_notebooks.ly.tera) | rbk2:124 | B bars 1 & 5 beat-3 duration completed to 4/4, D bar 5 beat 3.5 d', stray segno/coda |
| [Got a Match?](../src/openbook/g/got_a_match.ly.tera) | rbk3:103 | bar 12 last two notes (a' g') unclear; bars 14-16 two-note chords: top note only; staccato/accents omitted |
| [Groove Yard](../src/openbook/g/groove_yard.ly.tera) | rbk2:129 | Intro/A bar 1 syncopated durations, Coda bar 2 16th-note run |
| [Groovy Samba](../src/openbook/g/groovy_samba.ly.tera) | rbk2:130 | B bar 2 & bar 6 durations completed to 2/2, B bar 7 f'1 vs fis'1 |
| [Hallucinations](../src/openbook/h/hallucinations.ly.tera) | rbk2:132 | pickup \\partial 8*5, A bar 2 beat-4 rest, A bar 8 1st ending rhythm, B bar 8 dyads |
| [Happy Little Sunbeam](../src/openbook/h/happy_little_sunbeam.ly.tera) | rbk2:133 | A/C bars 2, 4, 6 & D bar 5 syncopated durations completed to 4/4 |
| [Harlequin](../src/openbook/h/harlequin.ly.tera) | rbk2:136 | Intro bars 1-2 unbarred 7-beat figure split into two 4/4 bars; A bar 4 beat 1-2 16ths vs 8ths; A bar 24 16th run |
| [Hassan's Dream](../src/openbook/h/hassans_dream.ly.tera) | rbk1:185 | key sig smudged (inferred 5 flats); m8 last two eighths (flat-signed note, possible tie into m9); chord readings m5,m6,m8,m10,ending1; lower second voice in m7-8 omitted |
| [Havona](../src/openbook/h/havona.ly.tera) | rbk2:134 | C/End \"3\" bracket notation; C bar 6 unison 16th-note run last 4 notes |
| [Head And Shoulders](../src/openbook/h/head_and_shoulders.ly.tera) | rbk2:137 | A bar 4 first 4 eighths; B bar 5 F#mi7 placement and triplet |
| [Heaven](../src/openbook/h/heaven.ly.tera) | rbk1:187 | key sig smudged (inferred Bb major, no time sig, 4/4 assumed); m13 last note Bb vs C; m15 last chord B7 vs Bb7; m16 final note C4 on ledger |
| [Hello](../src/openbook/h/hello.ly.tera) | rbk2:140 | none (parenthesized alternate chords omitted) |
| [Henniger Flats](../src/openbook/h/henninger_flats.ly.tera) | rbk1:190 | m1 grace-like 16th A before B whole; m7 wavy line not written; m9 first triplet note Bb5 high above staff; m2 flat carry-through on B; bass staff with chords only, melody only written |
| [Here's That Sunny Day](../src/openbook/h/heres_that_sunny_day.ly.tera) | rbk2:138 | B bar 6 E+7 rhythm; Coda bar 7 C#mi7 dotted-quarter tie |
| [Herzog](../src/openbook/h/herzog.ly.tera) | rbk1:192 | key sig read as 2 flats; m2 notes 3-4 of 2nd group above staff (C/B flat vs B/A); m3 trailing lines not written; m10 accidentals; m21 last note Bb5 |
| [Hi Beck](../src/openbook/h/hi_beck.ly.tera) | rbk2:141 | B bar 3 Fmi accidentals on beats 2-4 |
| [Highwire The Aerialist](../src/openbook/h/high_wire_the_aerialist.ly.tera) | rbk3:110 | m26 has no note head (only tie arcs), read as tied whole F; m12 stray dot ignored; second voice in m32-33 and m36-37 omitted; Chick's Coda (slashes only) and coda sign omitted |
| [Ho-Ba-La-La](../src/openbook/h/ho_ba_la_la.ly.tera) | rbk2:142 | B bar 2 and bar 6 (F7): verify the triplet notes (read as B, Bb, C); B bar 4 (Bb6 Bbdim): verify the last triplet note (read as G, G, Ab) |
| [Hocus Pocus](../src/openbook/h/hocus_pocus.ly.tera) | rbk2:143 | A1 bar 5 and A3 bar 5 (Ami7 Ab7): verify the second triplet (read as Gb, Gb, Gb); A1 bar 6 and A3 bar 6 (Gmi7 Gb7): verify the triplets (read as rest-Bb-D and Eb-Eb-Gb); A2 bar 5 (Ami7 Ab7): verify the 16th-note run (read as Gb, F, C, Ab, Bb) |
| [Hold Out Your Hand](../src/openbook/h/hold_out_your_hand.ly.tera) | rbk1:195 | key sig smudged (inferred G major from chords/accidentals); bars 15-18 Bb3 vs B3; bar 24 2nd note C vs B; ending vamp bars low on staff, less certain, final tie not written |
| [Horacescope](../src/openbook/h/horacescope.ly.tera) | rbk2:146 | A bars 1, 3, 5: verify the low pickup/eighth-note figures and ties into bars 2, 4, 6; A first ending bar 2 (Ab+7#9): verify the low triplet and eighth notes; 2nd ending bars 1-6: verify the alternating D-natural / E-natural riff and final dyad (read as D and F) |
| [Hot House](../src/openbook/h/hot_house.ly.tera) | rbk3:113 | A-naturals after A-flat read as A-flat (m5,11,23,29); m18 and m21 final G read as G-flat; m24 first note read as quarter; m20 first note E-flat |
| [Hotel Vamp](../src/openbook/h/hotel_vamp.ly.tera) | rbk1:197 | pedal-note vamp, 96 bars; sec3 bar3 head D vs C; repeat placement inferred; ties between different pitches omitted |
| [Hummin'](../src/openbook/h/hummin.ly.tera) | rbk2:147 | none |
| [Humpty Dumpty](../src/openbook/h/humpty_dumpty.ly.tera) | rbk2:148 | A bar 3 (F#Maj7): verify the accidentals on the last three notes (read as Gb, F, Gb); B bar 2 (Bbmi7): verify the ascending 8th-note run (read as Bb, Db, Eb, F, G, Ab, Bb); B bar 5 (Abmi7): verify the middle notes and tie into bar 6 |
| [I Need You Here](../src/openbook/i/i_need_you_here.ly.tera) | rbk3:122 | m13 stray dot after first quarter ignored; m14 last eighth read as F sharp by carry; chord change positions within bars estimated |
| [I'm Afraid](../src/openbook/i/i_m_afraid.ly.tera) | rbk1:app6 | bar 13 F4/F#4 and bar 20 Db4/Eb4 accidentals to verify |
| [I'm Your Pal](../src/openbook/i/im_your_pal.ly.tera) | rbk1:221 | m6/m10 F natural over D7 (sharp maybe omitted); m5 last Bb by carry; m11 D vs E sixteenth; m13 sixteenths D E; piano part, melody only |
| [Icarus](../src/openbook/i/icarus.ly.tera) | rbk1:206 | long 2-page tune (rbk1:206-207); a few pitches +-1 step (sec A D5 vs E5, high ledger notes in sec B, final G4 whole notes); ties/pickup rests inferred; add9 chords |
| [Ice Cream Konitz](../src/openbook/i/ice_cream_konitz.ly.tera) | rbk2:149 | B bar 3 (bar 11) and B bar 7 (bar 15): verify the beat-3 placement of Bb+11; D bar 4 (bar 28): verify the beat-4 placement of Db |
| [Idol Gossip](../src/openbook/i/idol_gossip.ly.tera) | rbk2:153 | A bars 1 and 5, A' bars 1 and 5: the copyist beams the first three notes (F, D, A) together before the half note G; transcribed as f'8 d'8 a4 g2 (4 beats); A bar 6 and A' bar 6: the last eighth note before the D whole note is unclear (read as d'8 with a cautionary natural or c'8/b8) |
| [In A Capricornian Way](../src/openbook/i/in_a_capricornian_way.ly.tera) | rbk3:143 | hollow half-note pitches m18 (C) and m20 (G) read against staff; m15 third triplet note read as A-flat by carry; shakes/accents omitted |
| [In Case You Haven't Heard](../src/openbook/i/in_case_you_havent_heard.ly.tera) | rbk2:164 | A bar 3 and C (A') bar 3: the scan writes five beats in the bar (c''4 ~ c''4 aes'8 ges'8 bes'8 f'8 f'4); compressed to 4/4 as c''4. aes'8 ges'8 bes'8 f'4 ~ with GbMaj7 on beat 4; B bar 5 and B bar 6: the parenthesized cue notes on beat 4.5 (f'8 and ges'8) are included as normal eighth notes |
| [In Her Family](../src/openbook/i/in_her_family.ly.tera) | rbk3:144 | m11 second voice (whole note F) omitted; chord G no 3rd written G5; hollow note pitches read against deskewed staff; grace note in ending |
| [In Pursuit Of The 27th Man](../src/openbook/i/in_pursuit_of_the_27th_man.ly.tera) | rbk2:167 | A bar 7/endings chord voicing (<bes des' f'>); 4-ba |
| [In The Days Of Our Love](../src/openbook/i/in_the_days_of_our_love.ly.tera) | rbk3:146 | no closing repeat sign found for the opening repeat start, repeat omitted; m5 third note read as quarter; m22 quarter-note triplet with split last unit |
| [In Your Quiet Place](../src/openbook/i/in_your_quiet_place.ly.tera) | rbk1:233 | m13-14 two-note chords: top voice only, top note G vs A; m14 upper-voice rhythm; m7 last note G vs A; m8 held note G vs A; no key signature read |
| [Incentive](../src/openbook/i/incentive.ly.tera) | rbk2:165 | bar 5 beat 4: the C scan has c''8 d''8 (with a natural on D), while the Bb scan has cis''8 e''8; 2nd ending bar 1 (Bb13 B0): the high note is read as d'''2 (with 3 ledger lines drawn in the C scan, matching e'''2 in the Bb scan) |
| [Irv's At Midnight](../src/openbook/i/irvs_at_midnight.ly.tera) | rbk3:149 | final head written out linearly (no closing repeat or coda jump on scan); m2 A read as A-flat; F after F-sharp read as F-sharp by carry-over; E-flat after G7 in bridge; chord positions in bar estimated |
| [Is It Really True?](../src/openbook/i/is_it_really_true.ly.tera) | rbk2:171 | bar 5 e'' vs f'' in Bb; bar 6 rhythm/inner voices; bar 13 triplet; bars 20-27 harmonized melody accidentals |
| [Island Birdie](../src/openbook/i/island_birdie.ly.tera) | rbk2:170 | B bars 3-4 (F#m7 | D7) and B bars 7-8 (Fm7 Bb7 | F#m7 B7): the scan writes the tied whole notes on the A space without a natural sign in the Eb major key signature; transcribed as A natural, verify whether Ab is intended on B bar 7 |
| [Isotope](../src/openbook/i/isotope.ly.tera) | rbk1:239 | low C eighths with ledger line could be B; m12 last note C and natural G over Gb7; m2 chord read as Eb triad |
| [It's A Raggy Waltz](../src/openbook/i/its_a_raggy_waltz.ly.tera) | rbk1:242 | none |
| [Jackie](../src/openbook/j/jackie.ly.tera) | rbk2:179 | none |
| [Je Ne Sais Pas](../src/openbook/j/je_ne_sais_pas.ly.tera) | rbk2:182 | B bar 2 and B bar 6 (Bdim): the scan omits the natural sign on B in the F major key signature (confirmed as B natural by C# in the Bb book); B bar 7 (F D7): the syncopated rhythm on beats 2-4 is written in the scan with a quarter rest followed by an eighth rest before the final eighth note; verify exact intended phrasing |
| [Jinrikisha](../src/openbook/j/jinrikisha.ly.tera) | rbk1:244 | bar 3 duration padded to 4/4, bar 4 last two 16ths, bar 21 B4/C5, bar 23 rhythm |
| [Jorgie's](../src/openbook/j/jorgies.ly.tera) | rbk2:186 | none |
| [Journey To Recife](../src/openbook/j/journey_to_recife.ly.tera) | rbk1:246 | bar 10 beats 3-4 rhythm inferred from white notehead |
| [Joyce's Samba](../src/openbook/j/joyces_samba.ly.tera) | rbk2:187 | bars 2 and 18: C°Δ7 is written as c1:dim5maj7 (check chord symbol rendering); bars 29-30: verify the exact pitches of the chromatic eighth-note line |
| [Julian](../src/openbook/j/julian.ly.tera) | rbk3:162 | chord split positions inside bars (esp. bar 4 Fm7 3 beats + Bb7); final turnaround bar flats/A-flat read as printed; gis' repeated by accidental carry in A-maj7 bar |
| [Jump For Me](../src/openbook/j/jump_for_me.ly.tera) | rbk2:189 | none |
| [Just A Few](../src/openbook/j/just_a_few.ly.tera) | rbk2:190 | bars 4 and 16: verify the exact pitches of the opening triplet (written as Bb4-B4-Bb4); bars 9-10 and 21-22: verify the exact eighth-note pitches over Cmi7 F7; bar 24: verify the accidentals in the ascending eighth-note line over Bb |
| [Just A-Sittin' And A-Rockin'](../src/openbook/j/just_a_sittin_and_a_rockin.ly.tera) | rbk2:191 | bar 22: verify the last three eighth notes (written as a'8 b'8 c''8); bar 28: verify the rhythm of the last two notes (written as r8 cis'4 d'8) |
| [Kary's Trance](../src/openbook/k/karys_trance.ly.tera) | rbk2:196 | bars 1-2, 17-19, 21-22: verify exact accidentals in the fast eighth-note bebop lines; bars 9 and 11: scan has only 3 beats of rhythm as written; first note is written as a dotted quarter to complete 4/4; bar 29: verify the sixteenth-note subdivision on beat 3 |
| [Katrina Ballerina](../src/openbook/k/katrina_ballerina.ly.tera) | rbk2:197 | pickup bar: written as r4. r8 g'8 ( a'8 ) to fill the 3/4 bar; bar 17 (AMaj7): verify the exact pitches of the opening eighth-note figure |
| [Kentucky Oysters](../src/openbook/k/kentucky_oysters.ly.tera) | rbk2:198 | bar 4: the squiggly line between G and F is written as a glissando; bar 21-22: the squiggly line between G and Bb across the barline is written as a glissando |
| [Kids Are Pretty People](../src/openbook/k/kids_are_pretty_people.ly.tera) | rbk2:199 | pickup and bar 8: the triplet rhythm of the pickup figure is read as eighth + eighth + sixteenth-triplet (partial 4.); B bar 1 (bar 17): the triplet brackets over `r4 d' e' f' g'` are ambiguous in the scan; written as `r4 \times 2/3 { d'4 e' f' } g'4`; B bar 2 (bar 18): the two-note triplet brackets are written as half+quarter triplets to fill the 4/4 bar |
| [La Nevada Blues](../src/openbook/l/la_nevada_blues.ly.tera) | rbk2:206 | bar 1: the F natural on beat 3 lacks a dot in the scan; written as dotted quarter matching bar 5; coda bar 1: the wavy fall from D4 to B3 is written as a glissando |
| [Ladies in Mercedes](../src/openbook/l/ladies_in_mercedes.ly.tera) | rbk3:164 | form (32-bar repeat then coda vamp) taken from signs; tempo marking only 'Salsa' |
| [Lady's Blues](../src/openbook/l/ladys_blues.ly.tera) | rbk2:201 | 2nd ending bar 2: chord rhythm for `F / Bø7 E7(b9)` is written as `f2 b4:m7.5- e4:7.9-` |
| [Lakes](../src/openbook/l/lakes.ly.tera) | rbk2:202 | A bars 1, 9, 17: the scan prints the opening A4 as a filled-in quarter notehead (leaving 3 beats in the bar); transcribed as a half note a'2 to complete the 4/4 bar; A bars 4, 12, 20: the scan has 4.5 beats (a'8 b'8 fis'4 bes4 d'4 e'8~); transcribed as a'8 b'8 fis'4 bes4 d'8 e'8~ to fit 4/4; A bar 24: the scan has 5 eighth notes + dotted quarter + eighth (4.5 beats); transcribed as g''8 d''8 fis''8 d''8 d''4. b'8~ to fit 4/4 |
| [Leap of Faith](../src/openbook/l/leap_of_faith.ly.tera) | rbk3:168 | endings (bars 9-12 and Last) are block chords: only top notes written, clusters and stacked sharps uncertain; chord split positions in bar 12; Fb in bar 1; accents omitted |
| [Leila](../src/openbook/l/leila.ly.tera) | rbk2:207 | A bar 4 and C bar 4: the last two eighth notes are read as d'8 ees'8 (flat sign before the last eighth); B bar 6: the third note of the triplet has no natural sign in the scan; transcribed as b'8 (B natural over Cmaj7); B bar 8: the quarter note on beat 3 has a natural sign in the scan; read as c''4 (could be b'4) |
| [Lennie-Bird](../src/openbook/l/lennie_bird.ly.tera) | rbk2:227 | bars 2 and 6: scan prints a quarter rest (leaving 3 beats in the bar); padded to a half rest r2 to complete the 4/4 bar; bar 3: last eighth note read as d''8 (could be e''8); bar 7: triplet read as aes'8 a'8 f'8 followed by f'8 ees'8; verify accidentals and pitches by ear |
| [Let's Cool One](../src/openbook/l/lets_cool_one.ly.tera) | rbk2:210 | B bar 1: beats 3-4 read as des''8 c''8 des''4; verify rhythm and pitches by ear; B bar 2: beats 3-4 read as bes'8 aes'4 f'8~; verify rhythm and accidentals by ear |
| [Liberated Brother](../src/openbook/l/liberated_brother.ly.tera) | rbk2:211 | no chord symbols printed over 3-bar Coda |
| [Lies](../src/openbook/l/lies.ly.tera) | rbk2:212 | bar 16 (GbMaj7): first note is written as D4 without a flat in both C and Bb (E4) scans; check if Db4 was intended; bar 18 (Gbmi7): final eighth note is written without an accidental after the earlier E natural and Eb; read as E4 (matching the Bb scan). Also the scan writes three eighths, a dotted quarter, and an eighth in 3/4; the first three eighths are transcribed as a triplet to fit 3/4 (check whether the dotted quarter is a quarter note instead) |
| [Light As A Feather](../src/openbook/l/light_as_a_feather.ly.tera) | rbk2:213 | A bars 1 and 3: scan writes quarter + eighth + half note (3.5 beats); transcribed as dotted quarter + eighth tied to half to fit 4/4; A bar 14 (E7#9,13): scan has a glissando/tremolo cue to high A5; transcribed as a whole note a''1; B bar 1 (Ami7): scan has an unclear sharp on B4/A4; transcribed as b'1 tied into D7 |
| [Like Sonny](../src/openbook/l/like_sonny.ly.tera) | rbk2:214 | A bar 2 and A' bar 2 beat 4: last sixteenth note is unclear in the handwriting (read as c''16 in A and a'16 in A'); B bar 5 (Ebmi7): accidental on the 4th sixteenth (eis''16 vs f''16) is unclear; read as f''16; B bar 6 (D7b9b5): accidentals on beats 3-4 (f'' vs fis'') are slightly ambiguous; verify against recording |
| [Limbo](../src/openbook/l/limbo.ly.tera) | rbk2:206 | bar 3 (BbMaj7+11): quarter-note triplet read as c''4 d''4 fis''4 (sharp on the last note; Bb scan writes d''4 fis''4 gis''4); bar 7 (B+ D+ E+ Ebmi Db13b9): exact rhythmic placement of the five chords and pitch of the final triplet quarter note (c''4 with cautionary natural) should be verified against recording |
| [Little Face](../src/openbook/l/little_face.ly.tera) | rbk3:172 | two-page tune (pp.172-173); bar 32 tie/barlines, bar 51 note values, chord split in bars 16/48; repeat+coda structure inferred from signs |
| [Little Waltz](../src/openbook/l/little_waltz.ly.tera) | rbk1:270 | 2nd ending bar 1 dotted quarter E natural vs F; B-section bar 1 opening D has no accidental on scan (written D natural); last B bar chord plain G |
| [Lone Jack](../src/openbook/l/lone_jack.ly.tera) | rbk2:218 | B bar 1 ges''8 aes''8 rhythm over whole rest; Coda bars 7-8 high pitches/accidentals |
| [Lonely Dreams](../src/openbook/l/lonely_dreams.ly.tera) | rbk2:220 | A bar 1, A bar 3, C bar 1, C bar 3: the G7(b5) figure is read as Ab4 dotted-quarter beamed to Bb4 eighth, tied to Bb4, F4 natural, G4, F4; the Bb book writes F#4 (written G#4) instead of F4 natural; A bar 7 (Bb): the 16th-note ornament is read as D4 quarter tied to three groups of four 16ths (D4-F4-F4-D4); verify exact pitches and ties; A 2nd ending: the last two eighths are read as F4 natural, G4; the Bb book has written G#4, A4 (sounding F#4, G4) |
| [Look To The Sky](../src/openbook/l/look_to_the_sky.ly.tera) | rbk1:274 | low ledger-line notes read as Bb3 (could be C4); Coda bar 6 top quarter read Bb5; Gb dim chord; F#4 tied in Bb7alt; B-section lines 1-3 read as repeats of A; coda/repeat signs read as D.C. al Coda |
| [Loud-Zee](../src/openbook/l/loud_zee.ly.tera) | rbk3:180 | m25-28 tied whole notes C4 vs B3 (ledger) |
| [Love Vibrations](../src/openbook/l/love_vibrations.ly.tera) | rbk2:225 | B bar 4 (Gmi7 C7): verify the triplet eighth-note rhythm tied to the dotted half note D4 |
| [Lovers Rain Dance](../src/openbook/l/lovers_rain_dance.ly.tera) | rbk3:181 | E-flat vs E under key sig (m2,6,12,25,39); m28-30 ledger C4; cue pickup omitted; sharps in B section |
| [Lucky Southern](../src/openbook/l/lucky_southern.ly.tera) | rbk1:276 | high F#-7 notes B vs A; A-7 bar last quarter C vs B; D vs E before ties in section D; chords D/F# and Fdim7 placed on downbeat; intro bar 3 chord Dmaj6 |
| [Lunar Tune](../src/openbook/l/lunar_tune.ly.tera) | rbk2:408 | Intro bars 1-4: no chord symbols are printed; transcribed with Fm7 and top-voice rhythm of the grand-staff hits (verify exact voicings and beat 4 rest); A bars 5-8 (Bbm7 Bmaj7): verify exact pitches of the Bbm7 triplet and Bmaj7 eighth notes; B bars 1 and 3 (E7, D7): the scan shows a quarter note followed by a quarter-note triplet (3 beats total); transcribed with an added quarter rest on beat 4 to complete 4/4 |
| [Lydian April](../src/openbook/l/lydian_april.ly.tera) | rbk2:226 | A bar 10 (D7): verify whether the 2nd eighth note is B4 natural (as in the C book) or Bb4 (as in the Bb book); B bars 13-14 (F#mi7 B7): verify the accidentals on G4 (Gb4/F#4) and E4 (Eb4) |
| [Mandala](../src/openbook/m/mandala.ly.tera) | rbk3:188 | m6 second note Cb (ces''); m4 A# vs A; mid-measure barlines merged; chord positions inside bars estimated; accents/tenutos omitted |
| [Manteca](../src/openbook/m/manteca.ly.tera) | rbk2:410 | Intro (printed C, bars 5-6): verify the rhythm of the third bass-clef montuno riff; A/C (printed E/G, bars 1-6): the bracketed horn-answer figure is written in the main line; the cue-sized turnaround chords (Bb7 Ab7 Db7 Gb7 F7) over bars 7-8 are omitted from ChordsReal (which keeps Bb7); B (printed F, bar 6, Eb9 A7): verify beat 3-4 rhythm and pitch (Bb4 half vs quarter + rest) |
| [Matrix](../src/openbook/m/matrix.ly.tera) | rbk3:190 | m4 last eighth is a dyad (only upper Ab written); m5 low notes B and Ab by ledger position; coda first bar split by barline written as one measure |
| [Mayreh](../src/openbook/m/mayreh.ly.tera) | rbk3:191 | m11 triplet third note des vs d; coda navigation text absent |
| [Mellow Mood](../src/openbook/m/mellow_mood.ly.tera) | rbk2:232 | Intro top-voice rhythm, A/C beat-3 filled noteheads read as half notes, B1-4 inner dyads |
| [Memphis Underground](../src/openbook/m/memphis_underground.ly.tera) | rbk1:305 | bar 4 first note E vs G; bar 5 first note A vs B; x-heads in last bar written as C; bass-staff riff omitted |
| [Menina Flor](../src/openbook/m/menina_flor.ly.tera) | rbk2:234 | bars 1, 2, 4 (and parallel bars 17, 18, 20, 40) have incomplete beat counts in the scan; dotted values were added so each bar sums to 4/4 (bar 1: bes'2. bes'8 g'8; bar 2: g'4. f'8 f'4. f'8; bar 4: f'2 r4. f'8; bar 40: f'2 r4. bes'8); bar 11 (Gmaj7): the scan's rhythm sums to 3.5 beats; g'4. was used on beat 1.5 to fill the bar; bar 24/25 and 30/31: the tie/slur across the barline into c''1 is written as a slur from f'8 to c''1 |
| [Mevlevia](../src/openbook/m/mevlevia.ly.tera) | rbk1:290 | chord A7 vs A9/Amaj7 (small raised 7); F#7b9 raised figure; last bar small flagged 8th + ink smudge omitted, final chord Eb/B; D-A slur omitted; bar 25 third 16th D or E; plain C/F after C#/F# written sharp by carry rule |
| [Mi Boj a Samba](../src/openbook/m/mi_boj_a_samba.ly.tera) | rbk3:194 | low notes (b3/a3) have no clear ledger lines; last row ending unmarked |
| [Milano](../src/openbook/m/milano.ly.tera) | rbk1:294 | dotted/double-dotted half head between G and A read as G (bars 1,6); 2nd-ending last eighth Bb by carry; A-7 vs A7 as written; F-section 3rd-bar 8th group pitches by zoom |
| [Minor Mishap](../src/openbook/m/minor_mishap.ly.tera) | rbk2:237 | bars 1, 3, 9, 11, 25, 27, 31: the triplets are drawn with two beams in parts of the scan, but rhythmically function as eighth-note triplets (1 beat) to sum to 4/4; bar 15 (G+7 C+7): the 6th eighth note is written as ees'8 (no natural printed in scan); verify whether e'8 is intended over C+7; bar 16 (Fm): the final eighth pickup to B has a natural sign (e''8) leading into ees''8 |
| [Minor Mood](../src/openbook/m/minor_mood.ly.tera) | rbk2:238 | A bar 8: the triplet is drawn with two beams in the scan, written here as an eighth-note triplet (1 beat) to sum to 4/4; A bar 12 (D7 C7b9): the first four eighths are read as ges''8 aes''8 ges''8 f''8; B bar 8 (After Solos, Fm): the second eighth note has a sharp in the scan (b' in Bb transposition's cis''); written here as b'8 natural matching the Bb transposition |
| [Moak's Shop](../src/openbook/m/moaks_shop.ly.tera) | rbk2:239 | B bar 2 (Ebm7 Ab7): the first dotted quarter is read as fis'4. (sharp in scan, enharmonic for ges'); A bar 4 (Dbm7 Gb7) and parallel A' bar 4: the last two eighths are read as e''8 f''8 |
| [Modesty Blues](../src/openbook/m/modesty_blues.ly.tera) | rbk2:241 | A/A' bar 5 rhythm restored from Bb edition; B bar 6 triplet pitches |
| [Molten Glass](../src/openbook/m/molten_glass.ly.tera) | rbk1:298 | bar 8 low notes G#3 B3 (ledger lines unclear) and A-flat dotted quarter (two accidentals); bar 12 low notes read C#4 C4 C#4; bar 14 first chord E vs B maj7; G vs G# maj7 bar 12 beat 3; bar 4 accidental reasoning; bar 15/16 G4 vs F4 heads |
| [Monk's Sphere](../src/openbook/m/monks_sphere.ly.tera) | rbk2:243 | bar 2/10 chromatic 16th run accidentals; bar 12 1st ending triplet |
| [Montage](../src/openbook/m/montage.ly.tera) | rbk1:300 | bars 10/14/coda 2: blotted run with cautionary accidentals; bar 16 naturals before D and G and flat before Bb smudged; ornamental curl in bar 6 omitted; key changes written in voice (2 sharps then 5 flats) |
| [Move](../src/openbook/m/move.ly.tera) | rbk2:250 | B bars 5 and 7 (Cmi7 and C7): the scan writes only 3 beats (dotted quarter, eighth with a tie, two eighths); transcribed as dotted quarter, eighth tied to quarter, two eighths so the following syncopation ties across the barline; A bar 4: F°7 is printed as F07 |
| [Moving Out](../src/openbook/m/moving_out.ly.tera) | rbk2:251 | Intro bar 1 beat 3-4 and bar 2: the hits are printed as eighth notes after rests; transcribed as dotted-quarter rest + eighth note to fill 4/4; Intro bar 4 beat 2-4: `c''8` on beat 2-and could be `cis''8` (no accidental printed); A bar 1 has a left repeat barline in the scan with no matching right repeat barline; omitted |
| [Mr. Clean](../src/openbook/m/mr_clean.ly.tera) | rbk2:227 | bar 4: 16th-note beaming and tie on `f'16 ~ f'8` are difficult to read in the handwriting; bar 8: ghost/muted `x` noteheads under beats 1-2 are omitted |
| [Mr. Jin](../src/openbook/m/mr_jin.ly.tera) | rbk1:app7 | upper melody voice only; A bars 2 and 6 padded to 2/2; bar 8 descending run accidentals to verify |
| [Mr. Jones](../src/openbook/m/mr_jones.ly.tera) | rbk2:253 | none (head cross-checked against Bb edition; solos vamp in Doc) |
| [Mr. Magic](../src/openbook/m/mr_magic.ly.tera) | rbk2:254 | A bar 2: the first three notes are beamed as eighth notes followed by a quarter rest and two eighths (3.5 beats); transcribed as `c'8 c'8 c'4 r4 g'8 g'8` to complete 4/4; A bar 5 beat 3: `g'4` is written as a quarter note to complete 4/4 (looks slightly flagged/slurred in the handwriting) |
| [Mr. Sims](../src/openbook/m/mr_sims.ly.tera) | rbk2:255 | A bar 3 beat 4: `d''4` over Db has no accidental printed (could be `des''4`); A bar 10 beat 3: `aes'2` over B7 (enharmonic G#) has no accidental printed (could be `a'2`); B (Solos) bars 11-12: printed as a two-staff chordal turnaround over bass C-D-Eb-F without chord symbols; written here as rests with `c2:m d2:m7.5- | ees2:maj7 f2:m7` |
| [Mrs. Miniver](../src/openbook/m/mrs_miniver.ly.tera) | rbk2:256 | A/C bars 1-3 two eighth rests transcribed as r4 r8; B bar 4 beat 3 a'4 notehead |
| [Muezzin'](../src/openbook/m/muezzin.ly.tera) | rbk3:205 | last chorus D7 bar: last two eighths aes/aes (maybe a natural); tie over first-ending repeat omitted; solo repeat sign and coda route not encoded |
| [Mystic Touch](../src/openbook/m/mystic_touch.ly.tera) | rbk2:243 | bar 2 dyad/single notes; bar 6 ges'8 vs Bb f'8; bar 15 e'1 vs Bb ees'1; bar 16 bes'4. a'8 |
| [Nancy Joe](../src/openbook/n/nancy_joe.ly.tera) | rbk2:265 | bar 12 turnaround (Bm7b5) |
| [Neal's Blues](../src/openbook/n/neals_blues.ly.tera) | rbk3:209 | bars 11-12 chord stabs: only top notes guessed; bar 4 lower voice omitted |
| [Night Dreamer](../src/openbook/n/night_dreamer.ly.tera) | rbk1:321 | dotted quarters read as Bb by accidental carry (bars 3,7,15); bar 7/15 small accidentals; bar 10 dot not counted; bar 12 final 16ths D-C; vamp rhythm/bass not transcribed |
| [No Splice](../src/openbook/n/no_splice.ly.tera) | rbk2:268 | A bar 4 g''4.; A bar 6 beat 4 16ths from Bb; A bar 8 r4.; D bar 1 high register |
| [North Atlantic Run](../src/openbook/n/north_atlantic_run.ly.tera) | rbk2:266-267 | Intro bars 6,10 a'4.; B bar 1 5-note triplet; C bars 13-14 r2/bes'4. |
| [Now He Beats The Drum-Now He Stops](../src/openbook/n/now_he_beats_the_drum_now_he_stops.ly.tera) | rbk3:215 | m13 chord split; m17 8vb dyad; m18 G+7 start |
| [Number 6](../src/openbook/n/number_6.ly.tera) | rbk3:217 | stray barlines ignored; m4 last notes by accidental carry; m23 is a 3.5-beat bar (7/8); m20 ais |
| [Nutville](../src/openbook/n/nutville.ly.tera) | rbk2:269 | bars 1/5/13 appoggiatura dyad; bar 22 beat 4 pickup dyads |
| [Olhos De Gato](../src/openbook/o/olhos_de_gato.ly.tera) | rbk1:328 | m13 accidental read as Eb and chord as Amaj7(#11); m7/9/11 first note Gb; last-bar/END structure as printed |
| [Olinoqui Valley](../src/openbook/o/olinoqui_valley.ly.tera) | rbk1:app8 | A bars 8-9, 11 & B bar 4 rhythms/pitches |
| [On The Sly](../src/openbook/o/on_the_sly.ly.tera) | rbk3:220 | no end repeat sign printed; m5 last note B vs A; falls omitted |
| [On the Stairs](../src/openbook/o/on_the_stairs.ly.tera) | rbk2:277 | none (cross-checked against Bb edition) |
| [On the Trail](../src/openbook/o/on_the_trail.ly.tera) | rbk2:270 | bar 9 whole note (bes' vs aes') |
| [One Foot In The Gutter](../src/openbook/o/one_foot_in_the_gutter.ly.tera) | rbk2:276 | A2/A3 bar 4 dotted-eighth rest + sixteenth Ab4; start-repeat barline with no end-repeat |
| [One For Daddy-O](../src/openbook/o/one_for_daddy_o.ly.tera) | rbk2:278 | corrected composer spelling to Nat Adderley; parenthesized chords kept without parens |
| [Open Your Eyes, You Can Fly](../src/openbook/o/open_your_eyes_you_can_fly.ly.tera) | rbk1:332 | key signature read as none; B bar 14 eighth B natural vs flat; chord positions in A bars 13-14; Fine not marked |
| [Opus De Funk](../src/openbook/o/opus_de_funk.ly.tera) | rbk2:278 | bar 10 F7 placed on beat 3 (half-bar Cm7/F7) |
| [Out Back Of The Barn](../src/openbook/o/out_back_of_the_barn.ly.tera) | rbk2:280 | bars 7/15/17 ghosted X-notes adjusted to fit 4/4 (F#16 G16 A8 Bb8) |
| [Ow!](../src/openbook/o/ow.ly.tera) | rbk3:230 | last D of bars 1/3/5 read as D flat by accidental carry (no sign printed); m7 second D flat |
| [Oye Como Va](../src/openbook/o/oye_como_va.ly.tera) | rbk2:403 | prompt title typo Oye Como Ya; Intro bar 3 B4 dotted-quarter to fill 4/4 |
| [Panhandle Hook](../src/openbook/p/panhandle_hook.ly.tera) | rbk3:232 | opening bass-clef vamp (line 1) omitted; head only; no end repeat sign printed |
| [Passport](../src/openbook/p/passport.ly.tera) | rbk3:234 | 2nd ending bar 2 chord assumed Bb maj7; some low-register pitches (G3/F#3/G#3) read by ledger counting |
| [Patterns](../src/openbook/p/patterns.ly.tera) | rbk2:284 | A5/7 B5/7 C2 last eighth Fb4 vs Gb4; C6 C8 C10 printed accidentals |
| [Patz Blues](../src/openbook/p/patz_blues.ly.tera) | rbk3:235 | C-flat (B natural) after 8th rest in section B bars 3-4 read as printed; bass staff omitted (piano part) |
| [Pearlie's Swine](../src/openbook/p/pearlies_swine.ly.tera) | rbk1:341 | m17 first two notes (B dotted-8th + F#/G 16th) hand-drawn ambiguity; ledger-line runs in m5/m23 (B A B C#); last bar cut at page edge (C# q, q rest, half rest); accents not transcribed |
| [Pee Wee](../src/openbook/p/pee_wee.ly.tera) | rbk1:342 | followed Real Book Vol 1 scan chords (Eb7, Dbmaj7(#11), Ebm9(b5)); other scan differs in m2,3,5,6,7,19; m8 first quadruplet note Ab3 uncertain |
| [Peggy's Blue Skylight](../src/openbook/p/peggys_blue_skylight.ly.tera) | rbk1:343 | dyads (thirds) m2-4,6-8 hand-drawn; triplet pitches m10/m26 +-1 step; m21/22 flat before 2nd note read literally as Cb; m23 sharp note and triplet uncertain; last note dot; glissando/staccato not transcribed |
| [Perdido Line](../src/openbook/p/perdido_line.ly.tera) | rbk2:290 | A2 low ledger-line eighths; A4 D12 last two eighths; C6 C8 eighth runs |
| [Petits Machins](../src/openbook/p/petits_machins.ly.tera) | rbk2:294 | B1 beat 2.5-4 rhythm; B3 Bb4; B7 triplet dyads; B9-10 upper note Ab5 |
| [Pfrancing (No Blues)](../src/openbook/p/pfrancing_no_blues.ly.tera) | rbk1:348 | beat-4 high figure (bars 1,3,5,6,9) read as B5/Bb5 level, octave/last note could be off a step; bar 11 final dyad Ab4+D5 (D could be E), bar 11 beat 2 sixteenths Eb F F C |
| [Picadilly Lilly](../src/openbook/p/picadilly_lilly.ly.tera) | rbk3:239 | none major; form written as one section A (no rehearsal letters) |
| [Pithycanthropus Erectus](../src/openbook/p/pithycanthropus_erectus.ly.tera) | rbk1:350 | transcribed in full (record corrected from skipped); smudged time signature read as 4/4, key four flats; bar 6 chord D-7 or Db-7 and the held note in B uncertain |
| [Plain Jane](../src/openbook/p/plain_jane.ly.tera) | rbk1:app9 | A bars 2-4, 1st ending bar 2, End bar 2 padded rest |
| [Point Of Return](../src/openbook/p/point_of_return.ly.tera) | rbk3:241 | bar 3 of 7th system short in scan (B half tied to dotted quarter), written as held B; C-flat in 4th system; repeat has no start sign |
| [Prince of Darkness](../src/openbook/p/prince_of_darkness.ly.tera) | rbk1:354 | bars 3/7 rhythm dotted-quarter+eighth+half on C inferred from blurred eighth head; bar 4 third note B natural vs A; no key signature read (smudged); tie at repeat not written; chords bars 11-12 Bbmaj7 #5 #11 / #11 |
| [Prism](../src/openbook/p/prism.ly.tera) | rbk3:244 | last system bars regrouped into 4/4 (scan prints short bars); end repeat + coda signs written as volta; chord F#m7 / F maj7 split in bar 25 approximate |
| [Progression](../src/openbook/p/progression.ly.tera) | rbk2:299 | A3 A6-7 D6-7 high ledger-line notes; B1-2 dyads; B7-8 C1-2 pitches |
| [Pursuance](../src/openbook/p/pursuance.ly.tera) | rbk2:300 | bars 3/7 last quarter G4 vs Ab4; bar 5 beat 1 D4 vs Db4; bars 9-11 slashes as rests |
| [Quicksilver](../src/openbook/q/quicksilver.ly.tera) | rbk2:301 | A 1st/2nd endings beats 3-4; C7-8 F7 run; B 16-bar slashes as rests |
| [Rahsaan's Run](../src/openbook/r/rahsaans_run.ly.tera) | rbk3:246 | drum-solo chord stab not transcribed (rests); volta/coda structure as printed; D4 vs E4 in 2nd ending bar 2 pair |
| [Ramblin'](../src/openbook/r/ramblin.ly.tera) | rbk2:307 | A bar 1 beats 3-4 cramped; A bar 15 beats 2-4 rhythm slightly unclear |
| [Re-Re](../src/openbook/r/re_re.ly.tera) | rbk3:247 | m29 F+7 placed on beat 3 (scan between 2 and 3); m24 slanted line written as glissando |
| [Re: Person I Knew](../src/openbook/r/re_person_i_knew.ly.tera) | rbk3:248 | m7 printed barline after dotted half merged into one measure; coda sign has no To Coda text; chords C+9 written as C9#5 |
| [Reflections](../src/openbook/r/reflections.ly.tera) | rbk1:app11 | A bars 1, 4, 2nd ending bar 2, B bars 3, 8 |
| [Relaxin' At Camarillo](../src/openbook/r/relaxin_at_camarillo.ly.tera) | rbk3:249 | m4 mid-bar barline merged; m4 first note D vs E; m4/m6 unmarked B/E read as flat by accidental carry |
| [Resolution](../src/openbook/r/resolution.ly.tera) | rbk1:363 | last high fermata note read as C6 by analogy; intro written as rests; tempo marking Rock hard to read |
| [Road Song](../src/openbook/r/road_song.ly.tera) | rbk1:app12 | A bars 5-6 rhythm, B bar 5 pitches |
| [Rosewood](../src/openbook/r/rosewood.ly.tera) | rbk3:250 | last system (B pedal piano voicings) not transcribed; chord positions inside bars approximate; split barlines in m19/m23 merged |
| [Round Trip](../src/openbook/r/round_trip.ly.tera) | rbk2:307 | bar 2 C4 tie/slur cramped; bar 6 beat 1 missing dot; bar 12 beats 2-4 beaming ambiguous |
| [Rubberneck](../src/openbook/r/rubberneck.ly.tera) | rbk2:308 | A/A3 bar 4 and B bars 1, 8 missing quarter rest before pickup; B bar 4 C6 tie and 16th/8th rhythm ambiguous |
| [Saga Of Harrison Crabfeathers](../src/openbook/s/saga_of_harrison_crabpeathers.ly.tera) | rbk1:365 | m36 last half Bb4 vs C5; m54 quarter rest added; m49/51 first note G vs A; Eb/F flats |
| [Samba Du Bois](../src/openbook/s/samba_du_bois.ly.tera) | rbk2:311 | B bar 6 dotted-quarter/eighth rhythm; End bar 1 beat 4 D5 rhythm; End bars 3-6 tremolo slashes omitted |
| [Sambacide](../src/openbook/s/sambacide.ly.tera) | rbk3:258 | mid-measure barlines in m5 and m12 merged; chord positions in m16 and m25 approximate; repeated D sharp read by accidental rule; tempo/time 2/2 cut time |
| [Same Shame](../src/openbook/s/same_shame.ly.tera) | rbk1:366 | A/A' bar 6 triplet middle note Db; endings triplet notes; naturals in B bars 1 and 4; Fine without D.C |
| [Santurce](../src/openbook/s/santurce.ly.tera) | rbk3:256 | m4-6 chord positions approximate; carried accidentals (B natural, E flat) applied by rule; m31 G+7 on beat 3 |
| [Seabrook Revisited](../src/openbook/s/seabrook_revisited.ly.tera) | rbk3:259 | B part m1 first note Eb vs Db; accidentals of 6/8-feel half notes; cautionary sharp readings |
| [Seems To Me](../src/openbook/s/seems_to_me.ly.tera) | rbk3:262 | none |
| [Serenade To A Soul Sister](../src/openbook/s/serenade_to_a_soul_sister.ly.tera) | rbk2:316 | bar 12 triplet read as C-Cb-Bb (confirmed by Bb scan) |
| [Serene](../src/openbook/s/serene.ly.tera) | rbk2:315 | bar 4 16th-triplet written as 8th-triplet for 4/4; bar 7 low A-B 16ths; bar 9-10 tie D vs B |
| [Serenity](../src/openbook/s/serenity.ly.tera) | rbk2:319 | bar 4 triplet F vs F#; bar 10 Eb4. for 4/4; bar 11 beat 3 Eb4 for 4/4 |
| [Serpent's Tooth](../src/openbook/s/serpents_tooth.ly.tera) | rbk3:263 | slash solo chorus written as rests; chord symbols B dim7 for B o7 |
| [Seventeen West](../src/openbook/s/seventeen_west.ly.tera) | rbk2:317 | bar 1 note 3 B natural as printed; bar 7-8 tie D5 and Eb-C-D2 |
| [Shades of Light](../src/openbook/s/shades_of_light.ly.tera) | rbk1:380 | pitches read from blobby hand-drawn heads, may be off a step: lead-in (B5 or A5), bar 5-6 eighth pairs, bar 13 half note (B4/A4); key signature overwritten by time signature, written in C with accidentals |
| [Short Riff](../src/openbook/s/short_riff.ly.tera) | rbk2:356 | bar 5 beats 3-4 D-Eb-Eb-E; bar 10 beats 3-4 Eb-C-B-Bb |
| [Short Stop](../src/openbook/s/short_stop.ly.tera) | rbk2:322 | bars 2,6,10 F-F-G; bar 12 F-Eb-D |
| [Shutter Bug](../src/openbook/s/shutter_bug.ly.tera) | rbk2:322 | bars 17-18 two-note rhythm and cautionary flat on des'' |
| [Silver's Serenade](../src/openbook/s/silvers_serenade.ly.tera) | rbk2:320 | bar 1 omitted stray sharp on Em dyad; bar 14 aes'8 |
| [Sippin' At Bell's](../src/openbook/s/sippin_at_bells.ly.tera) | rbk2:325 | bar 8 ees'4 ges'4; coda barlines and fermata regularized to 4/4 |
| [Skating in Central Park](../src/openbook/s/skating_in_central_park.ly.tera) | rbk1:384 | B bars 4-8 flats read from flat-sign position (Bb vs Cb); last-bar run before D (A flat vs A natural); key sig overwritten by 3/4, written in C; Fine placement under bar 15 of A; repeat dots at end of B not written |
| [Slipped Disc](../src/openbook/s/slipped_disc.ly.tera) | rbk2:326 | C bar 8 and tag bar 1 beat counts completed |
| [Slowly Gone, Bygone](../src/openbook/s/slowly_gone_bygone.ly.tera) | rbk1:385 | main-section bar 5 (beaming/rhythm reconstructed to fill 4 beats), bar 7 (D#/F# and rhythm unclear), bar 13 first note A or B; end-of-page repeat sign treated as repeat of main section |
| [Something From Everyone](../src/openbook/s/something_from_everyone.ly.tera) | rbk3:273 | no tempo marking on page; slash bar at end written as rest; repeat start placed before bar 9 (first bar of 32-bar form) |
| [Sometime Ago](../src/openbook/s/sometime_ago.ly.tera) | rbk1:392 | ending1 m1 and ending2 m1/m3/m9: very high blotted notes (A5/G5 read, could be a step off); ending1 m3 G natural over E7 (no sharp written); ending2 m7 chord Bb7 vs Bb-7; repeat sign at end of last system unclear |
| [Song For Bilbao](../src/openbook/s/song_for_bilbao.ly.tera) | rbk2:332 | A bar 1 Eb5 cross-checked with Bb scan; B bar 1 beats 4-6 |
| [Song For My Lady](../src/openbook/s/song_for_my_lady.ly.tera) | rbk2:317 | B bar 12 B3; B bars 13-16 C5 trill vs Bb scan |
| [Song For Sisyphus](../src/openbook/s/song_for_sisyphus.ly.tera) | rbk3:274 | bars 19 and 31 add up to only 3.5 beats on the page (written as 7/8 bars with partial); B+7b9 chord symbols placed on barline |
| [Soultrane](../src/openbook/s/soultrane.ly.tera) | rbk2:334 | B bar 3 B4 natural cross-checked with Bb scan |
| [Sound Lee](../src/openbook/s/sound_lee.ly.tera) | rbk2:335 | bar 16 B5; bar 22 Gb5/Ab5; bars 30-32 dyads |
| [Speak Like A Child](../src/openbook/s/speak_like_a_child.ly.tera) | rbk2:336 | composer corrected to Herbie Hancock; A bars 3-4 cue omitted |
| [Spiral](../src/openbook/s/spiral.ly.tera) | rbk2:338 | A bar 3/5 Bb vs B natural; B bar 1 triplet tie |
| [Spirit Samba](../src/openbook/s/spirit_samba.ly.tera) | rbk3:278 | bar 7 C-flat reading; bar 14 natural sign on c''; hollow note heads not machine-checked |
| [Squirrel](../src/openbook/s/squirrel.ly.tera) | rbk3:282 | none |
| [Straight Life](../src/openbook/s/straight_life.ly.tera) | rbk2:343 | Intro bass ostinato noted in Doc; A bar 22 rhythm on last three notes |
| [Strayhorn 2](../src/openbook/s/strayhorn_2.ly.tera) | rbk2:344 | A bar 3/7 f''4 vs f''8; B bar 1 g'4 vs g'8; B bar 3 r8. g'16; C bar 3 cis'' b' |
| [Sub-Conscious-Lee](../src/openbook/s/sub_conscious_lee.ly.tera) | rbk2:348 | bar 1 g'2; bars 4-5 beaming/subdivision; bar 20 overlapping triplets |
| [Summer In Central Park](../src/openbook/s/summer_in_central_park.ly.tera) | rbk2:349 | B bars 4/7/8/11/12 8th vs 16th beams; C bar 8 triplet |
| [Sunshine Express](../src/openbook/s/sunshine_express.ly.tera) | rbk2:351 | C bars 10/12/14 8th vs 16th beams; C bar 11 parenthesized cue omitted |
| [Swing Dentz Swing](../src/openbook/s/swing_dentz_swing.ly.tera) | rbk3:292 | no D.C. al Coda text printed; tie at end of first ending back to repeat omitted |
| [Sy Clone](../src/openbook/s/sy_clone.ly.tera) | rbk3:295 | bar 9 stray bar line / rhythm reconstructed; F7 printed an eighth early |
| [Syeeda's Song Flute](../src/openbook/s/syeedas_song_flute.ly.tera) | rbk2:354 | spans pp. 354-355; C bar 9 chord G vs E; solo changes omitted |
| [T.J.R.C.](../src/openbook/t/t_j_r_c.ly.tera) | rbk3:296 | beat of Ab7 (bar 5) and D dim (bar 6) chord changes inferred from label position |
| [Tadd's Delight](../src/openbook/t/tadds_delight.ly.tera) | rbk2:357 | cautionary flats on Bb4 in B bar 2 and D bar 2 |
| [Tautology](../src/openbook/t/tautology.ly.tera) | rbk2:360 | upper staff only for bars 1-3 & 25-27; A/D bar 6 triplet & C bar 6 high notes |
| [Teenie's Blues](../src/openbook/t/teenies_blues.ly.tera) | rbk2:361 | bars 2 & 12 Db4 vs Bb-book D4/E4; bar 9 beat 2.5 G4 vs Gb4/Ab4 |
| [The Chase](../src/openbook/t/the_chase.ly.tera) | rbk2:59 | A bar 8 (1st ending) B4-natural, B 8 bars of comping slashes |
| [The Core](../src/openbook/t/the_core.ly.tera) | rbk2:66 | bar 11 beat 1-2 r8 ees''4 des''8, bar 16 6 eighths in scan (added r4 on beat 4) |
| [The Disguise](../src/openbook/t/the_disguise.ly.tera) | rbk1:app4 | no chords (doChords=false); bar 9 padded to 4/4; bars 10-12 rhythms/accidentals approximate |
| [The Drive](../src/openbook/t/the_drive.ly.tera) | rbk2:81 | B bar 2 F4 natural; B bar 7 Ab4 vs A4 natural |
| [The Jody Grind](../src/openbook/t/the_jody_grind.ly.tera) | rbk2:183 | bar 10 (B7+4): the second eighth note is read as Fb5 (written with a flat in front of F5/Eb5); verify against a recording whether Fb or F natural/Gb is intended; bar 12: the final pickup grace note and eighth note are parenthesized in the scan for repeats |
| [The Kicker](../src/openbook/t/the_kicker.ly.tera) | rbk2:198 | none |
| [The Last Page](../src/openbook/t/the_last_page.ly.tera) | rbk2:204 | B bar 8, C bar 8, C bar 10: scan marks caesura (//) after the fermata |
| [The Loop](../src/openbook/t/the_loop.ly.tera) | rbk3:178 | m12 first note Bb (no accidental on scan; m28 has natural); m39 quadruplet dot ignored |
| [The Magician In You](../src/openbook/t/the_magician_in_you.ly.tera) | rbk1:280 | Intro bass riff omitted; B repeat dots differ between C and Bb scans |
| [The Meaning of the Blues](../src/openbook/m/meaning_of_the_blues.ly.tera) | rbk3:192 | none noted; proofread against scan |
| [The Monster and the Flower](../src/openbook/m/monster_the_flower.ly.tera) | rbk3:200 | B bars 10-13 ces/c natural readings; tie over B repeat omitted; coda navigation text absent |
| [The Real Guitarist](../src/openbook/r/real_guitarist.ly.tera) | rbk1:358 | m6 first note C# vs other; chord root F vs E; m12 last triplet notes E D vs F E |
| [The Scene Is Clean](../src/openbook/t/the_scene_is_clean.ly.tera) | rbk2:411 | Intro bar 4 2nd-x F#4 cue; A bar 4 final rest; A 1st ending bar 4 rests; A 2nd ending bar 1 Db5 cue omitted |
| [The Sphinx](../src/openbook/t/the_sphinx.ly.tera) | rbk1:app4 | no chords (doChords=false); clean reading |
| [The Thumper](../src/openbook/t/the_thumper.ly.tera) | rbk2:356 | bar 9 beat 2 beamed pair read as eighth notes F and E |
| [The Whopper](../src/openbook/t/the_whopper.ly.tera) | rbk2:395 | bass line omitted; check A bar 2, bar 7 seven-eighth-note bar, bar 10 rhythm |
| [Theme From Maxine](../src/openbook/t/theme_from_maxine.ly.tera) | rbk3:302 | pickup note B3 had no visible ledger line; 4-bar tag repeated with fermata written out as printed |
| [Then I'll Be Tired Of You](../src/openbook/t/then_ill_be_tired_of_you.ly.tera) | rbk3:303 | sections A-D editorial (no rehearsal letters); chord beat positions approximated from symbol placement |
| [Thier's Tears](../src/openbook/t/theirs_tears.ly.tera) | rbk3:307 | title printed Thier's Tears; chord beat positions approximated; second half written out as printed |
| [Things To Come](../src/openbook/t/things_to_come.ly.tera) | rbk2:366 | B bar 7 last 3 eighths; B bar 8 missing quarter rest added |
| [Three Flowers](../src/openbook/t/three_flowers.ly.tera) | rbk1:429 | bar 10 1st ending B4 natural inferred from Bb scan |
| [Thyme's Time](../src/openbook/t/thymes_time.ly.tera) | rbk3:312 | bar with last two notes read as Db/Cb (flats printed); chord splits in 2nd-ending bar 2, Em7/A7, Dm7/G7b9 placed by symbol position; coda bar 2 tie not printed; sections/form (volta, to coda, solo changes in 4/4) editorial reading |
| [Tidal Breeze](../src/openbook/t/tidal_breeze.ly.tera) | rbk3:314 | dots above notes not transcribed; chord positions in bars 8, 9, 11, 16 placed by symbol position |
| [Times Lie](../src/openbook/t/times_lie.ly.tera) | rbk3:316 | repeat start (assumed bar 1) not marked on scan; tied F# across last bars of C section read from scan |
| [Tiny Capers](../src/openbook/t/tiny_capers.ly.tera) | rbk3:319 | chord placement of G+7 (beat 3) and C#dim7 (beat 4) inferred from label position; bar 23 E flat (no accidental printed) |
| [Tippin'](../src/openbook/t/tippin.ly.tera) | rbk2:372 | A 1st ending bar 2 beats 1-2 read as r8 d''4 c''8 |
| [Tis'](../src/openbook/t/tis.ly.tera) | rbk3:320 | scan slightly skewed; repeat start assumed at bar 1; accents omitted |
| [To Kill A Brick](../src/openbook/t/to_kill_a_brick.ly.tera) | rbk3:321 | grace note C# in bar 2; extra vertical lines in bars 6-7 read as non-barlines (bars add to 4 beats); dotted F# half in bar 1 inferred from bar length |
| [Tomorrow's Destiny](../src/openbook/t/tomorrows_destiny.ly.tera) | rbk2:373 | D bar 4 and Coda bar 4 padded to 4/4; D bar 6 16th-note turn/triplet |
| [Trance](../src/openbook/t/trance.ly.tera) | rbk1:435 | system 5 bar 1 2nd chord confirmed via Bb scan; open solo/cue bars and coda 5-tuplet |
| [Trane's Blues](../src/openbook/t/tranes_blues.ly.tera) | rbk2:376 | bar 11 second note read as D natural (no flat printed) |
| [Tune 88](../src/openbook/t/tune_88.ly.tera) | rbk3:326 | bar 6 and bar 10 sixteenth runs; carried accidentals; rhythm slash staff and accents omitted; repeat start assumed |
| [Turnaround](../src/openbook/t/turnaround.ly.tera) | rbk2:377 | doChords=false (walking bass staff only); bars 11-12 low dyads and triplet sharp |
| [Two Not One](../src/openbook/t/two_not_one.ly.tera) | rbk2:378 | A/D bar 6 beat 4 (b8 c'); C bar 1 beat 4 (g'); C bar 7 triplet grouping |
| [Vonetta](../src/openbook/v/vonetta.ly.tera) | rbk2:379 | A/A' bar 1 double-beamed pairs read as eighth notes; A bar 6 beats 1-2 rhythm |
| [Wail](../src/openbook/w/wail.ly.tera) | rbk3:331 | E dim7 chord on beat 3 in bars 1/9/25 (could be 2.5); eighth-run accidentals in bars 3,11,14,19; bar 13 last note D flat by carry |
| [Walk Tall](../src/openbook/w/walk_tall.ly.tera) | rbk2:382 | A bars 1, 3, 5 beat 2 double-beamed f'-g' read as eighth notes |
| [Wall Street](../src/openbook/w/wall_street.ly.tera) | rbk2:383 | A bars 2/6/10/14 beat 1 filled notehead read as half note; grace notes in bars 4/8 omitted |
| [Wall-Eye Blues](../src/openbook/w/wall_eye_blues.ly.tera) | rbk3:332 | coda handled as 2nd ending; coda f half note has no incoming tie on scan |
| [Waltz For A Lovely Wife](../src/openbook/w/waltz_for_a_lovely_wife.ly.tera) | rbk1:449 | bar 4 triplet/ledger-line notes smudged (D D C best reading); bars 7-8 tied half E4 vs F4; bar 11 third note E5 vs D5; chord G in bar 1 (not C); solo-fill bars 13-16 written as rests |
| [Waltzin'](../src/openbook/w/waltzin.ly.tera) | rbk1:451 | bar 12 ledger-line flat note read as Cb4 (could be Bb3); bar 21 last triplet note F4; bars 23-24 curved line written as slur; bar 23 chord F#m7/B vs F#m7b5/B; several tiny sharps/flats read as printed |
| [Water Colors](../src/openbook/w/water_colors.ly.tera) | rbk2:385 | bar 12 high ledger-line accidentals (b''4. a''8 a''4) |
| [Watersign](../src/openbook/w/watersign.ly.tera) | rbk2:386-387 | intro dyads top voice only; check 16th-note syncopations in melody |
| [Webb City](../src/openbook/w/webb_city.ly.tera) | rbk2:414 | check pickup triplet, bar 6 Eb-6 line, A2/A3 bar 8 Db vs D |
| [Weekend Blues](../src/openbook/w/weekend_blues.ly.tera) | rbk2:389 | check bars 2/18 rhythm and bar 15 pitches |
| [Wendy](../src/openbook/w/wendy.ly.tera) | rbk2:390 | none |
| [Wes Side Stroll](../src/openbook/w/wes_side_stroll.ly.tera) | rbk3:336 | grand staff, melody only; 3 bars on p2 sys2 (treble staff missing in scan) left as spacers; 2nd ending chords assumed; 3-chord bar beats uncertain; solo changes omitted |
| [Why Did I Choose You](../src/openbook/w/why_did_i_choose_you.ly.tera) | rbk3:344 | triplet of half+quarter read from '3' signs; Gm maj7 written m7+; no natural sign on bar-4 whole note read as Eb |
| [Wild Flower](../src/openbook/w/wild_flower.ly.tera) | rbk1:464 | no key signature found (flats written as shown); bar 4 last eighth B vs C (C used, as bar 12); curved line bars 21-22 written as slur |
| [Wow](../src/openbook/w/wow.ly.tera) | rbk2:397 | check A bar 4 line, A' bar 9 rhythm, B 16th-note runs |
| [Wrong Is Right](../src/openbook/w/wrong_is_right.ly.tera) | rbk2:398 | bar 10 beat 4 (Cb5 vs C5), bar 19 (G4-Fb4), bar 20 (completed 7/8 to 4/4), bars 22/24 (Fb5-Eb5-Db5-Bb4), bars 29-30 (E5 vs Eb5) |
| [Yana Amina](../src/openbook/y/yana_amina.ly.tera) | rbk2:400 | Intro top voice only (grand staff in scan), A bars 11/15 (completed 6/8 to 4/4), A bar 19 (completed 7/8 to 4/4), A bar 24 (D5/A4 vs Db5/Ab4) |
| [You Better Leave It Alone](../src/openbook/y/you_better_leave_it_alone.ly.tera) | rbk2:399 | 5/8 pickup (\\partial 8*5), bar 2 sixteenths, bar 12 beat 4 (Bb4 vs B4), bar 14 beat 2 (d'4) |
| [You're Everything](../src/openbook/y/youre_everything.ly.tera) | rbk3:356 | long 2-page tune; dense accidentals read via notehead detection; whole form put in one section A with a repeat; D.S. al Coda on fermata bar; a few tied-note accidentals (courtesy naturals) interpreted |

Skipped (not in the book):

| Tune | Book | Reason |
| --- | --- | --- |
| And Now The Queen | rbk1 | handwritten piano grand-staff fragment: tiny smudged notes and accidentals, no chord symbols, no meter, unreadable in zoomed crops |
| And On The Third Day | rbk1 | Zoomed every system at 220-400 dpi: intro is unpitched rhythm slashes; the melody is a fragmentary handwritten line with unreadable accidentals and rhythms (smudged 16th groups, ambiguous ties/grace notes) in well over a quarter of the bars; not reliably transcribable |
| Angela | rbk3 | scan too smeared: about 8 of 20 bars are dense 16th runs with unreadable heads and accidentals |
| April Joy | rbk1 | Zoomed all systems at 220-400 dpi: key signature unreadable (sharps vs flat), pickup bar rhythm cannot be made to add up, and the A section sits on 3-5 ledger lines above the staff in dense stacked heads with no 8va, so pitches/rhythm are unreliable for most bars |
| Armando's Rhumba | rbk3 | rhythm of several bars (those marked 3) does not add up on the scan; two-note chords, segno/coda/D.S. over two pages; too uncertain |
| Around Again | rbk1 | Zoomed at 220 dpi: genuine piano score on grand staff, no chord symbols anywhere; right hand is 10-note runs and hands cannot be separated into melody plus changes |
| Avalon Place | rbk3 | stacked chord voicings in the figure plus dense chromatic runs with many accidentals; melody not reliably separable |
| Ay Arriba! | rbk1 | Zoomed pages 34-35 at 220 dpi: piano arrangement of two-note/three-note block voicings over a notated bass staff, sparse chord symbols, no separable single melody line |
| Batterie | rbk1 | Zoomed at 220 dpi: Carla Bley piano piece on grand staff, no chord symbols, no time signature, chromatic line with bass-staff counterpoint; no melody plus changes |
| Beside Myself | rbk3 | piano arrangement with block-chord voicings under/over the melody, ad-lib intro and slashed solo bars, continues on next page; melody not cleanly separable |
| Canyon Song | rbk1 | constantly changing mixed meters (7/8, 11/8, 9/8, 4/4, 5/4, 3/8...) with illegible numerals, 2-staff intro, slash chords; meter cannot be determined reliably |
| Celia | rbk3 | two-page written-out solo (Celia p.1-2, ~50 bars) with dense chromatic 16th runs, many accidentals and triplets; cannot be read reliably by eye |
| Chelsea Bells | rbk1 | written as three-staff piano score (block-chord voicings in top staff, piano and bass staves); melody line not separable |
| Colors Of Chloe | rbk1 | three-staff piano/bass score (rubato intro, block-chord piano, bass ostinato, melody mostly slashes/sustained notes with D.C-type repeats); melody not separable |
| Cool Eyes | rbk3 | two-page (rbk3:56-57) written-out bop solo of about 60 bars with dense chromatic runs, ledger-line notes and a second voice; not reliably readable by eye |
| Double Clutching | rbk3 | two-staff two-voice duet (blues, each system has two interlocking melody staves); no separable single melody line |
| Ecclusiastics | rbk1 | section A is slash notation plus crammed 32nd-note runs with stacked accidentals, no time signature and bar lengths unclear; more than a quarter of melody unreadable |
| Eiderdown | rbk1 | staff lines in the scan are thick merged slabs; note heads sit between/on lines indistinguishably at 220-500 dpi and guide.py lines did not align, so pitches (and some bar rhythms) could not be read reliably |
| Eighty One | rbk1 | zoomed crops: bars 1-2 and 4 of A are smeared clusters of overlapping noteheads on blurred staff lines (illegible), same for B bar 1-2; far more than a quarter unreadable |
| El Gaucho | rbk1 | zoomed crops: melody blurred, noteheads fused to staff lines; time signature and key signature undecidable; bars 5-8 have double-note clusters with a separate bass-line staff; rhythm of bar 1-2 does not add up; too much unreadable |
| Empathy | rbk1 | zoomed crops: piano part with stacked left-hand voicings; melody in the 4th-6th systems runs on many ledger lines above the staff fused with sharps; chord symbols exist only for about half the bars (modal names like 'G lyd.'), the rest only as piano voicings |
| Epilogue | rbk2 | piano grand-staff score with chord voicings and no separable melody line |
| Exercise #3 | rbk1 | zoomed crops: 16th-note lines on ledger lines A5-C6 fused with sharps and beams, bar 1 rhythm (rests vs flagged notes) undecidable, 8va passage, two-ending unison interlude |
| Exercise #6 | rbk1 | melody staff lines are missing in the scan for most systems (notes float without a staff, clusters of unreadable accidentals); pitches cannot be determined |
| Fables Of Faubus | rbk1 | scan warped and blurred in zoomed crops: key signature illegible, smeared 32nd-note runs and tuplets in the intro and several bars, notes on slanted staff cannot be pitched reliably |
| Falling Grace | rbk1 | key signature is an illegible smudge in the zoomed crop (blob on the clef of both staves, number of flats cannot be counted), and the harmony changes key every few bars so it cannot be inferred; every pitch depends on it |
| Family Joy | rbk1 | handwritten page: dense unaligned 16th-note runs with smudged accidentals, no key signature, alternating 5/4 and 4/4 with piano-style stacked chord notes; pitches and rhythms not reliably readable in zoomed crops |
| Fee-Fi-Fo-Fum | rbk1 | zoomed crops: most melody notes sit on hand-drawn ledger lines above the staff (A5 vs B5 ambiguous), with smudged flats and blobbed rests; more than a quarter of pitches unreliable |
| Fields We Know(The) | rbk1 | zoomed crops: most notes are tiny T-shaped heads hanging off ledger lines below the staff, with tangled sharps/double-sharps and flats against the heads; accidentals and ledger counts cannot be read reliably across most bars |
| Five Hundred Miles High | rbk1 | duplicate of 500_miles_high.ly.tera |
| Flags | rbk1 | melody-plus-bass-line score in alternating 4/4 and 6/4 with no chord symbols at all; chords would have to be invented from the bass staff |
| Follow Your Heart | rbk1 | 3-staff 11/8 ensemble score (melody, guitar voicings, bass); zoomed crops show smudged accidentals and chords given only as a few sus4 labels, no reliable lead sheet |
| Fortune Smiles | rbk1 | rubato 4-bar intro is a held chord with bass cues, bar 8 is a cluster of accidentals, and the quarter notes in the A section sit between G and A with ambiguous rhythm stems; melody staff mixed with bass-line cues, so form and pitches could not be read reliably |
| Four Winds | rbk1 | melody-plus-bass-line score in alternating 4/4 and 3/4 with no chord symbols anywhere; chords would have to be invented from the bass staff |
| Free | rbk2 | unbarred free-time notation with unmeasured tremolos and a 15-second drum solo |
| Gary's Waltz | rbk1 | second half (about 20 of 38 bars) is parallel two-note blocks whose heads and tiny accidentals merge into blobs at 450 dpi, so the top-note melody cannot be read; first half readable but not enough alone |
| Gemini | rbk1 | zoomed crops: intro bar is a stacked chord cluster with no readable pitches; bars in system 4 and 5 (rests, cluster notes below the staff, accidental-laden notes over C7#9/Bb chords) are illegible blobs; the long tied/slurred notes drift by a step between bars so ties cannot be confirmed |
| General Mojo's Well Laid Plan | rbk1 | piano grand-staff part: melody in tight parallel two-note dyads, clef changes mid-staff, note heads not resolvable in zoomed crops; no separable melody line |
| Gnu Blu | rbk3 | bars 7-10 are four-note block-chord voicings (about a third of the tune); top line not reliably separable by eye |
| Golden Lady | rbk1 | sections after the first 8 bars are dense blurry 16th-note runs (segno, coda, G-/G-(maj7) and A-/A-(maj7) sections) whose note heads cannot be resolved in 200-400 dpi crops and guide.py; well over a quarter of melody unreadable, plus unclear repeat/ending structure |
| Good Evening Mr. And Mrs.America | rbk1 | grand-staff intro ostinato with 16th/32nd figures, melody bars of tiny blurry 16th/32nd runs, 8va passages, solo fill, D.C./coda jumps; melody not separable or resolvable in zoomed crops |
| Grand Central | rbk1 | B-section systems (B7 / Bb-7 Eb7 Ab-7 G-7 C7 bars) are dense chromatic eighth-note runs with an accidental on almost every blurry note head and faint dashed staff lines; head pitches and accidentals not resolvable in 220-400 dpi crops and guide.py, so well over a quarter of the melody is unreadable |
| Green Mountains | rbk1 | two-staff piece (melody plus bass ostinato) with a key change every section and a clef change (bass clef system); long stretches of the melody sit 2-4 ledger lines above the staff as blurry clover-shaped heads whose ledger counts cannot be resolved in zoomed crops, so pitches are not reliable for well over a quarter of the tune |
| Grow Your Own | rbk1 | melody bars are dense, blurry sixteenth/eighth figures packed with accidentals (flats, sharps, naturals) whose note heads, accidentals and beaming cannot be resolved in 250 dpi crops; later bars also layered with second voice (stacked dyads); well over a quarter of the melody unreadable |
| H & H | rbk3 | written in block-chord voicings throughout; melody not separable by eye |
| Heartsong | rbk3 | voiced multi-note chords through much of the tune and two-staff-style repeats/endings; melody not cleanly separable |
| Hotel Hello | rbk1 | multi-voice piano part seen zoomed: dense three-to-four-voice 8th-note clusters in upper staff area plus a separate bass line, no separable melody |
| Hotel Overture | rbk1 | piano score: upper staff is block-chord clusters over a bass line, no separable single melody line (seen in zoomed crop of system 1 and overview of all systems) |
| Hullo Bolinas | rbk1 | piano grand-staff part: treble holds parallel two-note dyads with a second voice, bass staff holds bass notes plus chord clusters; no separable single melody line |
| Ictus | rbk1 | Zoomed at 220 dpi: Carla Bley piano piece on grand staff, no chord symbols, no time signature, chromatic runs with bass line; no melody plus changes |
| Ida Lupino | rbk1 | piano arrangement seen zoomed: separate top melody staff plus a grand-staff piano accompaniment, and no chord symbols anywhere on the page (harmony only as stacked piano voicings), so the chord changes cannot be read without inventing them |
| Indian Lady | rbk1 | about 30% unreadable in zoomed crops of both scans: section A vamp has only ties and rhythm slashes without noteheads (3 of 4 bars), section E and the last bar of D are two-voice dyads with an independent lower voice (no separable melody), the C-section grace-note clusters (4 bars) are smudged blobs and the E13 bar at the end of C is ambiguous |
| Inside In | rbk1 | three-staff piano score (two treble staves plus bass) in contrapuntal texture with dyads/chords in the top staff and no chord symbols; no separable melody line (seen in zoomed crops of both scans) |
| Intrepid Fox | rbk1 | form cannot be determined: the two book-1 scans disagree on the navigation (the cleaner scan puts FINE in the coda bar after the C7sus4 line and has 'D.S. al coda' with coda signs, the other scan puts FINE at the end of the Bb7sus4/Db7sus4 line and has 'D.S. al Fine'), with 21 bars of ensemble rests, slash bars, a 22-bar solo vamp, and syncopated tied clusters across barlines whose beat counts are ambiguous |
| June 15th 1967 | rbk1 | piano part: rhythmic block-chord voicings (2-4 note clusters on one staff, held chords, with a short single-note break line); no clearly separable melody line seen in zoomed crops |
| La Fiesta | rbk1 | flamenco-feel tune: nearly every bar carries ornamental 32nd/16th-note clusters and tied grace figures whose rhythm could not be fixed reliably in the zoomed crops, and section B is a piano grand-staff part with key change; a faithful melody could not be produced |
| Leroy The Magician | rbk1 | rock tune built from dense 32nd/16th-note chromatic runs, tuplets and drum-break bars with accidentals that are not resolvable in the scan; the solo section is slash chords only |
| Lie Awake | rbk1 | most of the 8-bar melody sits on cross-shaped noteheads over 1-3 ledger lines (b5/c6/d6) whose pitch cannot be pinned within one step in both scans, plus an unclear triplet/16th rhythm in bar 5 and an unwritten rest bar; more than a quarter of the melody unreadable |
| Litha | rbk1 | NOT FULLY READ, retry in its own chunk: 2 pages (rbk1:264-265, index 277-278), 3/4 section with accidental-dense bars then a 4/4 swing section with solo vamps and a time-signature change; no draft written |
| Liturgy | rbk1 | NOT FULLY READ, retry in its own chunk: 2 pages (index 281-282), three-staff piano score (melody is the separable top staff, key signature unclear, accidental-heavy with triplets); no draft written |
| Long As You Know You're Living Yours | rbk1 | NOT FULLY READ, retry in its own chunk: 1 dense page (index 284), about 36 bars of beamed eighth/sixteenth runs with ties, cue note and open solo vamp; only the first system was zoomed; no draft written |
| Looking Back | rbk1 | zoomed crops: pickup bar rhythm does not sum, meter and key area smudged, last system is in extreme ledger-line register with a two-voice cluster, dense 16th runs with merged accidentals; two-staff part |
| Majoong | rbk1 | zoomed crops: the Swing bridge bars 3-4 (Dbmaj7, Db-7 Gb7) are a descending run of seven or more beamed notes whose flats, heads and stems merge so the rhythm cannot be determined, and the F-7/Dbmaj7 phrase variants differ in single pitches (G vs F, dotted vs plain quarter) that cannot be settled; bar sums cannot be verified |
| Mallet Man | rbk1 | zoomed crops: about 40 percent of the bars (A bars 2, 4, 6 and both endings) are runs of eighth notes where overlapping flat/natural signs and note heads cannot be told apart, and the intro key/time signature is smudged; two-staff piano layout |
| Man In The Green Shirt | rbk1 | zoomed crops: most bars are rest or slash-only vamp bars, melody is a few fragments with a D.S., an open solo and an 8va two-voice system; no complete determinable melody and form |
| May Dance | rbk1 | two-staff counterpoint (Dave Holland): in the 4/4 bar the top staff is a whole-bar rest while the bottom staff carries the line; both staves hold independent melodic lines, no single separable melody; mixed 3/4, 4/4, 6/4 meters |
| Moon Germs | rbk1 | two-staff piano part in parallel block-chord voicings (grand staff, no chord symbols); no single melody line is separable |
| Moonchild | rbk1 | scan too smudged at zoom: key signature crowded with accidentals, many stray naturals/sharps and beams merge, bar rhythms do not add up; melody not reliably readable |
| Mother Of The Dead Man | rbk1 | two voices on one staff (tied whole-note line over a moving chromatic line, a bass-staff figure), heavy accidentals, key signature unreadable; melody not separable in zoomed crops of both scans |
| Mysterious Traveler | rbk1 | ensemble part: stacked 3-4 note chord voicings on the top staff over a bass-staff ostinato, no chord symbols, constantly changing meter (3/4, 4/4, 5/4); no separable melody line in the zoomed crops of both scans |
| Nimbus | rbk1 | both scans are cropped at the right edge: the last bar of systems 5-8 (bars 20, 24, 28, 32) is cut off and the tune's closing bars are missing; the fast runs and ledger-line clusters with stacked sharps/flats in bars 5, 11, 13, 20, 22, 24 cannot be read in the zoomed crops (about a third of the 33 bars) |
| Nonsequence | rbk1 | free-time chromatic runs: bars 7-8 are 32nd-note runs with unresolvable rhythm, bar 10 (open note heads with dot + triplet) cannot be made to fill a 4/4 bar, and bars 11-18 are dense chromatic eighths whose accidentals/heads merge into the staff lines in the zoomed crops; too uncertain to transcribe without guessing |
| One Finger Snap | rbk1 | intro (bars 1-4) and last bars of B are dense chromatic eighth/sixteenth runs whose noteheads and flat signs merge into blobs on the staff lines in the zoomed crops (about a third of the tune unreadable); key signature also unclear |
| Only You Know | rbk3 | two-page piece (A, break, B, funk) with chordal piano-style break passages on page 2; melody not cleanly separable |
| Orbits | rbk1 | 32 bars of dense chromatic eighth-note lines with a flat/sharp on most noteheads; in the zoomed systems the accidentals and heads merge with the staff lines and ledger lines (e.g. system 2, bars 5-8), so well over a quarter of the pitches cannot be read reliably |
| Palo-Alto | rbk2 | two-staff contrapuntal duet score (pp. 282-283) with no single separable melody line |
| Passion Dance | rbk1 | first 8 bars (F7sus4, with 1st/2nd ending) are readable, but the 'Bb pedal' section (about 16 bars) depends on flat/natural signs before almost every note (A-flat/G/B-flat/E-flat quarters, eighths and tied halves) that cannot be told apart in the zoomed crops (systems 4-6), so the pitches of roughly half the tune would be guesses |
| Peaches En Regalia | rbk1 | multi-staff big-band score (3 saxes in chord blocks, bass, drum fill, trills, guitar/flute ottava lines); in zoomed crops only 4 bars are a single melody line, rest is dense chordal 16th-note blocks, no separable melody |
| Pensativa | rbk1 | zoomed 4x: the ii-V run bars (p1 'F#-7 B7 E-7 A7' and following bar, p2 'Amaj7 G#-7 F#-7 B-7 E7b9' and the repeated head's same bars) are 16th-note runs with overlapping sharps/naturals/flats and heads fused together, pitches unresolvable; ~9 of ~50 bars plus key signature changes (6 flats to 5 sharps) and a 4-bar rhythm-slash intro; would require invented notes |
| Peri's Scope | rbk1 | Handwritten page of six 4-bar systems with triplet runs and ledger-line figures, several accidentals and chord symbols not legible, and the key signature (none vs two sharps) not settled in the zoomed crops of either scan; well over a quarter of the melody could not be fixed without guessing |
| Played Twice | rbk1 | zoomed crops (both scans) of rbk1:351: pickup bar and time signature merge into the clef blob, and in every system the noteheads, flats and ledger-line low notes (C/B/Db-flat) fuse with the staff lines so pitches cannot be read reliably |
| Portsmouth Figurations | rbk1 | zoomed crops of rbk1:352: continuous eighth-note lines, in most bars with heads on ledger lines above the staff where C6/B5/A5 cannot be told apart (hand-drawn heads sit 1-2 steps off the ledger bars), bars in system 4 (B-7, A-7) where heads, ties, rests and accidentals fuse, and an unexplained '2' mark and repeat/Fine form; well over a quarter of the melody would be guesswork |
| Reincarnation Of A Lovebird | rbk1 | dense handwritten 8th/16th-note runs with many flats/sharps on ledger lines across ~56 bars over two pages; in the zoomed crops (guide.py, 330-600 dpi) even the opening triplet (A5/Bb5/B5 on merged ledger lines and accidentals) and the rising runs of bars 3-4 could not be pinned down, and the same figures recur throughout, so far more than a quarter of the pitches would be guesses; key signature also smudged |
| Sea Journey | rbk1 | piano part: intro/vamp and part of the head are written as two-voice dyad voicings over a bass line (rows 1-3 and the end of page 370 and row 6 bars 2-4 at 250 dpi), with break/time sections and vamp repeat counts; melody not cleanly separable into a lead sheet |
| Semblence | rbk1 | free rubato Jarrett line: rest glyph in bars 1-2 and the mixed triplet/eighth/sixteenth values in bars 1-3, 7-9 do not add up to 4/4 under any reading; clefless systems 2-4; more than a quarter of bars rhythmically unresolvable |
| Senor Mouse | rbk1 | two-staff piano part (bass ostinato below, melody in parallel dyads/chord clusters above, ties between voicings, piano interlude pages) seen zoomed on 387-388; melody line not cleanly separable |
| Sing Me Softly Of The Blues | rbk1 | vibraphone-style part: intro, bars 6-9, 12-13 and the END are 3-4 note block-chord stacks with sixteenths and scribbled accidentals (seen zoomed); melody line not separable in more than a quarter of the bars |
| Some Nerve | rbk3 | scan cut off at left edge: clef, key signature and style marking lost; bass-clef part with stacked chord notes, key and melody not reliably determinable |
| Some Skunk Funk | rbk1 | Funk ensemble score (horns+bass unison): dense chromatic 16th-note runs and cluster chords, smudged; no chord symbols; more than a quarter of melody unreadable in zoomed crops |
| Son Of Mr. Green Genes | rbk1 | Zoomed at 260 dpi: time signature illegible, beamed 16th groups with stacked dyads/triads and garbled rests scribbled so heads and rhythms cannot be separated in most of the head's bars, and the B section is only slash notation; more than a quarter of the melody unreadable |
| Song | rbk1 | Zoomed at 400-600 dpi: the recurring beamed 16th groups (m1, m3 and the ends of most A bars) are blobs where head pitches, naturals/flats and the 16th/8th rhythm cannot be separated, tied long notes carry odd bowl-shaped ties, and the complex D.C. al coda form sits on a two-staff layout; about a quarter or more of the melody unreadable |
| Sorcerer | rbk1 | Zoomed at 260-400 dpi: chromatic 16th runs with stacked flats/naturals/sharps and tiny blotted heads (bars 1-3, 5-6, 9-10, 14-16 etc.) cannot be matched to pitches or rhythms, key signature unreadable; more than a quarter of the melody unreadable |
| Space Circus Part 1 | rbk1 | Zoomed at 260 dpi: two-staff piano/bass ostinato score with no chord symbols at all (harmony only in blotted cluster voicings); melody partly garbled grace/triplet clusters (system 2 bar 2, system 3 bar 1, system 4 bar 1, system 6 bar 2), and the head is marked melody tacet for most repeats; chords cannot be determined |
| Space Circus Part 2 | rbk1 | two-staff piano part with dense chord voicings and no chord symbols (only E-7 and fill instructions); melody line not separable (seen in zoomed crops) |
| Spiral Dance | rbk1 | two-staff piano page; in zoomed crops of both scans the treble-staff melody is smudged into the staff lines (accidentals, pitches and 16th/8th rhythms of bars 1-4 and 5-6 unreadable), key signature not legible, bass staff only slashes; well over a quarter of the melody unreadable |
| Star-Crossed Lovers | rbk1 | zoomed in both scans: about a quarter or more of the 32 bars unreadable with confidence (intro bar smeared; system 3 bar 1 triplet groups with unresolvable pitches/rhythm; system 4 bars 1, 3, 4 dense chromatic triplet/16th runs with mixed flat/natural accidentals blurred; low-resolution thick staff lines); chord names also partly ambiguous (A-7/G vs Ab7/G) |
| Steps | rbk1 | piano part on grand staff: in zoomed crops the treble melody is interleaved with 3-4 note block-chord stacks (bars 5-6, 10-11 and the repeated chorus) whose melody note is not separable, the E7 bar is a chromatic 8-note run with blurred sharps, staves skewed; about a quarter or more of the 12+12 bars not reliably readable |
| Stuff | rbk1 | zoomed crops (both scans): about 10 of ~46 bars hold fused 16th-note figures (e.g. last bar of system 2) whose noteheads and flat/natural/sharp accidentals are a solid black blob at 5x zoom, plus several more bars with tiny smeared accidentals; roughly a quarter or more of the melody not reliably readable, key-less chromatic line so accidentals cannot be inferred |
| Summer Samba | rbk1 | duplicate of so_nice.ly.tera (So Nice (Summer Samba), same Marcos and Paulo Sergio Valle tune) |
| Swedish Pastry | rbk1 | pitches of about a quarter of the melody (the many ledger-line notes A5-F6 in m5,m6,m8,m9 and last system, drawn as blobs with 1-3 ledger bars plus accidentals) cannot be fixed to within a step in the zoomed crops of either scan |
| Sweeping Up | rbk1 | solo changes vamp: top staff is empty with only chord symbols (D7 Gmaj7 F#m7 Bm Em7 Bm Am7); the written notes are piano chords and bass accompaniment, no melody |
| Sweet Henry | rbk1 | systems 3-8 (about 40 of 60 bars) are written in stacked block chords; in the zoomed crops the top voice cannot be separated from the dense blobs |
| Sweet Rain | rbk1 | ballad of dense beamed 16th/32nd runs and triplets with accidentals inside the beams, blurred in the crops; well over a quarter of the 14 bars unreadable, and key signature is unclear |
| Swing Shift | rbk3 | written for piano on two staves with block chords in both hands; melody line not separable |
| Tame Thy Pen | rbk1 | A bars 6-7 and B bars 7-9 are stacked block-chord stabs in dense blobs; top voice unreadable in about a quarter of the 16 bars |
| Tell Me A Bedtime Story | rbk1 | held back: B bars 25-26 were filled with placeholder notes where the chord stabs are unreadable; needs a retry |
| The Long View | rbk3 | two-page tune (rbk3:176-177) with a second voice: held C over a rest plus quarter-note triplet in bar 4 cannot be written as one melody line without inventing rhythm; ornamented beamed passage with smudges on p.177; dense slash chords |
| The Raven | rbk1 | zoomed crops of rbk1:357: key signature sharps collide with the time signature and clef so key and meter cannot be counted; nearly every bar carries chromatic sharps/naturals fused with heads on ledger lines, chord symbols are ambiguous (C7 Db7 D7, A/C#, G/B) and several bars mix slash notation with melody, so well over a quarter of the melody would be guesswork |
| Think On Me | rbk1 | two-staff piano part (key signature and clef change between systems, final coda systems with segno/coda signs); top-staff rhythms with double dots, pickups tied across barlines and accidentals could not be resolved reliably, form undeterminable |
| Three And One | rbk3 | two-voice parallel-sixth dyads in bars 8-11 (shared stems and rests) and in the coda; melody voice not separable; coda sign/slash-bar form unclear |
| Three Base Hit | rbk2 | incomplete/overfull bars (3.5-beat bars 1 & 5, 5-beat bar 4), unpitched slash/diamond cues in endings, and 6-bar FILL slashes |
| Toad's Place | rbk2 | two-staff piano/bass vamp with rhythmic slashes and unclear high ledger-line rhythms |
| Tough Talk | rbk1 | horn-section riff: bars 3,4,7,8 (a third of the 12 bars) are stacked dyads/clusters with overlapping smudged heads, no separable melody line; key signature smudged and 16th-note figures with cross-note heads; seen at 250dpi in all four systems of both scans |
| Unquity Road | rbk1 | grand-staff guitar+bass page: melody doubled in two octaves with heads above the staff fused with sharp signs (sys 1 bars 1-3 unresolvable between G#/A#/B), stacked clusters in sys 1 bar 4, sys 2 bar 1 and ending 1 bar 3, meter changes 3/4-4/4; key signature not determinable; well over a quarter of the A section unreadable (checked at 200+ dpi in all six systems) |
| Vashkar | rbk1 | zoomed crops of all three systems (both scans): melody is a modal, chromatic line with nearly every note carrying a smudged accidental fused to heads (sys 1 bars 1-3, sys 2 bars 1-3 sharps/naturals/flats blurred together, pitches between G#/A/A#/B unresolvable), grace/16th clusters blotted, no key signature; far more than a quarter of bars cannot be read reliably |
| Walter L. | rbk1 | chromatic 16th/triplet runs with stacked ledger lines (bars 4,5,7,8,9) and ambiguous rhythm/accidentals illegible in zoomed crops of both scans; well over a quarter unreadable |
| Waltz | rbk1 | notes in 12 of 28 bars (section B, system 3) float 3-6 steps above a steeply sloped staff with no ledger lines, so pitches cannot be read by counting; sharps/heads in bars 3-4 of system 4 ambiguous |
| What Was | rbk1 | two-page chart mixing piano parts: two-staff intro/ending, melody bars written as stacked two- and three-note voicings (A bar 4, B bars 10-16 and the whole last system of page 2 are block chords), 4-sharp signature with notes floating above the staff; melody line not cleanly separable |
| Wings Of Karma | rbk1 | 3-staff ensemble score with no separable melody line and no chord symbols |
