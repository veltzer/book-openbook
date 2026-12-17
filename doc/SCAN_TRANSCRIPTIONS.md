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

After the pilot, every remaining Real Book 1-3 title missing from the book was attempted; so far 176 kept and 114 skipped.

| Tune | Location | Uncertain readings |
| --- | --- | --- |
| [728](../src/openbook/728.ly.tera) | rbk2:312 | none |
| [A Day In Vienna](../src/openbook/a_day_in_vienna.ly.tera) | rbk2:71 | A bars 3/11 beat 3 dotted quarter inferred to complete 4/4; A bar 12 beat 2-3 cramped; B bar 2 beat 4 A3 vs C4 |
| [A Japanese Waltz](../src/openbook/japanese_waltz.ly.tera) | rbk3:155 | extra vertical lines in bars 3 and 24 read as one bar; bar 24 first note E natural (no accidental, no tie seen) |
| [A Lotus on Irish Streams](../src/openbook/lotus_on_irish_streams.ly.tera) | rbk3:179 | m7-8 tied Bb read; m12 second note Bb; m22-24 high ledger notes |
| [Ablution](../src/openbook/ablution.ly.tera) | rbk2:1 | bars 4, 10, 28 missing dots added for 4/4; bar 15 b'4 confirmed via Bb scan; bar 23 ais'4 |
| [Affirmation](../src/openbook/affirmation.ly.tera) | rbk2:2 | bars 3 and 7 beat 3-4 rest/pickup; bars 8-9 around coda; bar 17 Gmi7 beat; coda vamp |
| [Alanjuneally](../src/openbook/alanjuneally.ly.tera) | rbk3:6 | carried accidentals read as sharps in bars 28/29 and intro bar 8; chord placement mm20-21 by position |
| [All God's Chillun Got Rhythm](../src/openbook/all_gods_chillun_got_rhythm.ly.tera) | rbk2:6 | bar 16/18 extraneous sharp+notehead artifact |
| [Altoitis](../src/openbook/altoitis.ly.tera) | rbk2:7 | A/A' bar 3 G7 natural sign, B bar 4 triplet B3 |
| [Another Star](../src/openbook/another_star.ly.tera) | rbk2:8 | bass intro rhythm, A bars 2/6 16th syncopations, D bar 12 tie/bar 14 rhythm |
| [April Skies](../src/openbook/april_skies.ly.tera) | rbk2:9 | A bars 2/9 beat count, A bar 12 right-margin eighths, B bar 16 D.C. eighths |
| [Autumn in 3](../src/openbook/autumn_in_3.ly.tera) | rbk3:12 | m4 B7sus4->B change on beat 3 vs 2; carried sharps m17 (gis) and m21 (cis); to-Coda sign position; F△7 under E triad/F△7 simplified |
| [Backstage Sally](../src/openbook/backstage_sally.ly.tera) | rbk2:14 | bar 6 chromatic alterations, bars 9-10 dotted rhythms, bar 15 triplet |
| [Bags And Trane](../src/openbook/bags_and_trane.ly.tera) | rbk2:15 | upper melody staff only; bars 2/4/8 triplet pickups as r4+eighth |
| [Ballad for Anita](../src/openbook/ballad_for_anita.ly.tera) | rbk3:15 | m5 last note read fis by carry; m18 triplet es-d-es; no D.C. printed though coda sign present; chords on beats 1/3 by position |
| [Barbara](../src/openbook/barbara.ly.tera) | rbk2:18 | bar 2 padded with r2. for missing beats; bar 10 beats 1-3 |
| [Better Git It In Your Soul](../src/openbook/better_git_it_in_your_soul.ly.tera) | rbk3:26 | intro repeat sign and To Coda placement; slash bars written as rests; second voice in last bars of held f omitted |
| [Beyond All Limits](../src/openbook/beyond_all_limits.ly.tera) | rbk2:23 | bar 2 sharps from A'; bar 6/30 A#4 vs Bb book B4; bar 7/31 G5 vs D5 |
| [Beyond The Bluebird](../src/openbook/beyond_the_bluebird.ly.tera) | rbk3:27 | chord symbols inside triplets (bars 3,15,16) placed by symbol position; original has chords of 2/3 beat; final section repeats first 11 bars then new ending |
| [Blue Daniel](../src/openbook/blue_daniel.ly.tera) | rbk3:28 | 3/4 meter deduced from triplet bars; coda signs and playing order as printed, no D.C. printed; sixteenth rests in bars 3,5,6,13,14 read at 400 dpi |
| [Blues Backstage](../src/openbook/blues_backstage.ly.tera) | rbk3:30 | none uncertain; wavy line from long B flat down to E natural written as glissando; chords in bars 2,4 read as held |
| [Bolivia](../src/openbook/bolivia.ly.tera) | rbk3:31 | 4-bar bass intro vamp omitted, only its last pickup note kept; all bars read at 450 dpi with pitch guides |
| [Boogie Stop Shuffle](../src/openbook/boogie_stop_shuffle.ly.tera) | rbk2:38 | doChords=false; top voice on chord hits/dim harmony; bars 42 & 46 |
| [Booker's Waltz](../src/openbook/bookers_waltz.ly.tera) | rbk2:39 | bars 4 & 20 beat 1 F4 nat vs Bb book F#4 |
| [Bop Boy](../src/openbook/bop_boy.ly.tera) | rbk3:34 | measures 23-24 notes uncertain; faint end repeat sign after bar 24 written as repeat of both choruses; some accidentals read by carry rule |
| [Bop Shop](../src/openbook/bop_shop.ly.tera) | rbk3:32 | m2 Cb vs m26 B natural (same sound); m5/m13 6th note E read as Eb by accidental carry; m9 first note A flat; dense chromatic bebop line, accidentals read by eye |
| [Bossa Rokka](../src/openbook/bossa_rokka.ly.tera) | rbk3:36 | last note of first ending could be A sharp; add9 chord rendering; slash bars written as rests; final F sharp shown in parentheses in book |
| [Brian's Song](../src/openbook/brians_song.ly.tera) | rbk2:42 | B m.5 B#4; C m.5 and End m.4 unprinted naturals on C5/G4 |
| [Bright Boy](../src/openbook/bright_boy.ly.tera) | rbk2:43 | A m.5/m.6, A' m.4, Coda m.2/m.3 cramped triplets and syncopated Bb4 rhythm |
| [Bright Moments](../src/openbook/bright_moments.ly.tera) | rbk2:44 | m.5 rhythm of Bb4-C5 before tied A4; 2nd ending m.4 beat slash + A4 |
| [Brown Skin Girl](../src/openbook/brown_skin_girl.ly.tera) | rbk2:46 | A/B odd bars final note un-dotted on scan; B m.8 parenthesized rests and 2/4 D.C. bar |
| [Bud Powell](../src/openbook/bad_powell.ly.tera) | rbk3:38 | last bar of the head page (bar 20) damaged on the scan, last beat guessed; chords of bars 16 and 18 inferred from label positions; Latin section slash bars written as rests; Swing chorus read from page 2 |
| [Bud's Bubble](../src/openbook/buds_bubble.ly.tera) | rbk2:48 | first A m.5-8 chords supplied from final A and Bb scan; B slash-notation bridge as rests |
| [Bunko](../src/openbook/bunko.ly.tera) | rbk2:49 | A/C bars 1-3,7 and B bars 3,7-8 rhythms adjusted from 6-7 eighths to 4/4 |
| [Busch-Wacked](../src/openbook/busch_wacked.ly.tera) | rbk3:41 | E in measures 3-4 read as E flat (no sign, key signature); D in measure 22 read as natural; three A sections compared by eye with the first, not re-read note by note |
| [Byrdlike](../src/openbook/byrdlike.ly.tera) | rbk2:407 | bars 6 and 8 upper-line pitches (Eb5/Db5) and opening repeat with no closing repeat |
| [C'est What](../src/openbook/cest_what.ly.tera) | rbk2:57 | Intro bar 4 cue in parens; A bars 2,4,6, B bar 5, C bars 5-6 rhythms adjusted to 4/4 |
| [Careful](../src/openbook/careful.ly.tera) | rbk3:45 | dense chromatic accidentals read note by note, each worth checking; second sixteenth of measure 13 read as F sharp; accents not transcribed; double bar after pickup omitted |
| [Catch Me](../src/openbook/catch_me.ly.tera) | rbk2:56 | C bar 8 A7(#9) // ^ Dmi hit |
| [Chariots](../src/openbook/chariots.ly.tera) | rbk3:49 | scan has closing repeat after section C with unclear start, coda sign before last bar; jump order uncertain; intro/solo slashes written as rests |
| [Cheese Cake](../src/openbook/cheese_cake.ly.tera) | rbk2:60 | A/C bars 3-6,12,14 rhythms adjusted to 4/4; B bar 7 A#3 sharp |
| [Circle](../src/openbook/circle.ly.tera) | rbk2:61 | A bars 2, 4, 12 and 3rd ending bar 11 have minor rhythmic/accidental ambiguities in the handwriting |
| [Compensation](../src/openbook/compensation.ly.tera) | rbk3:55 | bar 16 second (low) voice omitted; slash bars written as rests; chord E maj7#11 prints as lyd; tied whole notes into slash bars written plain |
| [Cookin'](../src/openbook/cookin.ly.tera) | rbk2:66 | bar 10 sharp on 3rd eighth (written E4 natural); 1st ending cautionary accidentals |
| [Cork 'N' Bib](../src/openbook/cork_n_bib.ly.tera) | rbk2:70 | bars 1 and 5 beat-4 pickup slurred into next bar |
| [Crazeology](../src/openbook/crazeology.ly.tera) | rbk2:67 | A bar 1 beaming/rhythm and A bar 3 missing dot completed for 4/4 |
| [Criss Cross](../src/openbook/criss_cross.ly.tera) | rbk2:68 | A bars 1-3 triplets written as 16th-note triplets; B bars 1 and 4 dot omitted on C5 half note |
| [Dacapolypso](../src/openbook/dacapolypso.ly.tera) | rbk3:60 | measure 19 barline split (3+1 beats) merged, first two notes may be 16th+dotted 8th; several chord positions off-beat guesses; possible D.C. unmarked; accents/dynamics omitted |
| [Decision](../src/openbook/decision.ly.tera) | rbk2:408 | 16th-note pickups (C4/Db4 vs F4/G4); bars 4/13 Db4 vs C4; grace notes in bars 3/13 |
| [Domingo](../src/openbook/domingo.ly.tera) | rbk2:76 | A bar 3 dotted quarter inferred; A bar 10 cramped; A 2nd ending bar 4; B bar 4 triplet |
| [Don't Ask Why](../src/openbook/dont_ask_why.ly.tera) | rbk3:66 | measure 10 second 16th read as Ab (no natural sign); measure 23 8th and half may be tied; several off-beat chord positions guessed; two coda signs only marked; accents omitted |
| [Don't Ever Go Away](../src/openbook/dont_ever_go_away.ly.tera) | rbk3:67 | measure 2 third note of the beamed run (D vs Eb) read from a small scan; measures 14,18,22 beamed runs read stepwise |
| [Don't Look Back](../src/openbook/dont_look_back.ly.tera) | rbk3:68 | measure 28 middle note F vs G; measures 21-25 dotted-quarter pitches read from crop; road map (coda sign before 1st ending, coda after 2nd ending) kept in written order |
| [Down For Double](../src/openbook/down_for_double.ly.tera) | rbk2:78 | A/A' bar 3 Bb4 staccato restored from Bb edition; A bar 5 rhythm adjusted to match A' bar 5; 8-bar B in slash notation |
| [Elizete](../src/openbook/elizete.ly.tera) | rbk1:136 | bars 1-2 quarter before pickup b' vs c''; maj7 chords 7 vs 9; C#4 in first ending bar 14 |
| [Equipoise](../src/openbook/equipoise.ly.tera) | rbk1:140 | bar 4 smudged D5 and bar 16 opening rhythm cross-checked against Bb scan |
| [Eternal Triangle](../src/openbook/eternal_triangle.ly.tera) | rbk3:79 | harmonized passages (bars 7-10, 25-26) top voice only; bars 3-4 of second half and bar 14-17 rhythms; chord positions in endings |
| [Father](../src/openbook/father.ly.tera) | rbk3:84 | last-bar rhythm, F-sharp in bar 4, chord positions within bars, ties across systems |
| [Favela](../src/openbook/favela.ly.tera) | rbk3:85 | Bm7/Bb7/Ebmaj7 chord positions, coda slash rhythm, final bar of line 3 |
| [Freight Trane](../src/openbook/freight_trane.ly.tera) | rbk3:88 | bar 12/coda: coda sign wording not printed; m5 tie f' into triplet and fes' in m6 read as printed; articulation dashes/dots omitted |
| [French Waltz](../src/openbook/french_waltz.ly.tera) | rbk3:89 | grace-note pitches in bars 4,12,29,39,41,43 from tiny noteheads; bar 17 (2nd ending) tie from bar 15 not engraved; Em(maj7) in bar 2 |
| [Friday the 13th](../src/openbook/friday_the_13th.ly.tera) | rbk3:90 | style marking printed 'Ned Bright' read as Med. Bright; 1st X parenthesised pickup notes kept as plain notes with text |
| [From Now On](../src/openbook/from_now_on.ly.tera) | rbk3:91 | Latin interlude placement unclear (written after tune); all pitches read with pitch grid, no uncertain bars |
| [From the Heart](../src/openbook/from_the_heart.ly.tera) | rbk3:92 | bars 37-42 melody staff absent (bass section), written as rests; bar 6 last note C vs E in bar 2; chord anticipations written one per bar; coda signs unexplained |
| [Funkallero](../src/openbook/funkallero.ly.tera) | rbk3:96 | bar 9 two-note chords and bar 15 four-note cluster: only top note kept; solo-only parenthesised chords omitted; chord beats in bars 10-12 best reading; coda signs unexplained |
| [Gaviota](../src/openbook/gaviota.ly.tera) | rbk3:98 | intro and C vamp (piano block chords) omitted; A m13/14 bar line moved half beat; Eb/E natural literal at A m6, B m13-14; B m8 c''' |
| [Got a Match?](../src/openbook/got_a_match.ly.tera) | rbk3:103 | bar 12 last two notes (a' g') unclear; bars 14-16 two-note chords: top note only; staccato/accents omitted |
| [Hassan's Dream](../src/openbook/hassans_dream.ly.tera) | rbk1:185 | key sig smudged (inferred 5 flats); m8 last two eighths (flat-signed note, possible tie into m9); chord readings m5,m6,m8,m10,ending1; lower second voice in m7-8 omitted |
| [Heaven](../src/openbook/heaven.ly.tera) | rbk1:187 | key sig smudged (inferred Bb major, no time sig, 4/4 assumed); m13 last note Bb vs C; m15 last chord B7 vs Bb7; m16 final note C4 on ledger |
| [Henniger Flats](../src/openbook/henninger_flats.ly.tera) | rbk1:190 | m1 grace-like 16th A before B whole; m7 wavy line not written; m9 first triplet note Bb5 high above staff; m2 flat carry-through on B; bass staff with chords only, melody only written |
| [Herzog](../src/openbook/herzog.ly.tera) | rbk1:192 | key sig read as 2 flats; m2 notes 3-4 of 2nd group above staff (C/B flat vs B/A); m3 trailing lines not written; m10 accidentals; m21 last note Bb5 |
| [Highwire The Aerialist](../src/openbook/high_wire_the_aerialist.ly.tera) | rbk3:110 | m26 has no note head (only tie arcs), read as tied whole F; m12 stray dot ignored; second voice in m32-33 and m36-37 omitted; Chick's Coda (slashes only) and coda sign omitted |
| [Hold Out Your Hand](../src/openbook/hold_out_your_hand.ly.tera) | rbk1:195 | key sig smudged (inferred G major from chords/accidentals); bars 15-18 Bb3 vs B3; bar 24 2nd note C vs B; ending vamp bars low on staff, less certain, final tie not written |
| [Hot House](../src/openbook/hot_house.ly.tera) | rbk3:113 | A-naturals after A-flat read as A-flat (m5,11,23,29); m18 and m21 final G read as G-flat; m24 first note read as quarter; m20 first note E-flat |
| [Hotel Vamp](../src/openbook/hotel_vamp.ly.tera) | rbk1:197 | pedal-note vamp, 96 bars; sec3 bar3 head D vs C; repeat placement inferred; ties between different pitches omitted |
| [I Need You Here](../src/openbook/i_need_you_here.ly.tera) | rbk3:122 | m13 stray dot after first quarter ignored; m14 last eighth read as F sharp by carry; chord change positions within bars estimated |
| [I'm Your Pal](../src/openbook/im_your_pal.ly.tera) | rbk1:221 | m6/m10 F natural over D7 (sharp maybe omitted); m5 last Bb by carry; m11 D vs E sixteenth; m13 sixteenths D E; piano part, melody only |
| [Icarus](../src/openbook/icarus.ly.tera) | rbk1:206 | long 2-page tune (rbk1:206-207); a few pitches +-1 step (sec A D5 vs E5, high ledger notes in sec B, final G4 whole notes); ties/pickup rests inferred; add9 chords |
| [In A Capricornian Way](../src/openbook/in_a_capricornian_way.ly.tera) | rbk3:143 | hollow half-note pitches m18 (C) and m20 (G) read against staff; m15 third triplet note read as A-flat by carry; shakes/accents omitted |
| [In Her Family](../src/openbook/in_her_family.ly.tera) | rbk3:144 | m11 second voice (whole note F) omitted; chord G no 3rd written G5; hollow note pitches read against deskewed staff; grace note in ending |
| [In The Days Of Our Love](../src/openbook/in_the_days_of_our_love.ly.tera) | rbk3:146 | no closing repeat sign found for the opening repeat start, repeat omitted; m5 third note read as quarter; m22 quarter-note triplet with split last unit |
| [In Your Quiet Place](../src/openbook/in_your_quiet_place.ly.tera) | rbk1:233 | m13-14 two-note chords: top voice only, top note G vs A; m14 upper-voice rhythm; m7 last note G vs A; m8 held note G vs A; no key signature read |
| [Irv's At Midnight](../src/openbook/irvs_at_midnight.ly.tera) | rbk3:149 | final head written out linearly (no closing repeat or coda jump on scan); m2 A read as A-flat; F after F-sharp read as F-sharp by carry-over; E-flat after G7 in bridge; chord positions in bar estimated |
| [Isotope](../src/openbook/isotope.ly.tera) | rbk1:239 | low C eighths with ledger line could be B; m12 last note C and natural G over Gb7; m2 chord read as Eb triad |
| [It's A Raggy Waltz](../src/openbook/its_a_raggy_waltz.ly.tera) | rbk1:242 | none |
| [Jinrikisha](../src/openbook/jinrikisha.ly.tera) | rbk1:244 | bar 3 duration padded to 4/4, bar 4 last two 16ths, bar 21 B4/C5, bar 23 rhythm |
| [Journey To Recife](../src/openbook/journey_to_recife.ly.tera) | rbk1:246 | bar 10 beats 3-4 rhythm inferred from white notehead |
| [Julian](../src/openbook/julian.ly.tera) | rbk3:162 | chord split positions inside bars (esp. bar 4 Fm7 3 beats + Bb7); final turnaround bar flats/A-flat read as printed; gis' repeated by accidental carry in A-maj7 bar |
| [Ladies in Mercedes](../src/openbook/ladies_in_mercedes.ly.tera) | rbk3:164 | form (32-bar repeat then coda vamp) taken from signs; tempo marking only 'Salsa' |
| [Leap of Faith](../src/openbook/leap_of_faith.ly.tera) | rbk3:168 | endings (bars 9-12 and Last) are block chords: only top notes written, clusters and stacked sharps uncertain; chord split positions in bar 12; Fb in bar 1; accents omitted |
| [Little Face](../src/openbook/little_face.ly.tera) | rbk3:172 | two-page tune (pp.172-173); bar 32 tie/barlines, bar 51 note values, chord split in bars 16/48; repeat+coda structure inferred from signs |
| [Little Waltz](../src/openbook/little_waltz.ly.tera) | rbk1:270 | 2nd ending bar 1 dotted quarter E natural vs F; B-section bar 1 opening D has no accidental on scan (written D natural); last B bar chord plain G |
| [Look To The Sky](../src/openbook/look_to_the_sky.ly.tera) | rbk1:274 | low ledger-line notes read as Bb3 (could be C4); Coda bar 6 top quarter read Bb5; Gb dim chord; F#4 tied in Bb7alt; B-section lines 1-3 read as repeats of A; coda/repeat signs read as D.C. al Coda |
| [Loud-Zee](../src/openbook/loud_zee.ly.tera) | rbk3:180 | m25-28 tied whole notes C4 vs B3 (ledger) |
| [Lovers Rain Dance](../src/openbook/lovers_rain_dance.ly.tera) | rbk3:181 | E-flat vs E under key sig (m2,6,12,25,39); m28-30 ledger C4; cue pickup omitted; sharps in B section |
| [Lucky Southern](../src/openbook/lucky_southern.ly.tera) | rbk1:276 | high F#-7 notes B vs A; A-7 bar last quarter C vs B; D vs E before ties in section D; chords D/F# and Fdim7 placed on downbeat; intro bar 3 chord Dmaj6 |
| [Mandala](../src/openbook/mandala.ly.tera) | rbk3:188 | m6 second note Cb (ces''); m4 A# vs A; mid-measure barlines merged; chord positions inside bars estimated; accents/tenutos omitted |
| [Matrix](../src/openbook/matrix.ly.tera) | rbk3:190 | m4 last eighth is a dyad (only upper Ab written); m5 low notes B and Ab by ledger position; coda first bar split by barline written as one measure |
| [Mayreh](../src/openbook/mayreh.ly.tera) | rbk3:191 | m11 triplet third note des vs d; coda navigation text absent |
| [Memphis Underground](../src/openbook/memphis_underground.ly.tera) | rbk1:305 | bar 4 first note E vs G; bar 5 first note A vs B; x-heads in last bar written as C; bass-staff riff omitted |
| [Mevlevia](../src/openbook/mevlevia.ly.tera) | rbk1:290 | chord A7 vs A9/Amaj7 (small raised 7); F#7b9 raised figure; last bar small flagged 8th + ink smudge omitted, final chord Eb/B; D-A slur omitted; bar 25 third 16th D or E; plain C/F after C#/F# written sharp by carry rule |
| [Mi Boj a Samba](../src/openbook/mi_boj_a_samba.ly.tera) | rbk3:194 | low notes (b3/a3) have no clear ledger lines; last row ending unmarked |
| [Milano](../src/openbook/milano.ly.tera) | rbk1:294 | dotted/double-dotted half head between G and A read as G (bars 1,6); 2nd-ending last eighth Bb by carry; A-7 vs A7 as written; F-section 3rd-bar 8th group pitches by zoom |
| [Molten Glass](../src/openbook/molten_glass.ly.tera) | rbk1:298 | bar 8 low notes G#3 B3 (ledger lines unclear) and A-flat dotted quarter (two accidentals); bar 12 low notes read C#4 C4 C#4; bar 14 first chord E vs B maj7; G vs G# maj7 bar 12 beat 3; bar 4 accidental reasoning; bar 15/16 G4 vs F4 heads |
| [Montage](../src/openbook/montage.ly.tera) | rbk1:300 | bars 10/14/coda 2: blotted run with cautionary accidentals; bar 16 naturals before D and G and flat before Bb smudged; ornamental curl in bar 6 omitted; key changes written in voice (2 sharps then 5 flats) |
| [Muezzin'](../src/openbook/muezzin.ly.tera) | rbk3:205 | last chorus D7 bar: last two eighths aes/aes (maybe a natural); tie over first-ending repeat omitted; solo repeat sign and coda route not encoded |
| [My Little Boat](../src/openbook/my_little_boat.ly.tera) | rbk1:309 | composer name damaged (read Roberto Menescal); bar 4 chords both Gb7; ledger-line eighths in bars 3/7/11; small accidentals in bars 2/6/10 |
| [Neal's Blues](../src/openbook/neals_blues.ly.tera) | rbk3:209 | bars 11-12 chord stabs: only top notes guessed; bar 4 lower voice omitted |
| [Night Dreamer](../src/openbook/night_dreamer.ly.tera) | rbk1:321 | dotted quarters read as Bb by accidental carry (bars 3,7,15); bar 7/15 small accidentals; bar 10 dot not counted; bar 12 final 16ths D-C; vamp rhythm/bass not transcribed |
| [Now He Beats The Drum-Now He Stops](../src/openbook/now_he_beats_the_drum_now_he_stops.ly.tera) | rbk3:215 | m13 chord split; m17 8vb dyad; m18 G+7 start |
| [Number 6](../src/openbook/number_6.ly.tera) | rbk3:217 | stray barlines ignored; m4 last notes by accidental carry; m23 is a 3.5-beat bar (7/8); m20 ais |
| [Olhos De Gato](../src/openbook/olhos_de_gato.ly.tera) | rbk1:328 | m13 accidental read as Eb and chord as Amaj7(#11); m7/9/11 first note Gb; last-bar/END structure as printed |
| [On The Sly](../src/openbook/on_the_sly.ly.tera) | rbk3:220 | no end repeat sign printed; m5 last note B vs A; falls omitted |
| [Open Your Eyes, You Can Fly](../src/openbook/open_your_eyes_you_can_fly.ly.tera) | rbk1:332 | key signature read as none; B bar 14 eighth B natural vs flat; chord positions in A bars 13-14; Fine not marked |
| [Ow!](../src/openbook/ow.ly.tera) | rbk3:230 | last D of bars 1/3/5 read as D flat by accidental carry (no sign printed); m7 second D flat |
| [Panhandle Hook](../src/openbook/panhandle_hook.ly.tera) | rbk3:232 | opening bass-clef vamp (line 1) omitted; head only; no end repeat sign printed |
| [Passport](../src/openbook/passport.ly.tera) | rbk3:234 | 2nd ending bar 2 chord assumed Bb maj7; some low-register pitches (G3/F#3/G#3) read by ledger counting |
| [Patz Blues](../src/openbook/patz_blues.ly.tera) | rbk3:235 | C-flat (B natural) after 8th rest in section B bars 3-4 read as printed; bass staff omitted (piano part) |
| [Pearlie's Swine](../src/openbook/pearlies_swine.ly.tera) | rbk1:341 | m17 first two notes (B dotted-8th + F#/G 16th) hand-drawn ambiguity; ledger-line runs in m5/m23 (B A B C#); last bar cut at page edge (C# q, q rest, half rest); accents not transcribed |
| [Pee Wee](../src/openbook/pee_wee.ly.tera) | rbk1:342 | followed Real Book Vol 1 scan chords (Eb7, Dbmaj7(#11), Ebm9(b5)); other scan differs in m2,3,5,6,7,19; m8 first quadruplet note Ab3 uncertain |
| [Peggy's Blue Skylight](../src/openbook/peggys_blue_skylight.ly.tera) | rbk1:343 | dyads (thirds) m2-4,6-8 hand-drawn; triplet pitches m10/m26 +-1 step; m21/22 flat before 2nd note read literally as Cb; m23 sharp note and triplet uncertain; last note dot; glissando/staccato not transcribed |
| [Pfrancing (No Blues)](../src/openbook/pfrancing_no_blues.ly.tera) | rbk1:348 | beat-4 high figure (bars 1,3,5,6,9) read as B5/Bb5 level, octave/last note could be off a step; bar 11 final dyad Ab4+D5 (D could be E), bar 11 beat 2 sixteenths Eb F F C |
| [Picadilly Lilly](../src/openbook/picadilly_lilly.ly.tera) | rbk3:239 | none major; form written as one section A (no rehearsal letters) |
| [Pithycanthropus Erectus](../src/openbook/pithycanthropus_erectus.ly.tera) | rbk1:350 | transcribed in full (record corrected from skipped); smudged time signature read as 4/4, key four flats; bar 6 chord D-7 or Db-7 and the held note in B uncertain |
| [Point Of Return](../src/openbook/point_of_return.ly.tera) | rbk3:241 | bar 3 of 7th system short in scan (B half tied to dotted quarter), written as held B; C-flat in 4th system; repeat has no start sign |
| [Prince of Darkness](../src/openbook/prince_of_darkness.ly.tera) | rbk1:354 | bars 3/7 rhythm dotted-quarter+eighth+half on C inferred from blurred eighth head; bar 4 third note B natural vs A; no key signature read (smudged); tie at repeat not written; chords bars 11-12 Bbmaj7 #5 #11 / #11 |
| [Prism](../src/openbook/prism.ly.tera) | rbk3:244 | last system bars regrouped into 4/4 (scan prints short bars); end repeat + coda signs written as volta; chord F#m7 / F maj7 split in bar 25 approximate |
| [Rahsaan's Run](../src/openbook/rahsaans_run.ly.tera) | rbk3:246 | drum-solo chord stab not transcribed (rests); volta/coda structure as printed; D4 vs E4 in 2nd ending bar 2 pair |
| [Re-Re](../src/openbook/re_re.ly.tera) | rbk3:247 | m29 F+7 placed on beat 3 (scan between 2 and 3); m24 slanted line written as glissando |
| [Re: Person I Knew](../src/openbook/re_person_i_knew.ly.tera) | rbk3:248 | m7 printed barline after dotted half merged into one measure; coda sign has no To Coda text; chords C+9 written as C9#5 |
| [Relaxin' At Camarillo](../src/openbook/relaxin_at_camarillo.ly.tera) | rbk3:249 | m4 mid-bar barline merged; m4 first note D vs E; m4/m6 unmarked B/E read as flat by accidental carry |
| [Resolution](../src/openbook/resolution.ly.tera) | rbk1:363 | last high fermata note read as C6 by analogy; intro written as rests; tempo marking Rock hard to read |
| [Rosewood](../src/openbook/rosewood.ly.tera) | rbk3:250 | last system (B pedal piano voicings) not transcribed; chord positions inside bars approximate; split barlines in m19/m23 merged |
| [Saga Of Harrison Crabfeathers](../src/openbook/saga_of_harrison_crabpeathers.ly.tera) | rbk1:365 | m36 last half Bb4 vs C5; m54 quarter rest added; m49/51 first note G vs A; Eb/F flats |
| [Sambacide](../src/openbook/sambacide.ly.tera) | rbk3:258 | mid-measure barlines in m5 and m12 merged; chord positions in m16 and m25 approximate; repeated D sharp read by accidental rule; tempo/time 2/2 cut time |
| [Same Shame](../src/openbook/same_shame.ly.tera) | rbk1:366 | A/A' bar 6 triplet middle note Db; endings triplet notes; naturals in B bars 1 and 4; Fine without D.C |
| [Santurce](../src/openbook/santurce.ly.tera) | rbk3:256 | m4-6 chord positions approximate; carried accidentals (B natural, E flat) applied by rule; m31 G+7 on beat 3 |
| [Seabrook Revisited](../src/openbook/seabrook_revisited.ly.tera) | rbk3:259 | B part m1 first note Eb vs Db; accidentals of 6/8-feel half notes; cautionary sharp readings |
| [Seems To Me](../src/openbook/seems_to_me.ly.tera) | rbk3:262 | none |
| [Serpent's Tooth](../src/openbook/serpents_tooth.ly.tera) | rbk3:263 | slash solo chorus written as rests; chord symbols B dim7 for B o7 |
| [Shades of Light](../src/openbook/shades_of_light.ly.tera) | rbk1:380 | pitches read from blobby hand-drawn heads, may be off a step: lead-in (B5 or A5), bar 5-6 eighth pairs, bar 13 half note (B4/A4); key signature overwritten by time signature, written in C with accidentals |
| [Skating in Central Park](../src/openbook/skating_in_central_park.ly.tera) | rbk1:384 | B bars 4-8 flats read from flat-sign position (Bb vs Cb); last-bar run before D (A flat vs A natural); key sig overwritten by 3/4, written in C; Fine placement under bar 15 of A; repeat dots at end of B not written |
| [Slowly Gone, Bygone](../src/openbook/slowly_gone_bygone.ly.tera) | rbk1:385 | main-section bar 5 (beaming/rhythm reconstructed to fill 4 beats), bar 7 (D#/F# and rhythm unclear), bar 13 first note A or B; end-of-page repeat sign treated as repeat of main section |
| [Something From Everyone](../src/openbook/something_from_everyone.ly.tera) | rbk3:273 | no tempo marking on page; slash bar at end written as rest; repeat start placed before bar 9 (first bar of 32-bar form) |
| [Sometime Ago](../src/openbook/sometime_ago.ly.tera) | rbk1:392 | ending1 m1 and ending2 m1/m3/m9: very high blotted notes (A5/G5 read, could be a step off); ending1 m3 G natural over E7 (no sharp written); ending2 m7 chord Bb7 vs Bb-7; repeat sign at end of last system unclear |
| [Song For Sisyphus](../src/openbook/song_for_sisyphus.ly.tera) | rbk3:274 | bars 19 and 31 add up to only 3.5 beats on the page (written as 7/8 bars with partial); B+7b9 chord symbols placed on barline |
| [Spirit Samba](../src/openbook/spirit_samba.ly.tera) | rbk3:278 | bar 7 C-flat reading; bar 14 natural sign on c''; hollow note heads not machine-checked |
| [Squirrel](../src/openbook/squirrel.ly.tera) | rbk3:282 | none |
| [Swing Dentz Swing](../src/openbook/swing_dentz_swing.ly.tera) | rbk3:292 | no D.C. al Coda text printed; tie at end of first ending back to repeat omitted |
| [Sy Clone](../src/openbook/sy_clone.ly.tera) | rbk3:295 | bar 9 stray bar line / rhythm reconstructed; F7 printed an eighth early |
| [T.J.R.C.](../src/openbook/t_j_r_c.ly.tera) | rbk3:296 | beat of Ab7 (bar 5) and D dim (bar 6) chord changes inferred from label position |
| [The Drive](../src/openbook/the_drive.ly.tera) | rbk2:81 | B bar 2 F4 natural; B bar 7 Ab4 vs A4 natural |
| [The Loop](../src/openbook/the_loop.ly.tera) | rbk3:178 | m12 first note Bb (no accidental on scan; m28 has natural); m39 quadruplet dot ignored |
| [The Meaning of the Blues](../src/openbook/meaning_of_the_blues.ly.tera) | rbk3:192 | none noted; proofread against scan |
| [The Monster and the Flower](../src/openbook/monster_the_flower.ly.tera) | rbk3:200 | B bars 10-13 ces/c natural readings; tie over B repeat omitted; coda navigation text absent |
| [The Real Guitarist](../src/openbook/real_guitarist.ly.tera) | rbk1:358 | m6 first note C# vs other; chord root F vs E; m12 last triplet notes E D vs F E |
| [Theme From Maxine](../src/openbook/theme_from_maxine.ly.tera) | rbk3:302 | pickup note B3 had no visible ledger line; 4-bar tag repeated with fermata written out as printed |
| [Then I'll Be Tired Of You](../src/openbook/then_ill_be_tired_of_you.ly.tera) | rbk3:303 | sections A-D editorial (no rehearsal letters); chord beat positions approximated from symbol placement |
| [Thier's Tears](../src/openbook/theirs_tears.ly.tera) | rbk3:307 | title printed Thier's Tears; chord beat positions approximated; second half written out as printed |
| [Three Flowers](../src/openbook/three_flowers.ly.tera) | rbk1:429 | bar 10 1st ending B4 natural inferred from Bb scan |
| [Thyme's Time](../src/openbook/thymes_time.ly.tera) | rbk3:312 | bar with last two notes read as Db/Cb (flats printed); chord splits in 2nd-ending bar 2, Em7/A7, Dm7/G7b9 placed by symbol position; coda bar 2 tie not printed; sections/form (volta, to coda, solo changes in 4/4) editorial reading |
| [Tidal Breeze](../src/openbook/tidal_breeze.ly.tera) | rbk3:314 | dots above notes not transcribed; chord positions in bars 8, 9, 11, 16 placed by symbol position |
| [Times Lie](../src/openbook/times_lie.ly.tera) | rbk3:316 | repeat start (assumed bar 1) not marked on scan; tied F# across last bars of C section read from scan |
| [Tiny Capers](../src/openbook/tiny_capers.ly.tera) | rbk3:319 | chord placement of G+7 (beat 3) and C#dim7 (beat 4) inferred from label position; bar 23 E flat (no accidental printed) |
| [Tis'](../src/openbook/tis.ly.tera) | rbk3:320 | scan slightly skewed; repeat start assumed at bar 1; accents omitted |
| [To Kill A Brick](../src/openbook/to_kill_a_brick.ly.tera) | rbk3:321 | grace note C# in bar 2; extra vertical lines in bars 6-7 read as non-barlines (bars add to 4 beats); dotted F# half in bar 1 inferred from bar length |
| [Trance](../src/openbook/trance.ly.tera) | rbk1:435 | system 5 bar 1 2nd chord confirmed via Bb scan; open solo/cue bars and coda 5-tuplet |
| [Tune 88](../src/openbook/tune_88.ly.tera) | rbk3:326 | bar 6 and bar 10 sixteenth runs; carried accidentals; rhythm slash staff and accents omitted; repeat start assumed |
| [Wail](../src/openbook/wail.ly.tera) | rbk3:331 | E dim7 chord on beat 3 in bars 1/9/25 (could be 2.5); eighth-run accidentals in bars 3,11,14,19; bar 13 last note D flat by carry |
| [Wall-Eye Blues](../src/openbook/wall_eye_blues.ly.tera) | rbk3:332 | coda handled as 2nd ending; coda f half note has no incoming tie on scan |
| [Waltz For A Lovely Wife](../src/openbook/waltz_for_a_lovely_wife.ly.tera) | rbk1:449 | bar 4 triplet/ledger-line notes smudged (D D C best reading); bars 7-8 tied half E4 vs F4; bar 11 third note E5 vs D5; chord G in bar 1 (not C); solo-fill bars 13-16 written as rests |
| [Waltzin'](../src/openbook/waltzin.ly.tera) | rbk1:451 | bar 12 ledger-line flat note read as Cb4 (could be Bb3); bar 21 last triplet note F4; bars 23-24 curved line written as slur; bar 23 chord F#m7/B vs F#m7b5/B; several tiny sharps/flats read as printed |
| [Wes Side Stroll](../src/openbook/wes_side_stroll.ly.tera) | rbk3:336 | grand staff, melody only; 3 bars on p2 sys2 (treble staff missing in scan) left as spacers; 2nd ending chords assumed; 3-chord bar beats uncertain; solo changes omitted |
| [Why Did I Choose You](../src/openbook/why_did_i_choose_you.ly.tera) | rbk3:344 | triplet of half+quarter read from '3' signs; Gm maj7 written m7+; no natural sign on bar-4 whole note read as Eb |
| [Wild Flower](../src/openbook/wild_flower.ly.tera) | rbk1:464 | no key signature found (flats written as shown); bar 4 last eighth B vs C (C used, as bar 12); curved line bars 21-22 written as slur |
| [You're Everything](../src/openbook/youre_everything.ly.tera) | rbk3:356 | long 2-page tune; dense accidentals read via notehead detection; whole form put in one section A with a repeat; D.S. al Coda on fermata bar; a few tied-note accidentals (courtesy naturals) interpreted |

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
| Tough Talk | rbk1 | horn-section riff: bars 3,4,7,8 (a third of the 12 bars) are stacked dyads/clusters with overlapping smudged heads, no separable melody line; key signature smudged and 16th-note figures with cross-note heads; seen at 250dpi in all four systems of both scans |
| Unquity Road | rbk1 | grand-staff guitar+bass page: melody doubled in two octaves with heads above the staff fused with sharp signs (sys 1 bars 1-3 unresolvable between G#/A#/B), stacked clusters in sys 1 bar 4, sys 2 bar 1 and ending 1 bar 3, meter changes 3/4-4/4; key signature not determinable; well over a quarter of the A section unreadable (checked at 200+ dpi in all six systems) |
| Vashkar | rbk1 | zoomed crops of all three systems (both scans): melody is a modal, chromatic line with nearly every note carrying a smudged accidental fused to heads (sys 1 bars 1-3, sys 2 bars 1-3 sharps/naturals/flats blurred together, pitches between G#/A/A#/B unresolvable), grace/16th clusters blotted, no key signature; far more than a quarter of bars cannot be read reliably |
| Walter L. | rbk1 | chromatic 16th/triplet runs with stacked ledger lines (bars 4,5,7,8,9) and ambiguous rhythm/accidentals illegible in zoomed crops of both scans; well over a quarter unreadable |
| Waltz | rbk1 | notes in 12 of 28 bars (section B, system 3) float 3-6 steps above a steeply sloped staff with no ledger lines, so pitches cannot be read by counting; sharps/heads in bars 3-4 of system 4 ambiguous |
| What Was | rbk1 | two-page chart mixing piano parts: two-staff intro/ending, melody bars written as stacked two- and three-note voicings (A bar 4, B bars 10-16 and the whole last system of page 2 are block chords), 4-sharp signature with notes floating above the staff; melody line not cleanly separable |
| Wings Of Karma | rbk1 | 3-staff ensemble score with no separable melody line and no chord symbols |
