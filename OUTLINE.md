# Ultimate Budokai Tenkaichi: project outline

One game with BT3's combat, BT2's story, and the modes, music, fighters and stages of both, behind one main menu.

This file holds the decisions, how things work, and what is left. How to build and play is in the [README](README.md).

**Overview**

1. [Status](#status)
2. [Decisions](#decisions)
3. [How it fits together](#how-it-fits-together)

**How each part works**

4. [BT2's story](#bt2s-story)
5. [Voices, mouths and subtitles](#voices-mouths-and-subtitles)
6. [The eight voiced events](#the-eight-voiced-events)
7. [Gohan vs Cell](#gohan-vs-cell)
8. [Smooth motion in scenes](#smooth-motion-in-scenes)
9. [Menus and saves](#menus-and-saves)
10. [BT2's tower](#bt2s-tower)

**Reference**

11. [What the discs hold](#what-the-discs-hold)
12. [Changes to the port](#changes-to-the-port)
13. [The download](#the-download)
14. [Testing](#testing)
15. [Risks](#risks)

## Status

**Version 1.0** was released on 2026-12-26.

| Part | State |
| --- | --- |
| BT3 port, with its data from the user's disc | Done |
| The download and its setup window for both discs | Done |
| BT2's 36 songs | Done |
| BT2's 200 story chapters | Done. [Tested in 1.0](#what-was-tested-in-10) from the opening scene to the result screen |
| BT2's own places in its scenes | Done, 22 maps |
| BT2's eight voiced events | Done, compared with the running BT2 |
| BT2's story menu and tower | Done |
| Fast loading | Done |
| Online play | Works |
| Smooth motion at 60 fps | Checked in the eight voiced events only |

**Still to do**

- Play the story's fights by hand, and try the download on other computers.
- Add BT2's 41 optional town fights.
- Give BT2's opponents their Z-items.
- See whether any scene misses commands 4005, 4006 and 4008, which load a picture, a window's and a sprite's textures. They are skipped.
- Check smooth motion and HD textures with the rest of BT2's content.
- See whether BT2 has other modes worth adding.

## Decisions

These are the user's decisions.

**The game**

| Topic | Decision |
| --- | --- |
| Engine | A single one, no switching between two programs |
| Loading | Almost instant |
| First version includes | Online play, 60 fps and HD textures |
| Main menu | BT3's, with one entry each for BT2's story and BT2's tower |
| Fighters in both games | BT3's version and costumes |
| Stages in both games | BT3's version in fights, BT2's own in its scenes |
| Release | A `.zip` with the compiled program and no game files; the setup takes those from both discs. Not signed |
| RecompLauncher | Not submitted there, because this is a mod of another decompilation project |

**The stories**

| Topic | Decision |
| --- | --- |
| BT2's story | Kept without the map. Every chapter is open from the start, in any order |
| BT3's own story | Kept as its own entry, with its normal unlocking |
| Costumes | The BT3 costume that matches the outfit in BT2's scene |
| Events during fights | Work as in BT3 |
| Rewards | Money only, at most 9999 a chapter, because the result screen has four digits |
| Items | No BT2 items or Dragon Balls. Z-items come from BT3's modes and shop |
| Town fights | Kept as a separate list of extra battles |
| The Story of Trunks | BT3's Future Gohan plays Gohan, as a Super Saiyan wherever BT2 shows him as one |
| Gohan vs Cell | Closer to the anime than BT2, on purpose. See [its section](#gohan-vs-cell) |

## How it fits together

| Piece | What it does |
| --- | --- |
| [Tenkaichi3Decomp](https://github.com/z3xox/Tenkaichi3Decomp) | The base: the BT3 port by z3xox and contributors. We only extend it, and its credits and licences stay |
| The setup window (`port/setup`) | The port's own, with a second disc. It unpacks BT3, then runs the converter on BT2 |
| The converter (`tools/`) | Turns the user's BT2 disc into files the port can load, without the map's commands |
| The story module (`bt2_story.c`) | Runs BT2's scene files with BT3's fighters, camera, text and fades |
| [BT2-Recomp](https://github.com/oric212/BT2-Recomp) | The reference for how BT2 behaves. It is not linked in |

**Why BT2's scene files run as they are:** both games' story scripts use the same container (`GSCF`), and BT3's script machine
(`src/sys/gsc.c`) takes any table of commands. The module is such a table. BT2's scenes use about 40 commands; command 1010 holds a
fight's rules, teams and rewards.

**File numbers:** an added file has the number 100000 + BT2's own. The menus start at 160000.

**Game data** stays in ignored local folders and is never committed.

**Online play** is BT3's own. BT2's story and tower are single player, and their changes to the fight code only apply in their own
battles. Linked copies on one PC stayed in sync, with delay and lost packets, also against the plain port 0.1.39.6.

## BT2's story

Choose an episode → cutscene → fight → scene after it → results → next chapter.

There are 25 episodes with 200 playable chapters. The world map, the towns, the shop and the chases are left out.

### The fights

| From BT2 | From BT3 |
| --- | --- |
| The opponents and their order, 1 to 5 per fight | Combat |
| Computer level, time limit and win rule | Models and costumes |
| The scenes | Stages |

- A BT3 story fight never stands in for a BT2 one, even where both games tell the same moment.
- When a fighter is beaten, the next one of the team comes in by itself, on both sides.
- Some chapters go on after a lost fight, as in BT2. In chapter 49 nobody can change with a team member.
- The game level (1 to 3) changes the opponents' computer level, more gently than in BT2.

### Who stands in a scene

- Up to ten characters, all plain models (`bt2_cast.c`) that leave when the fight starts.
- The two real fighters are hidden until then, because fight rules would push them off their places.
- Whoever the scene does not place stands on their numbered spot of BT2's stage file.
- Eight characters exist only in BT2's scenes. `tools/cast.py` puts their files in the order BT3 expects.

### Where a scene plays

- On **BT2's own map**, 22 of them, converted by `tools/stage.py` into files 159970 and up. The cameras and places are made for it.
  On BT3's stage of the same name, Goku met Vegeta inside a rock and Kame House was missing.
- BT2 has five cities, five kinds of Namek and King Kai's planet, where BT3 has one city, one Namek and no such planet.
- The fight that follows is a battle of its own, on BT3's stage. The scene fades out before it, as in BT2.
- The wall at the edge of a stage is not drawn in scenes.

### What a scene can change on a character

Read from BT2's own code: a halo (8009), no shadow (8006), damaged clothes (8008), a turn (8005), a place relative to somebody else
(8004), and a cry (16002).

### Pace

- Scenes play by themselves. A button still skips.
- A voiced line moves on half a second after the voice, a silent one after the time it takes to read.
- A line waits until the camera has stopped. Camera moves that go on long after the voice run faster.
- Skipping a scene still places everybody, so nobody is left standing inside somebody else.

### Effects, music and loading

- Auras, vanishing and the transformation flash have the same numbers in both games (commands 10009 and 10010).
- A Super Saiyan 2 or 3 has his lightning in every scene, as in BT2.
- Scenes, fights and the tower play the songs BT2 names for them.
- The loading screen only shows after 0.4 seconds. Online play and recorded input keep the original pace.
- The files a chapter uses are noted in `gamedata/preload` when it is first played. After that they are read into memory while the
  cursor is on the chapter.

## Voices, mouths and subtitles

**Voices**

- They follow the game's voice option. **BT2 story voices** on the F1 audio page sets English or Japanese for BT2's scenes alone.
- Silent narrator lines are silent in BT2 too: their voice files are empty in both languages.

**Mouths**

- How far a mouth opens comes from the loudness of the voice at that moment. Each opening lasts at least a tenth of a second, or the
  face flickers.
- Whose mouth moves is the **last** value of each line in BT2's scene files. The third value is somebody else in about a quarter of
  the voiced lines.
- Lines with mouth type 4 hold the mouth open, as in BT2.

**Subtitles**

- Words that BT2 broke at a line's end are joined, and the lines of a subtitle are about equally long.
- BT2's own spelling mistakes are left as they are.

## The eight voiced events

Eight chapters have a voiced, animated event after a won fight. The menu counts an episode's chapters from 00.

| File | Event | Episode | Chapter | Plays |
| --- | --- | --- | --- | --- |
| 654 | Goku against Vegeta | 1 | 13, Ultimate Decisive Battle | After the closing scene |
| 655 | Turles | 2 | 02, Z Fighters Vs. Turles! | After the closing scene |
| 656 | Bardock against Frieza | 4 | 02, Inherited Soul | Before the closing scene |
| 657 | Krillin's end | 5 | 17, Defeat Frieza! | After the closing scene |
| 658 | Vegeta against the androids | 10 | 06, Androids Awaken | After the closing scene |
| 659 | Gohan against Cell | 10 | 23, Final Battle | Before the closing scene |
| 661 | The Spirit Bomb against Buu | 15 | 20, Conclusion | Before the closing scene |
| 662 | The fusion | 21 | 03, Another Super Saiyan 4 | After the closing scene |

**From BT2:** the stage (`tools/stage.py`), characters, animations, camera moves, white fades, cries and faces.
**From BT3:** the stage's fog and light, and the attacks.

### Effects

A shot calls effects by number, and auras with `e` / `E`:

| Number | 1 | 3 | 5 | 7 | 8 | -1, -2 |
| --- | --- | --- | --- | --- | --- | --- |
| **Effect** | Lightning | Fusion light | Landing dust | Focus lines | Dust puff | Attacks |

### Attacks

BT2's attack files have another format, so the events use BT3's nearest attacks. They are alike, not the same. The table `kAttack` in
`bt2_story.c` sets them up:

| Column | Meaning |
| --- | --- |
| `start`, `stay` | When the attack's light begins and ends, where the animation's own mark is late |
| `skip` | Pieces of light that BT2's attack does not have |

The module draws the dust of the Spirit Bomb (661) and the smoke of Krillin's end (657) itself.

### Sounds

- Blows, steps and shots sound at marks in BT2's animations.
- Most are in the fight's sound bank (mask 4 of `battle_load.c`), under BT2's own numbers. Steps on the ground are in the stage's
  bank (mask 8).
- Mask 1, the menu's bank, has only nine sounds and drops any other request without a word. A log of requests therefore proves
  nothing.

### Eyes, subtitles and smooth motion

- Some models have a glance where others have shut eyes, so they never blink. `tools/eyes.py` makes small glances for them.
- A subtitle follows its voice's position, so the two stay together when the game runs slower.
- No in-between picture is made across a camera cut or a very fast camera turn. See [Smooth motion in scenes](#smooth-motion-in-scenes).
- The light of these events is not moved in the in-between pictures (`Port_Bt2Light`), or slices of the beams go missing.

## Gohan vs Cell

Event 659. This is the one scene that is **changed on purpose**: its beam struggle is closer to the anime than BT2's. Side-by-side
pictures are in the [README](README.md#gohan-vs-cell).

**Kept from BT2:** the order of the shots, the animations, the voices and their timing.
**Changed:** the beams, the light, the sky, the dust, the blur, most sounds, and how far apart the two sides stand.

### Shot by shot

The talk before the beams has no number. The numbers are those of `sCut` in the code.

| Shot | What is seen |
| --- | --- |
| Before | Goku and Gohan talk. Cell already charges up in a golden aura with lightning; Gohan has only a rare bolt |
| 1 to 3 | Gohan raises his aura and says "KAMEHAME...". The ball appears once his hand is back at his hip, and grows with long rays |
| 4 | Both from afar, each with a ball of light |
| 5 | Cell gathers his Kamehameha: a white-hot ball with thin rays. "Take this!", and he fires. The sky turns from orange to dark blue |
| 6 | Gohan thrusts his hand forward and fires |
| 7 | Out of white light: Goku and Gohan together, behind a wide beam with torn edges |
| 8 | The beams meet in the dome, seen from above |
| 9, 10 | Gohan up close, then Cell |
| 11 | The dome from the side, behind Cell |
| 12 | Goku and Gohan again, while Goku talks to him |
| 13 | Cell up close. Vegeta's yellow blast bursts on his back, and he looks round |
| 14 | Vegeta, who threw it |
| 15 | A short white flash, then "NOW!" |
| 16 | Gohan's last push: his beam grows until it fills the left of the picture |
| 17, 18 | Blue-white light swallows Cell. He stays whole for most of shot 18, then melts into the light, which turns white |

### What is different from BT2

| | BT2 | This version |
| --- | --- | --- |
| **Beams** | Mostly white, with thin blue trails | Wide, white inside and blue outside. Cell's is BT3's Solar Kamehameha, Gohan's the Father-Son Kamehameha |
| **Goku and Gohan together** | A burst of light hides most of both | Both stay readable. The beam's edge is torn into white, light blue and deep blue tips (shots 7 and 12) |
| **Light at the hands** | A messy, cross-shaped flare | The same flare, from BT2's own pictures |
| **Where they meet** | A white burst and a turning disc | A dome, white to deep blue, with long blue arcs and now and then a thin bolt |
| **Sky** | Stays orange | Dark blue from Cell's shot on, with the beams' light on the ground and the fighters |
| **Gathering** | A blue ball | BT3's charge: a white-hot ball, rays, and light on hands and body |
| **Lightning** | Around the auras | BT3's Super Saiyan 2 bolts. Gohan's grow in number until his last push. Cell has his from the start, with smaller, timed ones in his close-ups, and none once he is hit |
| **Vegeta's blast** | Not shown: Cell only jerks | Flies in and bursts on Cell's back |
| **Dust** | Drifts through the shots | At the sides of the picture, behind whoever charges, and blown away as each one fires |
| **Blur** | In several shots | Slight while they gather, soft at the edges during the struggle, strong in the last push. None on Vegeta |
| **Distance** | As in the animations | Each side stands 30 units further out up to shot 12, and the camera follows |
| **Cell's end** | White and golden light | Blue-white light, with his own colors showing through |

Also left out: the second Goku of BT3's Father-Son Kamehameha, the lines that fighters shout during attacks, and BT2's wordless
mouth movements on Gohan. His mouth moves only with his voice, or is held open for a shout.

### Sounds

| Moment | Sound |
| --- | --- |
| Cell charges up | 0x15, then 0x16 as a quiet loop, quieter still while he is out of the picture |
| Gathering a Kamehameha | 0x2E, then 0x3F, from when the ball appears. Cell's are a little quieter |
| Firing | 0x0F and 0x2F |
| The struggle | BT2's rumble and burst (files 2080 and 2081). BT3's struggle of beams (0x8D30) where the dome is seen |
| Vegeta's blast | 0x0F, then the explosion 0x11 |
| Cell is hit | 0x8D31 |

### Where it is in the code

The scene's logic is in `bt2_story.c`, the drawing (`Bt2Clash_…`) in `eft_n.c`.

| To change | Look at |
| --- | --- |
| Size of the beams in each shot | `kBeams`, `Bt2Story_SizeOf` |
| Which pieces of the attacks are shown, and how large | `kAttack`, `kPieces`, `Bt2Story_PartSize` |
| Torn edge | `Bt2Clash_Skirt`, `Bt2Clash_Swell`, `clash_torn` |
| Light at the hands | `Bt2Clash_Flare`, `Bt2Clash_Burst`, `Bt2Clash_Veil` |
| Dome | `Bt2Clash_Dome`, `Bt2Clash_Arcs`, `clash_hue` |
| Sky, and light on the fighters | `Bt2Story_BackLight`, `Bt2Story_ObjLight`, `Bt2Clash_BodyLight` |
| Charging and gathering | `Bt2Clash_Power`, `orbs`, `draw_charge`, `cell_ball`, `Bt2Clash_Core`, `Bt2Story_SoftRays` |
| Lightning | `Bt2Story_BoltPace`, `Bt2Story_BoltSize` |
| Dust | `side_haze`, `charge_dust`, `blown_dust`, `Bt2Story_DustAt` |
| Blur | `push_blur` |
| White beginnings of shots 7 and 15 | `Bt2Story_DrawOpening` |
| Vegeta's blast | `blast_time`, `draw_blast` |
| Cell's end | `Bt2Clash_Swallow`, `Bt2Clash_Wisps`, `Bt2Story_Tint` |
| Distance and camera | `spread_out`, `Bt2Story_Camera` |
| Sounds | `kamehameha_sounds`, `charge_sounds`, `struggle_sounds` |

### Traps to know before changing it

**Light and hands**

- The game places its light before it works out the poses, so light on a hand comes one picture late. `hand_ahead` and `poses_ahead`
  work out the joints first. Do not add the hand's movement on top of that.
- BT2's arms tremble. `Bt2Story_Steady` averages the hands over three pictures, and `Bt2Story_Calm` keeps the glows even. Without
  them the light flickers.
- Cell's ball lies a little in front of his palms, or his fingers cut it into pieces.
- Light on the fighters is added before their outlines are drawn. Only then can the sky and the ground be left out of it.
- A strong glow behind Goku and Gohan looks like a halo around their heads.

**Beams and dome**

- In shots 8 and 11 a beam's light is drawn in one layer (`Bt2Clash_Layer`). Sorted by distance, it would lie partly over and partly
  under the dome.
- In shot 11 the uneven ground would cut pieces off the beam, so past Cell's palm it is drawn over the ground
  (`Bt2Story_LightFrontAt`).
- All of a layer of the torn edge is drawn out by one measure, or it folds over itself.
- The dome is BT3's Spirit Bomb inside our own light. It has its own copy of Goku's file (`sBomb`), because Gohan's attack uses the
  slot.

**Blur**

- The first blurred picture after a pause shows a dark grey square. The blur therefore runs, too faint to see, from the scene's
  beginning. Test this from the scene's real start, not with `BT2_SHOT_FROM`.

**Memory and speed**

- The dome's light does not fit in the game's 1 MB display list. While a BT2 story runs there are two of 4 MB (`Dma_StoryBuffers`).
- BT2's flare pictures come from its file 2143 (`tools/story.py`, `load_flare`). Without that file, older streaks are drawn.
- Sines come from a table (`clash_sin`), and test switches are looked up once (`TEST_SWITCH`). Otherwise the scene lags.

**Tried and dropped at the user's request:** wavy beam edges, thick straight rays from the palms, strands wound around the beam, a blue
skin over it, a smooth round front, separate light on Goku's upper hand, and Cell crumbling to pieces.

## Smooth motion in scenes

In-between pictures pair each piece of a picture with the same piece of the one before (`gs_draw.c`). Wrong pairs were the cause of
flickering clothes, shadows and faces:

- Every part, shadow and fade carries a mark of whose it is (`Port_GsMarker`, 0x101 and up). Only parts of the same character pair.
- A shine layer pairs with a shine layer first, or a face goes dark for one picture.
- Auras in scenes only move with the camera (`Port_Bt2Stand`), because their depth is given in whole numbers.
- After a jump to another place or pose, an aura's flames start afresh (`EftAura_Jumped`), or they bend across the picture.
- Voiced events: every new shot, and every jump of the camera within one, calls `Port_Bt2Cut`, or one picture mixes two shots.

What is left in a frame-by-frame check is camera shake and fast movement, which BT2 has too.

## Menus and saves

### BT2's story menu

- It is `DATA/ZS2US_1.AFS` file 1363, with three screens. `tools/menus.py` prepares it, the tower's menus, Goku's voice lines and the
  two main menu icons.
- Goku asks for the game level and says one line once it is chosen, as in BT2.
- Episode 24 has no fights on the disc and is left out, as in BT2.

### How BT2's screens look

- **Widescreen:** each part keeps its shape and sits on the side it belongs to (`Port_MenuMovie`, and `bt2_part` in `gs_marker.c`).
  With 4:3, the screens are as on the disc.
- **Sharp pictures:** BT2's menu pictures are enlarged four times with sharp edges, unless a texture pack replaces them
  (`art_sharp.c`). BT3's own art is left alone. `BT3_SHARP_ART=0` turns it off.

### Saves

- Cleared chapters and tower courses are kept in `bt2_progress.bin` in the saves folder. Money goes into BT3's save.
- Both are written after each won chapter. The tower's best points are saved after every won battle.

## BT2's tower

Ultimate Battle Z has its own main menu entry and BT2's own menus.

### A run

1. **Course select** (`bt2_menu.c`), with BT2's rules for opening courses and hiding opponents.
2. **Character select,** with BT2's list of fighters and forms.
3. **The battles,** with BT2's order, opponents and computer levels, between BT2's own match and points screens.
4. **The end screen,** with time, record and newly opened courses. The points become money once the course is cleared.

### Rules

- A tag match has two fighters on each side. Every other rule gives the player one.
- A survival course is a single battle against five opponents. The last rule is one against two.
- Stage, music and hidden opponents follow BT2's tables.

### On the disc

- 15 courses with 108 fights, in `DATA/ZS2US_1.AFS` file 1369: 7 packed screens (`tools/bpe.py`). Screen 4 has the courses (part
  20), the fights (35) and the items (36, 37).
- The menu movies are an older version of BT3's format. `tools/movie.py` converts them.

### Checked

- All 84 battles match BT2's rosters.
- Played by the test switch: a normal course, tag, one against two, survival (won and lost), and a hidden opponent.
- **Not known:** whether BT2 carries health between the battles of a normal course. Each starts full here.

## What the discs hold

| Content | Result of the comparison |
| --- | --- |
| Stages | Each of BT2's 16 is on the BT3 disc, under the same number |
| Fighters | Each of BT2's 130 has a BT3 counterpart |
| Songs | None of BT2's 36 is on the BT3 disc |
| Scene-only characters | Eight, among them King Kai and Babidi, have no BT3 model. They appear in 17 chapters |

So BT2's songs, its story, these eight characters and the maps of its scenes are added.

**The least certain matches:** stage 0 (the Wasteland in both games), stage 14 (BT3's Glacier, going by a cut-off file name), and Arale,
whose data is almost all new.

## Changes to the port

They are in `patches/`, on top of release 0.1.39.6 of Tenkaichi3Decomp (commit 48d66c1). `build.py` fetches that version, applies them
and builds the game. Our builds count as development builds, so the port never offers to replace them with its own release.

### `0001-music-distortion.patch`

The port added the music's left and right channels at full level and cut off what went over the limit. It now mixes at half level and
restores the volume at the output.

This is offered to the port as [pull request 312](https://github.com/z3xox/Tenkaichi3Decomp/pull/312). Once it is in a release we move
to, drop that part and keep only `Port_AdxPosition`, which moves the mouths.

### `0002-bt2-story.patch`

The story module, BT2's story menu and the tower. It also fixes a crash: the subtitle font was loaded as a new texture in nearly every
frame, which took up to 9 GB of graphics memory in one chapter. It shares a memory page with palettes that keep changing, and that
part of the page no longer counts.

### `0003-setup.patch`

The port's setup window with a field for each disc, BT2's step, and our own repository as the address for updates.

## The download

`python build.py --release <version>` puts it into `dist/`. It holds the program, the setup, the converters of `tools/` and a small
Python that runs them, so players install nothing else.

| Topic | How it works |
| --- | --- |
| **Setup** | `Ultimate-Budokai-Tenkaichi-Setup.exe` checks both discs, unpacks BT3, converts BT2, and ends with a test fight. Finished steps are not done again. `--install <BT3 .iso> <BT2 .iso>` runs it without the window |
| **Started too early** | The game opens the setup when its data is missing |
| **New versions** | Unpacked over the old folder. `gamedata/.bt2` holds a checksum of the converters: when they change, the setup makes BT2's part again and needs the BT2 disc |
| **Making a release** | A tag `v*` makes GitHub build the `.zip` into a draft release (`.github/workflows/release.yml`). Install and test that file, then publish it |
| **Updating by itself** | Off. It needs a signing key of our own |

**Trap:** the local build keeps compiled pieces of source files that were deleted (`engine/port/build_release`) and links them in. GitHub
builds from a clean copy, so test its file and not only the local one.

## Testing

### What was tested in 1.0

On GitHub's build of 1.0, on one computer:

| What | Result |
| --- | --- |
| Setup from both discs | Works. BT2's converted files are the same as those made with a normal Python |
| All 200 chapters | Each reaches its result screen, without a crash. A test switch won the fights and the lines were sped up |
| BT3's versus | Full fights from its menus, won and lost |
| BT3's Dragon History | The first battle, lost. A won one is not tested |

The file was then rebuilt with the setup's new name. On that one: the setup, 13 chapters with all eight events, and both BT3 fights.

Checked only on a local build of the same source: lost chapters, starting from the story menu, the tower, and the eight voiced events
at full length.

**Trap:** a copy of the game takes up to 1.5 GB of graphics memory. With too many at once the card runs full, and they crash in SDL or the
graphics driver.

### Switches

Environment variables for tests:

**Any story scene**

| Variable | What it does |
| --- | --- |
| `BT2_STORY=<file>` | Starts that scene at once, for example 659 for Gohan vs Cell |
| `BT2_STORY_LOG=1` | Writes what the story module does, with times |
| `BT2_STORY_TEST=win` or `lose` | Decides the fight ten seconds in |
| `BT2_STORY_FAST=1` | Shows each line for 40 frames, whatever its voice |
| `BT2_STORY_SKIP=<frames>` | Presses START that long into every scene |
| `BT2_STORY_AGAIN=<times>` | Plays the scene again that often in the same session |
| `BT3_SE_DUMP=<file>` | Writes the sound effects that are really mixed |

**Voiced events and Gohan vs Cell**

| Variable | What it does |
| --- | --- |
| `BT2_SHOT_FROM=<shot>` | Begins an event at that shot of its file; 4 is where Gohan vs Cell's beams start. The lines still begin with the first one |
| `BT2_BEAMS=<key>@<a>,<b>,<c>;...` | Tries other sizes and strengths in Gohan vs Cell without a build |
| `BT2_SKIP4=<mask>`, `BT2_SKIP5=<mask>` | Leaves out other pieces of Cell's and Gohan's charge |

## Risks

**Open**

- Fights tuned for BT2 may be too easy or too hard with BT3's combat. This needs playing by hand.
- HD texture packs are made per game, so BT2's content needs a BT2 pack.
- Gohan vs Cell crashed once in testing (2026-12-25), after shot 8: the display list pointed to address 0. The cause was not found, and
  it has not been seen again. The program now reads zeros there and says so in its log.

**Settled**

- BT2's cutscenes do not need its map engine: all 200 chapters run without it.
- BT2's menus load in BT3's menu system once their movies are converted.
- Online players stay in step, because BT2's changes only apply in BT2's battles.
