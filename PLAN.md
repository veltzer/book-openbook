# PLAN

Progress notes for adding tunes to the openbook (`src/openbook/`) and the
genre books from the scanned books in `real_books_archive.gi/`. Last updated 2026-12-29.

## Status

- `src/openbook/` holds 4100 tunes, jazz and standards only, in one
  directory per first character of the file name
  (`src/openbook/b/blue_bossa.ly.tera`, `src/openbook/7/728.ly.tera`). A song of
  another genre goes to that genre's book, a directory of its own:
  `src/country/` (263), `src/pop/` (1011, TV themes too), `src/rockbook/`
  (393, one directory per artist), `src/folk/` (9642), `src/gospel/` (301,
  hymns too), `src/christmas/` (155), `src/israeli/` (12),
  `src/classical/` (110). Show tunes stay in the openbook.
- A new book needs a directory, its driver, book and index stanzas in
  `rsconstruct.toml`, a title in `BOOK_TITLES` (`scripts/drivers.py`), its
  prefix in `scripts/check_all.py`, and a card and an entry in the search
  list in `tera.templates/docs/index.html.tera`.
- 1252 tunes, in all the books, were transcribed by eye from the scans (`typesetter =
  "OpenBook contributors (transcribed from scan)"`, `completion = "2"`), by
  book (location prefix): Firehouse_Jazz_Band 233, rbk2 217,
  Latin_Real_Book 144, rbk3 100, Hal_Leonard_Real_Jazz_Book 96,
  New_Real_1 93, New_Real_3 89, New_Real_2 71, Colorado_Cookbook 64,
  rbk1 58, Jazz_Bible_50s 24, StandardsBook 16, TV_Fakebook 15,
  TheBook 12, 557_Standards 12, Worlds_Greatest_Fake_Book 7, Jazz_LTD 1.
- 3538 more Wikifonia imports (batch 8 with 34 tunes, batch 9 with 200,
  batch 10 with 504, batch 11 with 200, mostly for the genre books,
  batch 12 with 300 public-domain tunes, batch 13 with 100 tunes added
  serially in batches of 10, batches 14, 15 and 16 with 200 tunes each
  added serially in twenty batches of 10, and batches 17, 18, 19 and 20
  with 400 tunes each added serially in forty batches of 10) are recorded
  in `doc/IMPORT_PROOFREADING.md`. What remains in the Wikifonia archive
  are mostly duplicates of tunes already in the repository, exercises,
  medleys, and tiny fragments; the converter is not in the repository.
- 9000 public-domain traditional ABC tunes (batch 21 with 400 tunes from
  the Nottingham Music Database, 397 folk and 3 Christmas, all with chord
  changes; batch 22 with 400 folk tunes — 162 remaining chorded Nottingham
  tunes plus 238 top-popular traditional tunes from TheSession.org; and
  batches 23 through 30 with 400 folk tunes each from TheSession.org —
  each added serially in forty batches of 10, plus batches 31 through 35 with 1000 folk tunes each in one hundred batches of 10) are also recorded in
  `doc/IMPORT_PROOFREADING.md`.
- None of the scan transcriptions is proofread; each file's Doc TODO lists
  the bars whose reading was uncertain.
- Duplicate uuids fail the build (`scripts/check_all.py`, tested in
  `tests/test_check_all.py`).
