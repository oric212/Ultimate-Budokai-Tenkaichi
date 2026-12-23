# Ultimate Budokai Tenkaichi: project outline

Written 2026-12-22. Private project.

## Goal

One game with BT3's combat, BT2's story, and the modes, music, fighters and stages of both, behind one main menu.

## Decisions (the user)

| Topic | Decision |
| --- | --- |
| Engine | A single engine, no switching between two programs |
| Loading | Almost instant |
| BT2 story | Kept, without the map sections |
| Events during story fights | Work as in BT3 |
| Fights and duplicate fighters | BT3's version, with BT3's costumes; BT2's costumes are left out. Story scenes and fights use the BT3 costume that matches the outfit BT2's scene asks for |
| Dragon Balls and items from BT2's map | Left out: BT2's story pays money only |
| BT2's 41 optional town fights | Kept as a separate list of extra battles |
| BT3's own story mode | Kept, as its own main menu entry |
| Stages | The same stage in both games: BT3's version. Otherwise both are kept |
| Main menu | Only BT2's important menus come over (decided 2026-12-22): its story menu and its tower, each opened by its own entry. Everything else keeps BT3's menus |
| First version includes | Online play, 60 fps and HD textures |
| Release | Private for now |

## Approach

- **Base:** [Tenkaichi3Decomp](https://github.com/z3xox/Tenkaichi3Decomp), the native BT3 port made by z3xox and its
  contributors. This project only extends it; their credits, licences and notices stay in place. It has the combat, readable source, and support for added stages, songs
  and menu entries.
- **BT2 content:** a converter reads it from the user's own BT2 disc image into files the port can load.
- **BT2-Recomp:** the reference for how BT2's story behaves. It is not linked in.
- **Game data** stays in ignored local folders and is never committed.

## Story flow

Choose episode -> cutscene -> fight in BT3 -> results -> next part.

Both games' story scripts use the same container (`GSCF`), but their commands differ. The converter keeps the cutscenes,
fight setup, rules and rewards, and drops the map commands.

Size: 25 episodes, 200 playable parts, 621 scene files.

**Dropped with the map:** the world map, 73 towns, BT2's shop and the chases. The towns' Dragon Balls and items are
left out, and their 41 optional fights become the extra battles list.

## Steps

1. **Base:** build the BT3 port unchanged from the user's disc and play a fight.
2. **Content test:** compare the two discs' stages and fighters, and play a BT2 song in BT3.
3. **Story test:** episode 0 part 0 (Piccolo against Raditz) from cutscene to fight to results. This part can be lost and
   still continue, so it also tests the special rule.
4. **Lists:** compare the modes of the two games, and add BT2's songs (`tools/songs.py`; all 36 are in).
5. **Whole story:** convert every episode, then sweep all 200 parts automatically. Then add the 41 extra battles.
6. **BT2-only modes,** once step 4 shows which there are.
7. **Main menu and one save.** First a short test: does BT2's menu file load in BT3's menu system? That decides between BT2's
   menu and the fallback.
8. **Loading times:** measure, then load ahead during cutscenes and menus.
9. **60 fps and HD textures:** check both with the BT2 content added. Online play is BT3's own: BT2's story and tower are single
   player, and their changes to the fight code only apply in their battles. Linked copies on one PC stayed in sync, with added
   delay and lost packets, also against the plain port 0.1.39.6; BT2's files do not change the port's gameplay fingerprint.

## What the discs hold (compared 2026-12-22)

- **Stages:** each of BT2's 16 is on the BT3 disc under the same number, by model data. The two weakest matches, 0 and 14, were
  checked further: 0 is the Wasteland in both, and 14 is an ice stage (BT3's Glacier), going by BT2's cut-off file name.
- **Fighters:** each of BT2's 130 has a BT3 counterpart, matched by model and animation data. Least certain: Arale (BT3's 156),
  whose data is almost all new. BT2's fighter slots 130 to 139 are empty.
- **Songs:** none of BT2's 36 is on the BT3 disc.

- **Scene-only characters:** eight characters stand in BT2's scenes without being fighters (King Kai, Babidi and others; 17
  chapters). BT3 has no model of them, so theirs come from the BT2 disc.

So the BT2 content to add is the songs, the story, its eight scene-only characters and any BT2-only modes. No stage or
fighter needs converting.

## Rewards (decided 2026-12-22)

- BT2's story parts pay money only: no BT2 items, no Z-items and no Dragon Balls. Z-items come from BT3's own modes and shop.

## BT2's tower (Ultimate Battle Z, asked for 2026-12-22)

- Its own main menu option, with BT2's own menus loaded from the user's disc, not BT3's course screen.
- 15 courses with 108 fights, on BT2's disc in `DATA/ZS2US_1.AFS` file 1369 (7 packed screens, `tools/bpe.py`). Screen 4 has
  the courses (part 20), the fights (35) and the items (36, 37).
- Its menu movies are an older version of BT3's format. `tools/movie.py` converts all 27 and `tools/menus.py`
  prepares the screens as added files.
