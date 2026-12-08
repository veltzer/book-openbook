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

After the pilot, every remaining Real Book 1-3 title missing from the book was attempted; so far 101 kept and 55 skipped.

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
| [Elizete](../src/openbook/elizete.ly.tera) | rbk1:136 | bars 1-2 quarter before pickup b' vs c''; maj7 chords 7 vs 9; C#4 in first ending bar 14 |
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
| [Hassan's Dream](../src/openbook/hassans_dream.ly.tera) | rbk1:185 | key sig smudged (inferred 5 flats); m8 last two eighths (flat-signed note, possible tie into m9); chord readings m5,m6,m8,m10,ending1; lower second voice in m7-8 omitted |
| [Heaven](../src/openbook/heaven.ly.tera) | rbk1:187 | key sig smudged (inferred Bb major, no time sig, 4/4 assumed); m13 last note Bb vs C; m15 last chord B7 vs Bb7; m16 final note C4 on ledger |
| [Henniger Flats](../src/openbook/henninger_flats.ly.tera) | rbk1:190 | m1 grace-like 16th A before B whole; m7 wavy line not written; m9 first triplet note Bb5 high above staff; m2 flat carry-through on B; bass staff with chords only, melody only written |
| [Hot House](../src/openbook/hot_house.ly.tera) | rbk3:113 | A-naturals after A-flat read as A-flat (m5,11,23,29); m18 and m21 final G read as G-flat; m24 first note read as quarter; m20 first note E-flat |
| [Hotel Vamp](../src/openbook/hotel_vamp.ly.tera) | rbk1:197 | pedal-note vamp, 96 bars; sec3 bar3 head D vs C; repeat placement inferred; ties between different pitches omitted |
| [I Need You Here](../src/openbook/i_need_you_here.ly.tera) | rbk3:122 | m13 stray dot after first quarter ignored; m14 last eighth read as F sharp by carry; chord change positions within bars estimated |
| [I'm Your Pal](../src/openbook/im_your_pal.ly.tera) | rbk1:221 | m6/m10 F natural over D7 (sharp maybe omitted); m5 last Bb by carry; m11 D vs E sixteenth; m13 sixteenths D E; piano part, melody only |
| [In A Capricornian Way](../src/openbook/in_a_capricornian_way.ly.tera) | rbk3:143 | hollow half-note pitches m18 (C) and m20 (G) read against staff; m15 third triplet note read as A-flat by carry; shakes/accents omitted |
| [In Her Family](../src/openbook/in_her_family.ly.tera) | rbk3:144 | m11 second voice (whole note F) omitted; chord G no 3rd written G5; hollow note pitches read against deskewed staff; grace note in ending |
| [In The Days Of Our Love](../src/openbook/in_the_days_of_our_love.ly.tera) | rbk3:146 | no closing repeat sign found for the opening repeat start, repeat omitted; m5 third note read as quarter; m22 quarter-note triplet with split last unit |
| [Irv's At Midnight](../src/openbook/irvs_at_midnight.ly.tera) | rbk3:149 | final head written out linearly (no closing repeat or coda jump on scan); m2 A read as A-flat; F after F-sharp read as F-sharp by carry-over; E-flat after G7 in bridge; chord positions in bar estimated |
| [Julian](../src/openbook/julian.ly.tera) | rbk3:162 | chord split positions inside bars (esp. bar 4 Fm7 3 beats + Bb7); final turnaround bar flats/A-flat read as printed; gis' repeated by accidental carry in A-maj7 bar |
| [Ladies in Mercedes](../src/openbook/ladies_in_mercedes.ly.tera) | rbk3:164 | form (32-bar repeat then coda vamp) taken from signs; tempo marking only 'Salsa' |
| [Leap of Faith](../src/openbook/leap_of_faith.ly.tera) | rbk3:168 | endings (bars 9-12 and Last) are block chords: only top notes written, clusters and stacked sharps uncertain; chord split positions in bar 12; Fb in bar 1; accents omitted |
| [Little Face](../src/openbook/little_face.ly.tera) | rbk3:172 | two-page tune (pp.172-173); bar 32 tie/barlines, bar 51 note values, chord split in bars 16/48; repeat+coda structure inferred from signs |
| [Loud-Zee](../src/openbook/loud_zee.ly.tera) | rbk3:180 | m25-28 tied whole notes C4 vs B3 (ledger) |
| [Lovers Rain Dance](../src/openbook/lovers_rain_dance.ly.tera) | rbk3:181 | E-flat vs E under key sig (m2,6,12,25,39); m28-30 ledger C4; cue pickup omitted; sharps in B section |
| [Mandala](../src/openbook/mandala.ly.tera) | rbk3:188 | m6 second note Cb (ces''); m4 A# vs A; mid-measure barlines merged; chord positions inside bars estimated; accents/tenutos omitted |
| [Matrix](../src/openbook/matrix.ly.tera) | rbk3:190 | m4 last eighth is a dyad (only upper Ab written); m5 low notes B and Ab by ledger position; coda first bar split by barline written as one measure |
| [Mayreh](../src/openbook/mayreh.ly.tera) | rbk3:191 | m11 triplet third note des vs d; coda navigation text absent |
| [Mi Boj a Samba](../src/openbook/mi_boj_a_samba.ly.tera) | rbk3:194 | low notes (b3/a3) have no clear ledger lines; last row ending unmarked |
| [Muezzin'](../src/openbook/muezzin.ly.tera) | rbk3:205 | last chorus D7 bar: last two eighths aes/aes (maybe a natural); tie over first-ending repeat omitted; solo repeat sign and coda route not encoded |
| [Neal's Blues](../src/openbook/neals_blues.ly.tera) | rbk3:209 | bars 11-12 chord stabs: only top notes guessed; bar 4 lower voice omitted |
| [Now He Beats The Drum-Now He Stops](../src/openbook/now_he_beats_the_drum_now_he_stops.ly.tera) | rbk3:215 | m13 chord split; m17 8vb dyad; m18 G+7 start |
| [Number 6](../src/openbook/number_6.ly.tera) | rbk3:217 | stray barlines ignored; m4 last notes by accidental carry; m23 is a 3.5-beat bar (7/8); m20 ais |
| [On The Sly](../src/openbook/on_the_sly.ly.tera) | rbk3:220 | no end repeat sign printed; m5 last note B vs A; falls omitted |
| [Ow!](../src/openbook/ow.ly.tera) | rbk3:230 | last D of bars 1/3/5 read as D flat by accidental carry (no sign printed); m7 second D flat |
| [Panhandle Hook](../src/openbook/panhandle_hook.ly.tera) | rbk3:232 | opening bass-clef vamp (line 1) omitted; head only; no end repeat sign printed |
| [Passport](../src/openbook/passport.ly.tera) | rbk3:234 | 2nd ending bar 2 chord assumed Bb maj7; some low-register pitches (G3/F#3/G#3) read by ledger counting |
| [Patz Blues](../src/openbook/patz_blues.ly.tera) | rbk3:235 | C-flat (B natural) after 8th rest in section B bars 3-4 read as printed; bass staff omitted (piano part) |
| [Picadilly Lilly](../src/openbook/picadilly_lilly.ly.tera) | rbk3:239 | none major; form written as one section A (no rehearsal letters) |
| [Point Of Return](../src/openbook/point_of_return.ly.tera) | rbk3:241 | bar 3 of 7th system short in scan (B half tied to dotted quarter), written as held B; C-flat in 4th system; repeat has no start sign |
| [Prism](../src/openbook/prism.ly.tera) | rbk3:244 | last system bars regrouped into 4/4 (scan prints short bars); end repeat + coda signs written as volta; chord F#m7 / F maj7 split in bar 25 approximate |
| [Rahsaan's Run](../src/openbook/rahsaans_run.ly.tera) | rbk3:246 | drum-solo chord stab not transcribed (rests); volta/coda structure as printed; D4 vs E4 in 2nd ending bar 2 pair |
| [Re-Re](../src/openbook/re_re.ly.tera) | rbk3:247 | m29 F+7 placed on beat 3 (scan between 2 and 3); m24 slanted line written as glissando |
| [Re: Person I Knew](../src/openbook/re_person_i_knew.ly.tera) | rbk3:248 | m7 printed barline after dotted half merged into one measure; coda sign has no To Coda text; chords C+9 written as C9#5 |
| [Relaxin' At Camarillo](../src/openbook/relaxin_at_camarillo.ly.tera) | rbk3:249 | m4 mid-bar barline merged; m4 first note D vs E; m4/m6 unmarked B/E read as flat by accidental carry |
| [Rosewood](../src/openbook/rosewood.ly.tera) | rbk3:250 | last system (B pedal piano voicings) not transcribed; chord positions inside bars approximate; split barlines in m19/m23 merged |
| [Sambacide](../src/openbook/sambacide.ly.tera) | rbk3:258 | mid-measure barlines in m5 and m12 merged; chord positions in m16 and m25 approximate; repeated D sharp read by accidental rule; tempo/time 2/2 cut time |
| [Santurce](../src/openbook/santurce.ly.tera) | rbk3:256 | m4-6 chord positions approximate; carried accidentals (B natural, E flat) applied by rule; m31 G+7 on beat 3 |
| [Seabrook Revisited](../src/openbook/seabrook_revisited.ly.tera) | rbk3:259 | B part m1 first note Eb vs Db; accidentals of 6/8-feel half notes; cautionary sharp readings |
| [Seems To Me](../src/openbook/seems_to_me.ly.tera) | rbk3:262 | none |
| [Serpent's Tooth](../src/openbook/serpents_tooth.ly.tera) | rbk3:263 | slash solo chorus written as rests; chord symbols B dim7 for B o7 |
| [Something From Everyone](../src/openbook/something_from_everyone.ly.tera) | rbk3:273 | no tempo marking on page; slash bar at end written as rest; repeat start placed before bar 9 (first bar of 32-bar form) |
| [Song For Sisyphus](../src/openbook/song_for_sisyphus.ly.tera) | rbk3:274 | bars 19 and 31 add up to only 3.5 beats on the page (written as 7/8 bars with partial); B+7b9 chord symbols placed on barline |
| [Spirit Samba](../src/openbook/spirit_samba.ly.tera) | rbk3:278 | bar 7 C-flat reading; bar 14 natural sign on c''; hollow note heads not machine-checked |
| [Squirrel](../src/openbook/squirrel.ly.tera) | rbk3:282 | none |
| [Swing Dentz Swing](../src/openbook/swing_dentz_swing.ly.tera) | rbk3:292 | no D.C. al Coda text printed; tie at end of first ending back to repeat omitted |
| [Sy Clone](../src/openbook/sy_clone.ly.tera) | rbk3:295 | bar 9 stray bar line / rhythm reconstructed; F7 printed an eighth early |
| [T.J.R.C.](../src/openbook/t_j_r_c.ly.tera) | rbk3:296 | beat of Ab7 (bar 5) and D dim (bar 6) chord changes inferred from label position |
| [The Loop](../src/openbook/the_loop.ly.tera) | rbk3:178 | m12 first note Bb (no accidental on scan; m28 has natural); m39 quadruplet dot ignored |
| [The Meaning of the Blues](../src/openbook/meaning_of_the_blues.ly.tera) | rbk3:192 | none noted; proofread against scan |
| [The Monster and the Flower](../src/openbook/monster_the_flower.ly.tera) | rbk3:200 | B bars 10-13 ces/c natural readings; tie over B repeat omitted; coda navigation text absent |
| [Theme From Maxine](../src/openbook/theme_from_maxine.ly.tera) | rbk3:302 | pickup note B3 had no visible ledger line; 4-bar tag repeated with fermata written out as printed |
| [Then I'll Be Tired Of You](../src/openbook/then_ill_be_tired_of_you.ly.tera) | rbk3:303 | sections A-D editorial (no rehearsal letters); chord beat positions approximated from symbol placement |
| [Thier's Tears](../src/openbook/theirs_tears.ly.tera) | rbk3:307 | title printed Thier's Tears; chord beat positions approximated; second half written out as printed |
| [Thyme's Time](../src/openbook/thymes_time.ly.tera) | rbk3:312 | bar with last two notes read as Db/Cb (flats printed); chord splits in 2nd-ending bar 2, Em7/A7, Dm7/G7b9 placed by symbol position; coda bar 2 tie not printed; sections/form (volta, to coda, solo changes in 4/4) editorial reading |
| [Tidal Breeze](../src/openbook/tidal_breeze.ly.tera) | rbk3:314 | dots above notes not transcribed; chord positions in bars 8, 9, 11, 16 placed by symbol position |
| [Times Lie](../src/openbook/times_lie.ly.tera) | rbk3:316 | repeat start (assumed bar 1) not marked on scan; tied F# across last bars of C section read from scan |
| [Tiny Capers](../src/openbook/tiny_capers.ly.tera) | rbk3:319 | chord placement of G+7 (beat 3) and C#dim7 (beat 4) inferred from label position; bar 23 E flat (no accidental printed) |
| [Tis'](../src/openbook/tis.ly.tera) | rbk3:320 | scan slightly skewed; repeat start assumed at bar 1; accents omitted |
| [To Kill A Brick](../src/openbook/to_kill_a_brick.ly.tera) | rbk3:321 | grace note C# in bar 2; extra vertical lines in bars 6-7 read as non-barlines (bars add to 4 beats); dotted F# half in bar 1 inferred from bar length |
| [Tune 88](../src/openbook/tune_88.ly.tera) | rbk3:326 | bar 6 and bar 10 sixteenth runs; carried accidentals; rhythm slash staff and accents omitted; repeat start assumed |
| [Wail](../src/openbook/wail.ly.tera) | rbk3:331 | E dim7 chord on beat 3 in bars 1/9/25 (could be 2.5); eighth-run accidentals in bars 3,11,14,19; bar 13 last note D flat by carry |
| [Wall-Eye Blues](../src/openbook/wall_eye_blues.ly.tera) | rbk3:332 | coda handled as 2nd ending; coda f half note has no incoming tie on scan |
| [Wes Side Stroll](../src/openbook/wes_side_stroll.ly.tera) | rbk3:336 | grand staff, melody only; 3 bars on p2 sys2 (treble staff missing in scan) left as spacers; 2nd ending chords assumed; 3-chord bar beats uncertain; solo changes omitted |
| [Why Did I Choose You](../src/openbook/why_did_i_choose_you.ly.tera) | rbk3:344 | triplet of half+quarter read from '3' signs; Gm maj7 written m7+; no natural sign on bar-4 whole note read as Eb |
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
| Gaviota | rbk3 | three pages, piano two-staff intro and interlude plus a long melody with triplets and tied bars; not attempted |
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
| High Wire The Aerialist | rbk3 | three pages (~60 bars) with two-voice passages and a free coda; too long to transcribe reliably |
| Hotel Hello | rbk1 | multi-voice piano part seen zoomed: dense three-to-four-voice 8th-note clusters in upper staff area plus a separate bass line, no separable melody |
| Hullo Bolinas | rbk1 | piano grand-staff part: treble holds parallel two-note dyads with a second voice, bass staff holds bass notes plus chord clusters; no separable single melody line |
| Ictus | rbk1 | Zoomed at 220 dpi: Carla Bley piano piece on grand staff, no chord symbols, no time signature, chromatic runs with bass line; no melody plus changes |
| Lie Awake | rbk1 | most of the 8-bar melody sits on cross-shaped noteheads over 1-3 ledger lines (b5/c6/d6) whose pitch cannot be pinned within one step in both scans, plus an unclear triplet/16th rhythm in bar 5 and an unwritten rest bar; more than a quarter of the melody unreadable |
| Moonchild | rbk1 | scan too smudged at zoom: key signature crowded with accidentals, many stray naturals/sharps and beams merge, bar rhythms do not add up; melody not reliably readable |
| Only You Know | rbk3 | two-page piece (A, break, B, funk) with chordal piano-style break passages on page 2; melody not cleanly separable |
| Some Nerve | rbk3 | scan cut off at left edge: clef, key signature and style marking lost; bass-clef part with stacked chord notes, key and melody not reliably determinable |
| Sweeping Up | rbk1 | solo changes vamp: top staff is empty with only chord symbols (D7 Gmaj7 F#m7 Bm Em7 Bm Am7); the written notes are piano chords and bass accompaniment, no melody |
| Swing Shift | rbk3 | written for piano on two staves with block chords in both hands; melody line not separable |
| The Long View | rbk3 | two-page tune (rbk3:176-177) with a second voice: held C over a rest plus quarter-note triplet in bar 4 cannot be written as one melody line without inventing rhythm; ornamented beamed passage with smudges on p.177; dense slash chords |
| Three And One | rbk3 | two-voice parallel-sixth dyads in bars 8-11 (shared stems and rests) and in the coda; melody voice not separable; coda sign/slash-bar form unclear |