- A tune appears once in a book, and a duplicate fails the build (same
  check, same tests): two files of one book may not share a title (articles,
  case, punctuation and parenthesised parts ignored), nor may one's title
  be an alternate title in another's `subtitle`, unless their composers
  differ (Victor Feldman's Rio and Roberto Menescal's). So a tune known
  under two titles is ONE file, the second title in `subtitle` ("Brazil",
  subtitle "Aquarela Do Brasil"); that is what lets the check catch a later
  import of it. On 2026-12-22, 35 duplicate files were removed from the
  openbook (the better copy kept, the other's `location` merged in). A
  spelling variant with no subtitle to match (Hi-Fly, High Fly) still gets
  past the check: look for the tune before adding it.

## Jazz Fake Book (`jfb`) - done

Source: `real_books_archive.gi/Jazz Fake Book.pdf`, PDF page = book page - 1.
Index: `real_books_archive.gi/index/Jazz_Fakebook.csv` (its page column is the
PDF page).

Every title in the index has been handled: either added or found to be in the
book already (sometimes under another spelling, e.g. "What A Diff'rence A Day
Made", "Strange Fruit" whose title was misspelled "Strang Fruit").

Tunes still at completion 3 (doubtful bars listed in each file's TODO):
`close_as_pages_in_a_book`, `fiesta_in_blue`, `inner_space`,
`lennies_pennies`, `now_he_sings_now_he_sobs`, `out_to_lunch`,
`parkers_mood`, `spain`, `thermo`.

Known book quirks kept as printed:

- The Thrill Is Gone: the page prints copyright 1922 (the song is from 1931).

Credits corrected against the page:

- Sonny Boy: composer "B.G. DeSylva" (the book prints "B.D.").

## Real Book vol 1-3 (`rbk1`, `rbk2`, `rbk3`) - done

Every Real Book 1-3 title missing from the book has been attempted. The kept
tunes, their uncertain readings and every skipped tune with its reason are
listed in `doc/SCAN_TRANSCRIPTIONS.md`.

Sources: `Real Book Vol 1.pdf` (handwritten, PDF page = printed + 8; its own
index is on PDF pages 2-7, `index/Real_Book_1.csv` belongs to another
edition), `realbk2.pdf` (handwritten, printed + 7), `The Real Book of Jazz
Volume III.pdf` (typeset, printed + 5). `Real Book Vol 1 in Bb.pdf` (sounding
pitch a major second below written, PDF page = printed + 10) helps with
unclear notes.

Notes from the earlier rbk1 batches that still hold:

- `the_dolphin`: the melody is mostly guesswork (very crowded handwriting).
- `country_roads`: chords only (completion 1), the melody staff is empty.
- `domino_biscuit`: the voice part is the bass line.
- No chords in the book: `childrens_song`, `broadway_blues`,
  `a_call_for_all_demons` (doChords = false).
- Credits that differ from the page: Afro Blue (Mongo Santamaria, the book
  says John Coltrane), Dexterity (Charlie Parker, the book says Dexter
  Gordon), April In Paris (poet E.Y. Harburg added), Dear Old Stockholm
  (composer "Traditional"; the page prints "Varmland").

## Other scanned books - December 2026

Batches committed 2026-12-18 to 2026-12-20. Book key = location prefix.
Missing = index titles not matched in the book by
title or file name; the count includes OCR-garbled index entries and titles
already tried and skipped, so the real backlog is smaller.

| Book key | PDF | PDF page | Missing |
| --- | --- | --- | --- |
| New_Real_1 | `newreal1.pdf` | printed + 15 | 6 / 236 |
| New_Real_2 | `newreal2.pdf` | printed + 12 | 14 / 218 |
| New_Real_3 | `newreal3.pdf` | printed + 10 | 24 / 197 |
| Latin_Real_Book | `The Latin Real Book.pdf` | printed + 19 | 18 / 177 |
| Colorado_Cookbook | `Colorado Cookbook.pdf` | printed + 3 | 2 / 275 |
| StandardsBook | `The Standards Real Book.pdf` | varies, find it | 24 / 264 |
| Hal_Leonard_Real_Jazz_Book | `Hal Leonard Real Jazz Book.pdf` | printed - 2 | 87 |
| Jazz_LTD | `jazz_ltd.pdf` | printed + 7 | 378 / 523 |
| TheBook | `The Book.pdf` | location = PDF page (index) | |
| 557_Standards | `Guitar - 557 Standards.pdf` | location = PDF page (index) | |
| Jazz_Bible_50s | `Jazz Bible Fakebook - Best Of 50s.pdf` | printed | no index |
| TV_Fakebook | `The TV Fakebook - Hal Leonard.pdf` | printed | no index |
| Worlds_Greatest_Fake_Book | `The World's Greatest Fake Book.pdf` | printed + 14 | no index |
| Firehouse_Jazz_Band | `Dixieland - The Firehouse Jazz Band - Dixieland Fake Book - 778 S Noten Sheets Score Songs Lieder.pdf` | index page = PDF page | 30 / 531 |

Offsets drift by a page or two; always confirm the title on the page.

### New Real Book 1-3, Latin Real Book, Colorado, Standards - nearly done

What is left is mostly duplicates hiding under garbled index titles, and piano
or ensemble scores with no single melody line. Of 130 leftover candidates
tried on 2026-12-20, about 20 were kept.

Known problem: `rio_menescal` (Latin_Real_Book:441) has voice and chords out
of step from section C on (the C section has 5 voice bars against 4 chord
bars). Fix it against the scan.

### Hal Leonard Real Jazz Book - done

Typeset and clean. It has no index CSV in `real_books_archive.gi/index/`; the
list was made from the PDF's own index (text layer, PDF pages 1-12) with
`pdftotext`. 89 tunes kept. Of the 87 index titles not matched, part are
garbled index lines and part were skipped (piano scores, duplicates). The
eight that had been skipped only for lack of time (The End Of Innocence,
The Hawk Talks, East St. Louis Toodle-oo, Flanagan, Purple Orchids, Phoebe's
Samba, Still Warm, Surf Ride) were added on 2026-12-20 (97 kept). The
location is the printed page; printed = PDF + 2 in most of the book, but
the offset drifts to 0 near the end (PDF 328 and 330 print 328 and 330).

Several files lack a poet although the page credits a lyricist (e.g. Gravy
Waltz, lyrics by Steve Allen).

### Firehouse Jazz Band Dixieland Fake Book - done

Typeset and clean, 235 tunes kept (2026-12-20). Before that only Wikifonia
imports pointed at this book. The page with a tune's title carries the
location; a tune's "P.2" page often comes before it in the PDF. The big
circled number on each title page is a tune number, not a page.

Skipped:

- Too long or dense to read reliably: Kansas City Stomps, When I See All
  The Lovin' They Waste On Babies, A Huggin' & A Chalkin', Fidgety Feet,
  South Rampart St. Parade, Duff Campbell's Revenge, Eccentric, Cornet Chop
  Suey, Your Feet's Too Big, Ole Miss, I Wish I Could Shimmy Like My Sister
  Kate, Big Bear Stomp, The Bugle Call Rag, Buddy's Habit, Sobbin' Blues,
  Lazy Daddy, The Whiteman Stomp, Wild Cherries Rag, Sidewalk Blues.
- No single melody line: Livery Stable Blues, The Chant, I Love My Baby,
  Skeleton Jangle, Annie Street Rock, Big Noise From Winnetka.
- Part of the tune missing from the PDF: From Monday On (no chorus),
  Original Dixieland One-Step (only the intro and first strain).
- Duplicates: Doctor Jazz (`dr_jazz`), Ma (He's Making Eyes At Me), Shake It
  & Break It (`weary_blues`).

Doubtful readings to check first: Midnight Choo-Choo chorus bars 29-31 (the
lower of two voices was kept), Grandpa's Spells, and the chromatic tunes
(Satanic Blues, Mister Jelly Lord, Riverside Blues).

### Jazz LTD - not worth continuing

1-bit scans with faded staff lines: of about 90 tunes tried, 2 could be read
(E.T.A. kept, Cariba dropped because two bars had to be guessed).

### The Book, 557 Standards, Jazz Bible 50s, TV Fakebook, World's Greatest - started

First batches added 2026-12-20: TheBook 12 (handwritten; many leftover
index titles are pop or ethnic tunes), 557_Standards 12, Jazz_Bible_50s 25,
TV_Fakebook 15, Worlds_Greatest_Fake_Book 7. The last three have no index
CSV; their candidate lists came from the PDFs themselves. How much of each
is left has not been counted.

## Next

- Count what is left in TheBook, 557_Standards, Jazz_Bible_50s,
  TV_Fakebook and Worlds_Greatest_Fake_Book, and continue them.
- `Just_Standards_Real_Book` (14 missing) has an index but has not been
  tried.
- Many index CSVs point at PDFs that are not in the archive
  (Ultimate-Fake-Book-C, Bill Evans, Pat Metheny, Real Book of Blues, Great
  Gig Book, Django): they cannot be used.
- Proofreading: none of the scan transcriptions has been checked by a
  second reader.

## How a tune is added

Conventions (see `four.ly.tera`, `god_bless_the_child.ly.tera`,
`all_blues.ly.tera`, and for Real Book tunes `round_midnight.ly.tera`):

- One file `src/openbook/<first character>/<snake_name>.ly.tera`: TOML front matter, Doc
  DONE/TODO, `Chords<Ver>` / `Voice<Ver>` parts. Version "Fake" for the fake
  book, "Real" for the real book. The voice part is `{ ... }` without
  `\relative` (the driver adds it).
- Front matter: title, style, composer, poet (if any), piece (tempo/style
  word on the page), copyright (only if printed), typesetter, completion
  ("5" when chords and tune match the scan bar by bar, "3" when parts are
  doubtful), uuid (`python -c 'import uuid;print(uuid.uuid1())'`), structure,
  location (`jfb:<page>` / `rbk1:<page>`, a range when a tune spans two
  pages).
- Multiple names comma separated, never "and"; no double quote inside a
  front matter value (use single quotes for nicknames).
- Transcribe from the scan only, never from memory. No lyric text (add
  "- add the lyrics." to TODO for songs with words).
- `\tempo "Name" 4 = N`, then `\time`, then `\key` on consecutive lines;
  `\myMark` only with accepted names (A, B, C, D, Intro, End, Instr, ...)
  and an empty line before it; no `\bar`, `\include`, `\break`; Dutch note
  names; tabs; `\tuplet` not `\times`.
- Two `[[youtube]]` entries (the original or the recording the page cites,
  plus one more), each verified with
  `https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=ID&format=json`.
- Verify with `python -m scripts.check_all --inputs <file>`, a render
  compared with the scan bar by bar, and finally `rsconstruct build` and
  `rsmultigit check same --terse --no-stop` (from `~/git`).

The batches were run as parallel helpers (5 tunes each) following written
briefs. The briefs and the helper scripts (page rendering, single-tune render,
staff-line pitch finder) lived in a temporary scratchpad under `/tmp` and are
not kept; this section holds what they said.

### Scan transcription batches (December 2026)

The batches ran as about ten parallel helpers with 13-16 tunes each,
following a written brief. What the brief said:

- Check the title is not in the book (loose match on titles and file names,
  alternate titles); skip duplicates.
- Version "Real", `typesetter = "OpenBook contributors (transcribed from
  scan)"`, `completion = "2"`, `location = "<book key>:<page>"`, poet only
  when a lyricist is printed, piece = the style word on the page.
- Doc DONE: PDF and pages, the form. TODO: proofread, verify attribution,
  the uncertain bars.
- One melody line only (top voice of two-voice passages); melody-less bars
  are rests. Skip piano or ensemble scores, unreadable scans, tunes where
  more than about a quarter would be guessed, and tunes only partly in the
  PDF. Never invent notes or chords.
- Validate each file with `python -m scripts.check_all --inputs <file>` and
  a single-tune engraving with no LilyPond warnings, compared with the scan
  bar by bar.
- Then `rsconstruct build` cold (`rsconstruct clean outputs` first) and
  `rsmultigit check same --terse --no-stop`.

`rsconstruct.toml` sets `[build] batch_size = 1000`: with over 3000 songs, a
single derive_metadata batch passes more than the 9000 arguments the build
sandbox (bwrap) accepts.


## Lyrics - done

Started 2026-11-04. Tunes whose front matter names a poet but whose file has
no lyrics part. The Jazz Fake Book prints the lyrics under the melody, so the
tunes located only in it (`jfb:`) are done from that page; the rest need
another source.

Helper scripts for this work live outside the repo (scratchpad of the session):
`page.sh <book page>` renders the fake book page, `compile.sh <tune>` renders the
tera tree, compiles the single tune and prints lilypond's syllable-to-note
alignment bar by bar.

Conventions used: lyrics go in a `Lyrics<Version>` part right after the
`Voice<Version>` part, `doLyrics = true` in that version; a second verse
printed under the first goes in `Lyricsmore<Version>` with `doLyricsmore =
true` and only runs as far as the book prints it; `_` skips an untied note
that has no syllable (tied and slurred continuations never take a syllable
and need no skip); `__` draws the extender after a held syllable; double
quotes are not allowed in lyrics, use single quotes; a lyric that starts with
a digit or contains special characters is written in double quotes as a
lilypond string (`"500"`).

Status 2026-11-07: the fake book pass is complete. 378 of the 396 fake
book tunes with a poet carry lyrics; every one was compiled and its
syllable-to-note alignment compared with the page bar by bar (except
`twisted`, whose file has a TODO to do that check).

Status 2026-11-17: Wikifonia pass. 69 Wikifonia-imported tunes published
1930 or earlier (lyrics public domain in the US) got the original lyrics
from their own `.mxl` (same file the melody was imported from), so the
syllable-to-note alignment comes from the source; added only where the
mxl's syllable-bearing note count (ties and slurs skipped) equals the typed
melody's. Typos and missing hyphens fixed by hand; `poet` added; the
`copyrightextra` and Doc lines updated. Left out on purpose: lyrics written
later than 1930 (`tiger_rag` 1932, `muskrat_ramble` 1950,
`dream_a_little_dream_of_me` 1931, `youre_the_top` 1934) and
`st_louis_blues` (the mxl's dialect text is too garbled). Not done yet
because the note counts differ (slurs or edits in the typed melody) - each
needs a hand alignment: `memphis_blues`,
`i_aint_gonna_give_nobody_none_of_my_jelly_roll`, `my_buddy`,
`runnin_wild`, `nobody_knows_you_when_youre_down_and_out`,
`i_want_to_be_happy`, `trouble_in_mind`, `five_foot_two_eyes_of_blue`,
`ive_found_a_new_baby`, `sunday`, `the_birth_of_the_blues`, `chloe`,
`my_blue_heaven`, `i_wanna_be_loved_by_you`, `if_i_had_you`,
`love_me_or_leave_me`, `happy_days_are_here_again`, `just_you_just_me`,
`bidin_my_time`, `get_happy`.

Status 2026-11-17 (later): the 20 tunes above were done in the same commit.
Then lyrics were added to 13 more public-domain songs (lyrics published
1930 or earlier). From their own Wikifonia `.mxl` (notes match 1:1):
`remember`, `some_sunny_day`, `black_and_blue`, `my_heart_stood_still`,
`thou_swell` (the lyric-bearing `Thou Swell.mxl`, not the `.mxl.1` the
melody came from; same notes). From a Wikifonia `.mxl`, aligned by hand to a
melody typed from another book: `mean_to_me`, `i_got_rhythm` (both with the
second pass of the repeat in `Lyricsmore`), `georgia_on_my_mind`,
`star_dust` (verse and refrain). From the page itself: `sonny_boy` (jfb:354,
second stanza in `Lyricsmore`), `you_made_me_love_you` (jfb:440-441),
`softly_as_in_a_morning_sunrise` (hlrjb:316, Hal Leonard Real Jazz Book
PDF page = book page - 2), `amazing_grace` (jfb:44), `bill_bailey`
(jfb:58), `frankie_and_johnny` (jfb:124), `little_brown_jug` (jfb:222).

Status 2026-11-17 (batch 3): lyrics added to 127 more songs. 112 from their
own Wikifonia `.mxl` (`a_pretty_girl_is_like_a_melody`,
`a_ship_without_a_sail`, `ach_du_lieber_augustin`, `after_the_ball`,
`ah_sweet_mystery_of_life`, `alabama_jubilee`, `alice_blue_gown`,
`all_through_the_night`, `angels_we_have_heard_on_high`, `angry`,
`any_time`, `april_showers`, `at_a_georgia_camp_meeting`, `auld_lang_syne`,
`back_in_your_own_backyard`, `beautiful_dreamer`, `bill`, `blue`,
`blues_my_naughty_sweetie_gives_to_me`, `cant_we_be_friends`,
`careless_love`, `chinatown_my_chinatown`, `choucoune`, `cielito_lindo`,
`ciribiribin`, `clementine`, `daisy_bell`, `danny_boy`, `deck_the_halls`,
`dixie`, `down_among_the_sheltering_palms`, `dream_a_little_dream_of_me`,
`drink_to_me_only_with_thine_eyes`, `falling_in_love_again`,
`fascination`, `fine_and_dandy`, `girl_of_my_dreams_i_love_you`,
`give_my_regards_to_broadway`, `god_rest_ye_merry_gentlemen`,
`guantanamera`, `hard_times_come_again_no_more`, `he_was_too_good_to_me`,
`hello_ma_baby`, `honey`, `how_come_you_do_me_like_you_do`,
`i_guess_ill_have_to_change_my_plan`, `i_may_be_wrong`, `i_want_a_girl`,
`i_want_a_little_girl`, `ida_sweet_as_apple_cider`,
`if_i_could_be_with_you_one_hour_tonight`,
`if_you_were_the_only_girl_in_the_world`,
`ill_build_a_stairway_to_paradise`, `im_confessin`, `indian_summer`,
`jazz_baby`, `jeanie_with_the_light_brown_hair`, `joy_to_the_world`,
`just_a_gigolo`, `lazy_river`, `le_temps_des_cerises`,
`lover_come_back_to_me`, `ma_hes_making_eyes_at_me`, `macnamaras_band`,
`make_believe`, `muskrat_ramble`, `my_bonnie_lies_over_the_ocean`,
`my_wild_irish_rose`, `nagasaki`, `nobodys_sweetheart`, `o_christmas_tree`,
`o_sole_mio`, `oh_my_darling_clementine`, `pagan_love_song`,
`peg_o_my_heart`, `please_dont_talk_about_me_when_im_gone`, `pretty_baby`,
`roses_of_picardy`, `say_it_with_music`, `shine_on_harvest_moon`,
`sing_you_sinners`, `sposin`, `st_louis_blues`, `star_spangled_banner`,
`streets_of_laredo`, `stumbling`, `thats_my_weakness_now`,
`the_anniversary_song`, `the_irish_washerwoman`, `the_love_nest`,
`the_man_on_the_flying_trapeze`, `the_old_rugged_cross`,
`the_one_i_love_belongs_to_somebody_else`, `the_song_is_ended`,
`the_sweetheart_of_sigma_chi`, `the_whiffenpoof_song`, `thinking_of_you`,
`tiger_rag`, `too_ra_loo_ra_loo_ral`, `toot_toot_tootsie`, `wabash_blues`,
`waltzing_matilda`, `we_wish_you_a_merry_christmas`,
`wearing_of_the_green`, `wedding_bells`, `whatll_i_do`,
`when_day_is_done`, `when_irish_eyes_are_smiling`, `why_was_i_born`,
`yes_we_have_no_bananas`, `you_brought_a_new_kind_of_love_to_me`,
`yours_is_my_heart_alone`) and 15 aligned by hand (`apres_un_reve`,
`buddy_bolden_blues`, `dark_eyes`, `down_by_the_riverside`, `el_choclo`,
`el_relicario`, `hava_nagilah`, `la_cumparsita`, `la_paloma`, `misirlou`,
`see_see_rider`, `strike_up_the_band`, `sweet_georgia_brown`,
`two_guitars`, `when_the_saints_go_marching_in`). Every other tune with a
poet and no lyrics has lyrics still under copyright (published 1931 or
later).

Status 2026-11-18: lyrics added to the remaining 691 vocal and vocalese tunes
across the repository (`690` in `src/openbook/` plus
`src/israeli/geshem.ly.tera`):

- 492 Wikifonia-imported tunes in `src/openbook/` extracted directly from their
  own `.mxl` in `real_books_archive.gi/Wikifonia.tar.xz` (1:1 syllable-bearing
  note match).
- 48 tunes in `src/openbook/` cross-matched and aligned to corresponding `.mxl`
  files in `real_books_archive.gi/Wikifonia.tar.xz` (`a_child_is_born`,
  `agua_de_beber`, `alfie`, `all_in_love_is_fair`, `all_my_tomorrows`,
  `april_in_paris`, `arent_you_glad_youre_you`, `besame_mucho`, `cest_si_bon`,
  `day_dream`, `days_of_wine_and_roses`, `early_autumn`, `estate`, `girl_talk`,
  `god_bless_the_child`, `how_about_you`, `i_fall_in_love_too_easily`,
  `i_get_a_kick_out_of_you`, `i_remember_clifford`, `i_wont_dance`,
  `in_a_sentimental_mood`, `invitation`, `is_you_is_or_is_you_aint`,
  `its_all_right_with_me`, `just_one_of_those_things`, `laura`,
  `love_is_here_to_stay`, `lullaby_of_the_leaves`, `lush_life`,
  `mack_the_knife`, `moon_river`, `my_mans_gone_now`, `old_devil_moon`,
  `orange_colored_sky`, `out_of_nowhere`, `perdido`, `pure_imagination`,
  `rain`, `september_song`, `someday_youll_be_sorry`, `sophisticated_lady`,
  `speak_low`, `star_eyes`, `the_more_i_see_you`, `triste`, `wave`,
  `when_you_wish_upon_a_star`, `you_dont_know_what_love_is`).
- 26 tunes in `src/openbook/` aligned from `Jazz Fake Book.pdf`,
  `The Real Vocal Book.pdf`, `The Standards Real Book.pdf`, `New Real Book`, or
  alternate-title `.mxl` files in `Wikifonia.tar.xz` (`afro_blue`,
  `baltimore_oriole`, `barquino`, `black_orpheus`, `centerpiece`,
  `could_it_be_you`, `eleanor_rigby`, `emily`, `i_double_dare_you`,
  `if_you_never_come_to_me`, `im_an_old_cowhand`, `it_dont_mean_a_thing`,
  `je_suis_seul_ce_soir`, `love_story`, `lover`, `mas_que_nada`, `meditation`,
  `nobody_else_but_me`, `o_grande_amor`, `peace`, `retrato_em_branco_e_preto`,
  `solamente_una_vez`, `the_inch_worm`, `turn_out_the_stars`,
  `when_lights_are_low`, `you_better_go_now`).
- 8 `jfb` tunes whose pages print only the instrumental head but carry a `poet`
  credit (`its_sand_man`, `johnnys_theme`, `king_porter_stomp`,
  `maple_leaf_rag`, `salt_peanuts`, `shiny_stockings`,
  `swinging_shepherd_blues`, `tickle_toe`).
- 39 jazz standards in `src/openbook/` with lyrics or vocalese from
  `The Real Vocal Book.pdf` or `Wikifonia.tar.xz` (`9_20_special`,
  `a_night_in_tunisia`, `all_blues`, `blue_monk`, `confirmation`, `cottontail`,
  `crystal_silence`, `donna_lee`, `doodlin`, `doxy`, `four`, `good_bait`,
  `goodbye_pork_pie_hat`, `groovin_high`, `joy_spring`, `lady_bird`,
  `little_bs_poem`, `little_niles`, `maiden_voyage`, `midnight_sun`, `moanin`,
  `mr_pc`, `naima`, `nefertiti`, `nicas_dream`, `nuages`, `oleo`, `red_clay`,
  `so_what`, `song_for_my_father`, `stolen_moments`, `straight_no_chaser`,
  `take_five`, `the_duke`, `tune_up`, `walkin`, `watermelon_man`,
  `what_am_i_here_for`, `whisper_not`).
- 77 additional jazz standards in `src/openbook/` with vocalese or lyrics
  (`african_flower`, `afternoon_in_paris`, `air_mail_special`, `airegin`,
  `along_came_betty`, `anthropology`, `au_privave`, `bags_groove`,
  `bemsha_swing`, `billies_bounce`, `birdland`, `birks_works`,
  `black_and_tan_fantasy`, `blue_in_green`, `blue_train`, `blue_trane`,
  `blues_for_alice`, `c_jam_blues`, `cantaloupe_island`, `ceora`,
  `chelsea_bridge`, `colonel_bogey`, `con_alma`, `corner_pocket`, `daahoud`,
  `dansons_la_gigue`, `dear_old_stockholm`, `epistrophy`, `exodus`,
  `flying_home`, `footprints`, `four_brothers`, `freddie_freeloader`,
  `half_nelson`, `hi_fly`, `in_walked_bud`, `in_your_own_sweet_way`,
  `infant_eyes`, `israel`, `jeannine`, `jitterbug_waltz`, `jive_at_five`,
  `jordu`, `killer_joe`, `lazy_bird`, `lester_leaps_in`, `lil_darlin`,
  `little_rootie_tootie`, `midnight_mood`, `milestones`, `moments_notice`,
  `monks_dream`, `nows_the_time`, `ornithology`, `parkers_mood`,
  `pent_up_house`, `petite_fleur`, `quiet_now`, `recado_bossa`,
  `rhythm_a_ning`, `robbins_nest`, `ruby_my_dear`, `sack_of_woe`,
  `scrapple_from_the_apple`, `sister_sadie`, `solar`, `spain`, `st_thomas`,
  `time_remembered`, `unit_seven`, `valse_hot`, `walkin_shoes`, `warm_valley`,
  `windows`, `woodchoppers_ball`, `woody_n_you`, `yardbird_suite`).
- `src/israeli/geshem.ly.tera`: aligned Verse 1 from its `Extra` block to
  `VoiceMy` in `LyricsMy`.

Status 2026-11-18 (later): `skyliner` got its lyrics from the page (jfb:340,
three lines under the A part; the book credits no lyricist, so no `poet`).
`burgundystreet_blues` is an instrumental: its Wikifonia `.mxl` carries only
the digits `2 1 4 3 1 2` as lyric text, so the bogus lyrics part and the
`poet` were removed. That `.mxl` is also not the tune the reference points
at (a 32 bar tune in E flat minor), so the real 12 bar blues was typed from
the Firehouse page (PDF 659, tune 458) as the default `Firehouse` version
and the title and composer corrected. `thats_a_plenty` stays instrumental: neither its `.mxl`
nor the Firehouse pages (PDF 356-358) print words, and the later lyrics are
still under copyright.

Melody edits made while adding lyrics (the book prints no tie/slur there):
`boplicity` bars 2-3 and 27. Bars where the book's ties and the typed melody
disagree are listed as TODO lines in the files (`fever`,
`a_lot_of_livin_to_do`, `frosty_the_snow_man`, `im_glad_there_is_you`,
`lets_get_away_from_it_all`, `do_you_know_what_it_means_to_miss_new_orleans`,
`put_your_little_foot_right_out`, `van_lingle_mungo`, `new_york_afternoon`).

Fake book tunes missing lyrics at the start (353):

a_beautiful_friendship, a_cottage_for_sale, a_felicidade,
a_ghost_of_a_chance, a_good_man_is_hard_to_find, a_lot_of_livin_to_do,
a_string_of_pearls, a_sunday_kind_of_love, a_taste_of_honey,
across_the_alley_from_the_alamo, after_hours, after_youve_gone,
aint_misbehavin, all_about_ronnie, all_of_you, alright_okay_you_win, amapola,
and_all_that_jazz, arent_you_glad_youre_you, baby_wont_you_please_come_home,
ballin_the_jack, basin_street_blues, bernies_tune, bess_you_is_my_woman,
blue_and_sentimental, blue_champagne, blueberry_hill, blues_in_the_night,
boplicity, born_to_be_blue, button_up_your_overcoat, bye_bye_blues, caldonia,
candy, carioca, carolina_moon, cc_rider, charmaine, cherokee,
choo_choo_ch_boogie, close_as_pages_in_a_book, come_sunday, comes_love,
count_every_star, crazy_rhythm, cute, dc_farewell, dearly_beloved, deed_i_do,
dinah, do_nothin_till_you_hear_from_me,
do_you_know_what_it_means_to_miss_new_orleans,
dont_let_the_sun_catch_you_cryin, dont_take_your_love_from_me,
down_by_the_riverside, east_of_the_sun, everybody_loves_my_baby,
everythings_coming_up_roses, evry_time_we_say_goodbye, exactly_like_you,
falling_in_love_with_love, fever, fine_and_mellow, fool_that_i_am,
for_all_we_know, for_every_man_theres_a_woman, for_sentimental_reasons,
for_you_for_me_for_evermore, from_this_moment_on, frosty_the_snow_man,
gee_baby_aint_i_good_to_you, getting_to_know_you, god_bless_the_child,
goin_out_of_my_head, gone_with_the_wind, guess_who_i_saw_today, happy_talk,
harlem_nocturne, harolds_house_of_jazz, haunted_heart, hello_dolly,
hello_young_lovers, high_society, hooray_for_love, i_cant_get_started,
i_cover_the_waterfront, i_cried_for_you, i_didnt_know_what_time_it_was,
i_dont_know_why_i_just_do, i_love_lucy, i_love_paris, i_loves_you_porgy,
i_see_your_face_before_me, i_should_care, i_will_wait_for_you,
i_wish_you_love, i_wont_dance, if_ever_i_would_leave_you, if_i_were_a_bell,
ill_always_be_in_love_with_you, ill_be_around, ill_get_by, ill_take_romance,
ill_walk_alone, ill_wind, im_confessin_that_i_love_you, im_glad_there_is_you,
im_gonna_sit_right_down_and_write_myself_a_letter, im_old_fashioned,
in_a_little_spanish_town, in_a_shanty_in_old_shanty_town,
in_the_blue_of_evening, in_the_mood, in_the_still_of_the_night, indiana,
intermission_riff, is_you_is_or_is_you_aint, it_aint_necessarily_so,
its_a_blue_world, its_magic, its_not_for_me_to_say, its_only_a_paper_moon,
its_sand_man, its_the_talk_of_the_town, ive_got_you_under_my_skin,
ive_grown_accustomed_to_her_face, ive_heard_that_song_before, jersey_bounce,
jim, jingle_bell_rock, johnny_one_note, johnnys_theme, johnson_rag,
juke_box_saturday_night, jumpin_with_symphony_sid,
june_is_bustin_out_all_over, june_night, just_in_time, king_porter_stomp,
laugh_clown_laugh, lazy_afternoon, let_it_snow_let_it_snow_let_it_snow,
let_the_good_times_roll, let_there_be_love, let_there_be_you, lets_dance,
lets_fall_in_love, lets_get_away_from_it_all,
life_is_just_a_bowl_of_cherries, linger_awhile, little_girl,
little_girl_blue, lonely_woman, long_ago_and_far_away,
look_for_the_silver_lining, louisiana, love_is_a_simple_thing,
love_walked_in, lullaby_of_the_leaves, lush_life,
mad_about_him_sad_without_him_how_can_i_be_glad_without_him_blues,
mad_about_the_boy, make_someone_happy, malaguena, manhattan, maple_leaf_rag,
margie, memories_of_you, memphis_in_june, merry_christmas_baby,
midnight_blue, milenberg_joys, moon_love, moonglow, moonlight_and_roses,
moonlight_bay, moonlight_cocktail, moonlight_on_the_ganges, more,
more_than_you_know, my_heart_belongs_to_daddy, my_melancholy_baby,
my_monday_date, my_prayer, my_shining_hour, nevertheless_im_in_love_with_you,
new_york_afternoon, no_moon_at_all, none_but_the_lonely_heart,
oh_look_at_me_now, oh_what_a_beautiful_mornin, oh_what_it_seemed_to_be,
oh_you_beautiful_doll, on_a_clear_day_you_can_see_forever,
on_a_little_street_in_singapore, on_a_slow_boat_to_china,
on_the_street_where_you_live, on_the_sunny_side_of_the_street,
once_upon_a_summertime, one_mint_julep, open_country, paper_doll,
peel_me_a_grape, pennies_from_heaven, people, people_will_say_were_in_love,
pick_yourself_up, poinciana, pompton_turnpike, put_on_a_happy_face,
put_your_little_foot_right_out, red_top, river_stay_way_from_my_door,
rock_a_bye_your_baby_with_a_dixie_melody, rockin_chair, rosetta, route_66,
royal_garden_blues, salt_peanuts, samba_de_orfeu, saturday_night_fish_fry,
second_hand_rose, senor_blues, sentimental_journey, sermonette,
shake_rattle_and_roll, shes_funny_that_way, shine, shiny_stockings,
shoo_fly_pie_and_apple_pan_dowdy, side_by_side, skylark, small_world,
smoke_gets_in_your_eyes, smoke_rings, so_nice, solitude,
some_enchanted_evening, some_of_these_days, sometimes_im_happy,
song_of_the_islands, songbird_thank_you_for_your_lovely_song, sonny_boy,
south_of_the_border, spring_can_really_hang_you_up_the_most,
spring_will_be_a_little_late_this_year, squeeze_me, stay_as_sweet_as_you_are,
stompin_at_the_savoy, struttin_with_some_barbeque, sugar, sugar_foot_stomp,
sunny_side_up, sunrise_serenade, sweet_and_lovely, sweet_eloise,
sweet_sue_just_you, swingin_the_blues, swinging_shepherd_blues,
taint_nobodys_biz_ness_if_i_do, taint_what_you_do, thats_entertainment,
thats_life, the_best_is_yet_to_come, the_best_things_in_life_are_free,
the_breeze_and_i, the_christmas_song, the_glory_of_love, the_glow_worm,
the_good_life, the_gypsy, the_jazz_me_blues, the_joint_is_jumpin,
the_lady_is_a_tramp, the_last_time_i_saw_paris, the_man_that_got_away,
the_new_frankie_and_johnnie_song, the_partys_over, the_peacock,
the_peanut_vendor, the_preacher, the_rain_in_spain, the_sheik_of_araby,
the_song_is_you, the_surrey_with_the_fringe_on_top, the_tailgate_ramble,
the_thrill_is_gone, the_touch_of_your_lips,
the_world_is_waiting_for_the_sunrise, there_are_such_things,
there_is_no_greater_love, therell_be_some_changes_made,
theres_a_boat_dats_leavin_soon_for_new_york, theres_a_small_hotel,
these_foolish_things, they_didnt_believe_me, this_love_of_mine, tickle_toe,
tin_roof_blues, tis_autumn, tishomingo_blues, together, too_darn_hot,
travlin_light, tuxedo_junction, twisted, undecided, under_a_blanket_of_blue,
until_the_real_thing_comes_along, van_lingle_mungo, very_early,
violets_for_your_furs, wagon_wheels, wait_till_you_see_her,
walkin_my_baby_back_home, watch_what_happens, way_down_yonder_in_new_orleans,
we_kiss_in_a_shadow, weary_blues, well_you_neednt, west_end_blues,
what_kind_of_fool_am_i, whats_new, when_my_sugar_walks_down_the_street,
when_your_lover_has_gone, where_flamingos_fly, where_is_love, where_or_when,
while_were_young, who, who_can_i_turn_to, why_do_i_love_you,
will_you_still_be_mine, willow_weep_for_me, witchcraft,
with_a_little_bit_of_luck, work_song, wouldnt_it_be_loverly,
wrap_your_troubles_in_dreams, yes_indeed, yesterdays, you_better_go_now,
you_call_it_madness, you_came_a_long_way_from_st_louis, you_made_me_love_you,
you_turned_the_tables_on_me, youd_be_so_nice_to_come_home_to,
youll_never_walk_alone, young_and_foolish, young_at_heart,
younger_than_springtime, youre_my_everything, youre_the_cream_in_my_coffee.