- The course select runs in the port (`engine/src/battle/bt2_menu.c`), with BT2's own rules for opening courses and for which
  opponents are still hidden. Which picture goes where comes from BT2's menu program.
- After the course comes BT2's character select (screen 3) with its own list of fighters and forms, then the course's battles
  in BT2's order, with BT2's opponents and computer levels for each game level. A tag match has two
  fighters on each side; every other rule gives the player one. A survival course is a single battle against five opponents,
  and the last rule is one against two. All 84 battles were checked against BT2's rosters.
- BT2's own screens frame a run: the match screen with the next opponents, the points and bonuses of each battle, and the end
  screen with time, record and newly opened courses. The points become money once the course is cleared.
- Stage and music of each battle, and when a course's hidden opponent joins, follow BT2's tables.
- Played by the test switch (2026-12-22): a normal course, tag, one against two, survival (won and lost), and the hidden opponent
  on the highest level.
- Not known: whether BT2 carries health between the battles of a normal course (each starts full here).

## How the story runs (decided 2026-12-22)

A native story module in the port, written for this project, runs BT2's scene files as they are on the user's disc.

- Both games use the same script container, and BT3's script machine (`src/sys/gsc.c`) takes any command table. The module is a
  table of BT2's commands, carried out with BT3's fighters, camera, text and fades.
- The 400 cutscene files use about 40 commands. BT2-Recomp is the reference for what each one does.
- Text files have the same layout in both games. Command 1010 holds a fight's rules, teams and rewards.
- The map, towns, shop and chases are not needed.

## BT2 fights stay BT2 fights (decided 2026-12-22)

- Each part of BT2's story is its own part in the port, with exactly BT2's fighters, scenes and rules. It never reuses a BT3
  story fight, even where both games tell the same moment: BT2's Piccolo against Raditz has no Goku in it.
- The battles are exact: BT2's opponents and their order, computer level, time limit, win rule and scenes. BT3 is only the
  engine: combat, models, stages. All 200 fights' opponents have a match (1 to 5 per fight, checked 2026-12-22).
- BT2's story follows its own order of episodes and parts. Every part is open from the start and can be played in any
  order (asked for 2026-12-22); BT3's own story keeps its normal unlocking.
- Not exact yet: the opponents' Z-items.
- When a fighter of a team is beaten, the next one comes in by itself, on both sides (fixed 2026-12-23). BT3's own story leaves that to its
  scripts, which BT2's fights do not have: the beaten fighter stayed down and the fight never ended.
- Scenes show everybody BT2 shows, up to ten characters, all as plain models (`bt2_cast.c`) that leave when the fight starts; the
  two real fighters are hidden until then, because fight rules would push them off their places. Several may share one model
  (four Saibamen). Whoever the scene does not place stands on their numbered spot of BT2's stage file.
- The eight scene-only characters: both games keep the same meshes and textures, only the file header and the order of the
  sections differ, so `tools/cast.py` re-orders the files from the user's disc.
- BT3's version of three stages is placed differently: the Cell Games arena is 15 units higher, the tournament ring 12,
  and the Time Chamber's open ground is 520 units further forward. Scenes there move along, characters and camera both.
  Where one of BT3's hills is higher than BT2's, whoever stands there and the camera looking at them are raised onto it.
  Characters standing in a dip that BT3 fills in are lifted out too, and the camera aims again when a hidden one appears.
- Many BT2 shots start at a character's feet and end on the face. A line stays until the camera has stopped, plus half a
  second. Voiced lines move on half a second after the voice, silent ones after the time it takes to read them; no button is
  needed, but it still skips. BT3's own story needs none either: all 1256 of its spoken lines wait only for the voice.
- Camera moves that go on long after a line has been said run faster, so the line ends soon after the voice (asked for 2026-12-23).
  What is left of a wait is a character's gesture in BT2's script.
- Skipping a scene still carries out its placing, showing and moving steps, at once, so nobody is left standing inside
  somebody else (fixed 2026-12-23).
- Loading: the jobs behind a loading screen run back to back, and the screen only shows after 0.4 seconds. Online play and
  recorded input keep the original pace. The files a BT2 chapter uses are noted in `gamedata/preload` when it is first played;
  after that a thread of its own reads them into memory while the cursor is on the chapter.
- With smooth motion on, no in-between picture is made across a camera cut.
- Characters do not turn see-through near the camera in a scene, as fighters do in a fight.
- Scenes, fights and the tower play the songs BT2 names for them; most parts use two or three.

## BT2's story menu (asked for 2026-12-22)

- What is cleared in the story and the tower is kept in `bt2_progress.bin` in the saves folder; money goes into BT3's save.
  Both are written after each won chapter; a cleared chapter gets its star, and the achievement ratio counts it.
- The game level (1 to 3) moves the opponents' computer level, more gently than in BT2 (asked for 2026-12-23). Goku asks for the
  level and says one line once it is chosen, the same for all three, as in BT2's own menu program.
- BT2's menu pictures are enlarged four times with sharp edges when no texture pack replaces them (`art_sharp.c`), also the two
  BT2 entries of the main menu. BT3's own art is left alone. `BT3_SHARP_ART=0` turns it off.
- The BT2 story entry opens BT2's own story menu: `DATA/ZS2US_1.AFS` file 1363, three screens. Its movies convert like the
  tower's; `tools/menus.py` prepares both menus, the guide's voice lines and the
  two modes' own BT2 icons for the main menu from the user's disc. The world map stays left out.
- The voices of BT2's scenes and story menu follow the game's own voice option (English by default);
  "BT2 story voices" in the settings window's audio page can pick English or Japanese for them alone.
- Eight chapters have a voiced story event (files 654 to 662, named by command 1003 of the chapter's map script), before or after
  the after-fight scene. It plays on BT2's own event stage (converted from the disc by `tools/stage.py`; fog and light settings come
  from BT3's stage of the same place), with BT2's characters, animations, camera moves, white fades, cries, set eyes and
  faces, and the shots' sound effects. Not compared with the running BT2 yet, since these events only follow a won fight there.
- The first eye picture of some event models is a glance, not shut eyes: these characters never blink. `tools/eyes.py` adds small
  glances made from the model's own face, and the eyes glide to them (BT2 jumps to a much wider one).
- Auras, vanishing and the transformation flash of BT2's scenes (commands 10009 and 10010, and `e` / `E` of an event's shot) are
  this game's own effects, which BT2's program calls with the same numbers. Still missing: beams, the fusion light (3) and the
  effects -2, -1, 5, 7 and 8 of the events' shots, and commands 4005, 4006 and 4008.
- Narrator lines without a voice are silent in BT2 too: wherever such a line has its own place among the voice files, the file
  there is an empty stub in both languages (559 of 613; the other 54 have no voice number to look up).
  A sound recording of the running BT2 (episode 21, part 4) agrees: only the song plays until the first character speaks.
- Subtitles are laid out again from BT2's text: words it broke at a line's end are joined ("Z-fighters", "battlefield"), and the
  lines of one subtitle are kept about the same length. BT2's own spelling mistakes are left as they are.
- The mouths follow the voices (asked for 2026-12-23): in BT2's scenes the mouth's opening (closed or one of three) comes
  from the loudness stored in the voice file, at the place the voice is being heard, and against the sound just before
  and after it, so syllables show in a loud stretch too. Each opening is kept for a tenth of a second, as in BT3's own
  talk loop; shorter ones look like a flicker of the face.
- Whose mouth moves is the last value of each line in BT2's scene files, in the events as well. (The third value, used
  before, is somebody else in about a quarter of the voiced lines.) BT2 itself plays a talk loop through the whole line;
  its few lines with mouth type 4 hold the mouth open. The disc's own `LIPS` tracks fit none of the story lines tried.
- Added files are numbered 100000 + BT2's own file number; the menus start at 160000, past the last of them.

## Changes to the port

Kept in `patches/`, on top of Tenkaichi3Decomp commit aec1f8a. `build.py` fetches that version, applies them and builds the game.

- **BT2's story and tower** (`0002-bt2-story.patch`): the native story module, BT2's story menu and tower. Subtitles are laid out
  again in wide lines and continue by themselves (BT2 waits for a button). All 200 chapters are played by a hidden test run
  (scene, fight decided by a switch, scene after it, results); fights by hand are still to be tried.
- **Music distortion** (`0001-music-distortion.patch`): the port added the music's left and right channels at full level and
  cut off what went over the limit, up to 3.4% of a stretch of BT2's song 1. It now mixes at half level and restores the volume at
  the output. This affects BT3's own music too, and the newest upstream code (checked 2026-12-22) still has it, so it is worth
  reporting to z3xox.
- **Version of the port:** 0.1.39.6 since 2026-12-23 (0.1.38 before). It brings the port's own fixes for stutters in fights, so there is
  no patch for that here. The port can now update itself, but only its own releases: our builds count as development builds and are
  never offered an update, which would replace the merged game with the plain port.
- **BT2's screens on a wide picture:** each part sits where BT2 has it on its 4:3 screen, at its true shape, on the side it belongs to (`Port_MenuMovie` and `bt2_part` in `gs_marker.c`, screens 60 to 70); messages are laid out again to the width of their band. With 4:3 they are as on the disc.
- **Tower scores:** the best points of a course and level are saved after every won battle (`saves/bt2_progress.bin`), so a run lost later still counts.
- **Pictures loaded again and again** (part of `0002-bt2-story.patch`): the port recognises a texture by the memory pages it lies in, and
  the subtitle font shares its first page with palettes that change in nearly every frame. Each time it was loaded as a new texture, up
  to 9 GB of graphics memory in one chapter, and the game crashed. The part of the page before a texture no longer counts.

## Risks

| Risk | Checked by |
| --- | --- |
| BT2 cutscenes may depend on its map engine | Step 3 |
| Story fights tuned for BT2 may be too easy or hard in BT3 | Step 5 |
| BT2's menu may not load in BT3's menu system | Step 7's short test |
| Online: a change to BT3's own fights would put players out of step | BT2's changes only apply in BT2's battles |
| HD textures: packs are made per game, so BT2 content needs a BT2 pack | Step 9 |
