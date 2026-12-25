# Ultimate Budokai Tenkaichi: project outline

One game with BT3's combat, BT2's story, and the modes, music, fighters and stages of both, behind one main menu.

Started 2026-12-22. This file holds the decisions, how things work, and what is left. How to build and play is in the
[README](README.md).

**Contents**

1. [Decisions](#decisions)
2. [How it fits together](#how-it-fits-together)
3. [Progress](#progress)
4. [What the discs hold](#what-the-discs-hold)
5. [BT2's story](#bt2s-story)
6. [Voices, mouths and subtitles](#voices-mouths-and-subtitles)
7. [The eight voiced events](#the-eight-voiced-events)
8. [Gohan vs Cell](#gohan-vs-cell)
9. [Menus and saves](#menus-and-saves)
10. [BT2's tower](#bt2s-tower)
11. [Changes to the port](#changes-to-the-port)
12. [Testing](#testing)
13. [Risks](#risks)

## Decisions

These are the user's decisions.

| Topic | Decision |
| --- | --- |
| Engine | A single engine, no switching between two programs |
| Loading | Almost instant |
| First version includes | Online play, 60 fps and HD textures |
| Main menu | Only BT2's story menu and its tower come over, each with its own entry. Everything else keeps BT3's menus |
| BT2's story | Kept, without the map sections. Every part is open from the start, in any order |
| BT3's own story | Kept, as its own main menu entry, with its normal unlocking |
| Fights and duplicate fighters | BT3's version, with BT3's costumes. BT2's costumes are left out |
| Costumes in the story | The BT3 costume that matches the outfit BT2's scene asks for |
| Gohan in The Story of Trunks | BT3's Future Gohan in its scenes and fights, a Super Saiyan wherever BT2 has him as one |
| Events during story fights | Work as in BT3 |
| Rewards | BT2's story pays money only, at most 9999 a chapter (21 chapters pay up to 21000 in BT2, and the result screen has four digits): no BT2 items, no Z-items, no Dragon Balls. Z-items come from BT3's modes and shop |
| BT2's 41 optional town fights | Kept as a separate list of extra battles |
| Stages | The same stage in both games: BT3's version. Otherwise both are kept |
| Gohan vs Cell | Closer to the anime than BT2, on purpose. See [its section](#gohan-vs-cell) |
| Release | The code is public. There is no ready-made download |

## How it fits together

**The base** is [Tenkaichi3Decomp](https://github.com/z3xox/Tenkaichi3Decomp), the native BT3 port by z3xox and its
contributors. It has the combat, readable source, and support for added stages, songs and menu entries. This project only
extends it; their credits, licences and notices stay in place.

**BT2's content** comes from the user's own disc image. A converter turns it into files the port can load. It keeps the story's
cutscenes, fight setup, rules and rewards, and drops the commands of the map.

**A story module**, written for this project, runs BT2's scene files as they are on the disc:

- Both games' story scripts use the same container (`GSCF`), and BT3's script machine (`src/sys/gsc.c`) takes any table of
  commands. The module is a table of BT2's commands, carried out with BT3's fighters, camera, text and fades.
- The 400 cutscene files use about 40 commands. Text files have the same layout in both games.
- Command 1010 holds a fight's rules, teams and rewards.

**[BT2-Recomp](https://github.com/oric212/BT2-Recomp)** is the reference for how BT2 behaves. It is not linked in.

**File numbers:** an added file has the number 100000 + BT2's own. The menus start at 160000, past the last of them.

**Game data** stays in ignored local folders and is never committed.

## Progress

| Part | State |
| --- | --- |
| BT3 port, built from the user's disc | Done |
| Comparison of the two discs | Done, see [below](#what-the-discs-hold) |
| BT2's 36 songs | Done (`tools/songs.py`) |
| BT2's 200 story parts | Done. A hidden test run has won and lost all of them |
| BT2's eight voiced events | Done, compared with the running BT2 |
| BT2's story menu and tower | Done |
| Fast loading | Done |
| Online play | Works, see below |
| Smooth motion at 60 fps | Checked in the eight voiced events, not in every chapter |

**Still to do**

- Play the story's fights by hand.
- Add the 41 extra battles.
- Compare the modes of the two games, to see whether BT2 has others worth adding.
- Check smooth motion and HD textures with the rest of BT2's content.
- Give BT2's opponents their Z-items.
- Carry out commands 4005, 4006 and 4008 of BT2's scenes.

**Online play** is BT3's own. BT2's story and tower are single player, and their changes to the fight code only apply in their
own battles. Linked copies on one PC stayed in sync, with added delay and lost packets, also against the plain port 0.1.39.6.
BT2's files do not change the port's gameplay fingerprint.

## What the discs hold

Compared 2026-12-22.

| Content | Result |
| --- | --- |
| Stages | Each of BT2's 16 is on the BT3 disc under the same number, by model data |
| Fighters | Each of BT2's 130 has a BT3 counterpart, by model and animation data |
| Songs | None of BT2's 36 is on the BT3 disc |
| Scene-only characters | Eight (King Kai, Babidi and others, in 17 chapters) have no BT3 model |

So BT2's songs, its story and its eight scene-only characters are added. No stage or fighter needs converting.

**The least certain matches**

- Stage 0 is the Wasteland in both games.
- Stage 14 is an ice stage (BT3's Glacier), going by BT2's cut-off file name.
- Arale (BT3's 156) has almost all new data.
- BT2's fighter slots 130 to 139 are empty.

## BT2's story

Choose an episode → cutscene → fight → scene after it → results → next part.

There are 25 episodes with 200 playable parts, in 621 scene files. The world map, the 73 towns, BT2's shop and the chases are
left out, and the towns' Dragon Balls and items with them.

### The fights

- **BT2's fights stay BT2's fights.** Each part has exactly BT2's fighters, scenes and rules. It never reuses a BT3 story fight,
  even where both games tell the same moment: BT2's Piccolo against Raditz has no Goku in it.
- **What is BT2's:** the opponents and their order (1 to 5 per fight), computer level, time limit, win rule and scenes.
- **What is BT3's:** combat, models and stages. All 200 fights' opponents have a match.
- **Teams:** when a fighter is beaten, the next one comes in by itself, on both sides. BT3's own story leaves that to its scripts,
  which BT2's fights do not have.
- **Lost fights:** some parts go on after a lost fight, as in BT2. The first one, Piccolo against Raditz, is such a part.
- **Game level** (1 to 3): moves the opponents' computer level, more gently than in BT2.

### Who stands in a scene

- Scenes show everybody BT2 shows, up to ten characters. All are plain models (`bt2_cast.c`) that leave when the fight starts.
- The two real fighters are hidden until then, because fight rules would push them off their places.
- Several characters may share one model (four Saibamen).
- Whoever the scene does not place stands on their numbered spot of BT2's stage file.
- Characters do not turn see-through near the camera, as fighters do in a fight.
- **Scene-only characters:** both games keep the same meshes and textures. Only the file header and the order of the sections
  differ, so `tools/cast.py` puts the files from the user's disc in order.

### Where BT3's stages differ

| Stage | Difference |
| --- | --- |
| Cell Games arena | 15 units higher |
| Tournament ring | 12 units higher |
| Time Chamber | Its open ground is 520 units further forward |

Scenes there move along, characters and camera both.

- Where a BT3 hill is higher than BT2's, whoever stands there and the camera looking at them are raised onto it.
- Characters standing in a dip that BT3 fills in are lifted out too.
- The camera aims again when a hidden character appears.

### Pace

- No button is needed, though BT2 waits for one. Pressing it still skips. BT3's own story needs none either: all 1256 of its
  spoken lines wait only for the voice.
- Voiced lines move on half a second after the voice, silent ones after the time it takes to read them.
- Many shots start at a character's feet and end on the face, so a line stays until the camera has stopped, plus half a second.
- Camera moves that go on long after a line run faster, so the line ends soon after the voice. What is left of a wait is a
  character's gesture in BT2's script.
- Skipping a scene still carries out its placing, showing and moving steps at once, so nobody is left standing inside somebody
  else.

### Effects

- **BT2 calls this game's own effects** with the same numbers: auras, vanishing and the transformation flash (commands 10009
  and 10010).
- A Super Saiyan 2 or 3 has his lightning in every scene, as in BT2.
- The ordinary scenes have no attacks in BT2 either.
- The sounds of the ordinary scenes' moves 27 and 29 come from BT2's program.

### Music and loading

- Scenes, fights and the tower play the songs BT2 names for them. Most parts use two or three.
- The jobs behind a loading screen run back to back, and the screen only shows after 0.4 seconds. Online play and recorded input
  keep the original pace.
- The files a chapter uses are noted in `gamedata/preload` when it is first played. After that, a thread of its own reads them
  into memory while the cursor is on the chapter.

## Voices, mouths and subtitles

### Voices

- The scenes and the story menu follow the game's own voice option, English by default. **BT2 story voices** on the settings
  window's audio page picks English or Japanese for them alone.
- **Silent narrator lines are silent in BT2 too.** Of 613 such lines, 559 have their own place among the voice files, and the
  file there is an empty stub in both languages. The other 54 have no voice number to look up. A sound recording of the running
  BT2 (episode 21, part 4) agrees: only the song plays until the first character speaks.

### Mouths

- The mouth's opening (closed or one of three) comes from the loudness stored in the voice file, at the place the voice is being
  heard. It is measured against the sound just before and after, so syllables show in a loud stretch too.
- Each opening is kept for a tenth of a second, as in BT3's own talk loop. Shorter ones look like a flicker of the face.
- Whose mouth moves is the **last** value of each line in BT2's scene files, in the events as well. The third value is somebody
  else in about a quarter of the voiced lines.
- BT2 itself plays a talk loop through the whole line. Its few lines with mouth type 4 hold the mouth open.
- In Gohan vs Cell, BT2's shots also start talk loops on Gohan without a word, and the one after Cell's end never stops. These are
  left out, so his mouth moves only with his voice. The shots that hold it open for a shout stay.
- The disc's own `LIPS` tracks fit none of the story lines tried.

### Subtitles

- The text is laid out again: words BT2 broke at a line's end are joined ("Z-fighters", "battlefield"), and the lines of one
  subtitle are about the same length.
- BT2's own spelling mistakes are left as they are.

## The eight voiced events

Eight chapters have a voiced, animated event. All come after a won fight. Command 1003 of the chapter's map script names the
file, and whether the event plays before the after-fight scene or behind it.

| File | Event | Episode | Chapter, as numbered in the menu | Plays |
| --- | --- | --- | --- | --- |
| 654 | Goku against Vegeta | 1 | 13, Ultimate Decisive Battle | Behind it |
| 655 | Turles | 2 | 02, Z Fighters Vs. Turles! | Behind it |
| 656 | Bardock against Frieza | 4 | 02, Inherited Soul | Before it |
| 657 | Krillin's end | 5 | 17, Defeat Frieza! | Behind it |
| 658 | Vegeta against the androids | 10 | 06, Androids Awaken | Behind it |
| 659 | Gohan against Cell | 10 | 23, Final Battle | Before it |
| 661 | The Spirit Bomb against Buu | 15 | 20, Conclusion | Before it |
| 662 | The fusion | 21 | 03, Another Super Saiyan 4 | Behind it |

The menu counts an episode's chapters from 00. Pictures and sounds of all eight were compared with the running BT2.

### What is BT2's

- The stage, converted from the disc by `tools/stage.py`. Its fog and light come from BT3's stage of the same place.
- The characters, animations, camera moves, white fades, cries, set eyes and faces.

### Eyes and subtitles

- The first eye picture of some models is a glance, not shut eyes: these characters never blink. `tools/eyes.py` adds small
  glances made from the model's own face, and the eyes glide to them. BT2 jumps to a much wider one.
- A subtitle follows its voice's own position, not a count of pictures, so it stays with the voice when the game runs slower.

### Effects

An event's shot calls effects by number, and auras with `e` / `E`:

| Number | Effect |
| --- | --- |
| 1 | Lightning |
| 3 | Fusion light |
| 5 | Landing dust |
| 7 | Focus lines |
| 8 | Dust puff |
| -1, -2 | Attacks |

### Attacks

- BT2's attack files have another format, so the events use this game's nearest attacks (`kAttack` in `bt2_story.c`). They are
  alike, not the same: Frieza's ball (656) is brighter than BT2's dark one.
- `start` and `stay` give an attack's light the scene's own times, where the animation's mark is late for it.
- `skip` leaves out pieces that BT2's attack does not have, such as a second glow round Bardock after the throw (656).
- An attack that waits at its target lasts to the end of the event, though the one who threw it is gone from the picture.
- The module draws the dust of the Spirit Bomb (661) and the smoke of Krillin's end (657) itself.

### Sounds

- Blows, steps and shots sound at marks in BT2's animations.
- They are in the fight's sound bank (mask 4 of `battle_load.c`), where BT2's numbers are the same recordings byte for byte. Steps
  on the ground are in the stage's bank (mask 8).
- Mask 1 is the menu's bank, with nine sounds. Anything else asked of it is dropped without a word, so a log of requests proves
  nothing.

### Smooth motion

- No in-between picture is made across a camera cut, or in a tick in which the camera whips round.
- The light of a voiced event is not moved in the in-between pictures (`Port_Bt2Light`). Paired or moved piece by piece, slices of
  the beams were missing in single pictures.

## Gohan vs Cell

Event 659, in chapter 23 of episode 10. This is the one scene that is **changed on purpose**: the final beam struggle is closer to
the anime than BT2's (asked for 2026-12-23 to 25). Side-by-side pictures are in the [README](README.md#gohan-vs-cell).

### What changed

| | BT2 | This version |
| --- | --- | --- |
| Beams | Mostly white, with thin blue trails | BT3's own attacks: Cell fires the Solar Kamehameha, Gohan the Father-Son Kamehameha. Wide and blue all the way, with BT2's own messy, cross-shaped flare at the palms. In the shots with Goku and Gohan together its edge is torn: white, light blue and deep blue tips drawn out the way it is fired |
| Goku and Gohan's shots | The first begins in white light, and a burst hides most of both | The same white beginning. A wide beam leaves to the left and fades softly into the ground below. As in BT2, the two are behind the light: its glow and rays fall over them. Goku's face stays readable and his hands are lost in the light, except in the "NOW!" shot, where nothing lies over them. That one begins with a short white flash, as in BT2, and its beam is as wide as in the others |
| Where they meet | A white burst and a turning disc of light | A dome of light in the beams' own colors, from white over cyan to deep blue, with ragged light behind it, long blue arcs around it and now and then a thin bolt of lightning. The beams run into it without a seam |
| Sky | Orange, as before the struggle | Darker, with the beams' light on the ground and the fighters |
| Distance | As in the animations | Gohan, with Goku behind him, and Cell each stand 30 units further out, and the camera follows |
| Charging up | An aura | A golden aura, a glow and slight dust behind them. Gohan's is a little weaker than Cell's |
| Gathering the Kamehameha | A blue ball | BT3's charge of the Father-Son and the Solar Kamehameha: a white-hot ball, long rays out of its middle and light on the hands and the body. Cell's has a small white-hot middle and thin rays, as BT2's has, and its rays are gone as he fires. Gohan's ball, its rays, its light and its sound begin once his hand is back at his hip, and not while his arm still swings. The scene does not get dark, as it does in BT3 |
| Lightning | Around the auras | BT3's own Super Saiyan 2 bolts, unchanged. Gohan has hardly any at first and more as the scene goes on, Cell has his from the start |
| Cell's "Take this!" | Blur, dust and light over his body | The same. The beam lights his head, arms and legs in white and violet, and his face stays clear. The sky is left alone |
| Vegeta's blast | Not shown: Cell only jerks and looks round | A yellow blast bursts on Cell's back, and then he looks round |
| Last push | White light over Gohan, with a zoom blur | A wide blue beam that gets fainter close to Gohan, so he stays visible, with the zoom blur |
| Dust and smoke | Drift through the shots | Only at the sides of the picture, from the first gathering on. Whoever fires blows some off the ground |
| Blur | In several shots | A soft one at the edges of the picture through the whole struggle, stronger as a beam is fired |
| Cell's end | White and golden light | Blue-white light that Cell is carried away in, with his own colors showing through it. He stays whole and clear for most of the shot and then melts softly into the light, which turns white for the next shot |

### What stayed

- The shots, animations, voices and their timing are BT2's. So is Vegeta's throw.
- The characters keep BT3's shading.
- Goku is only in the shots where BT2 shows him. The second Goku of BT3's Father-Son Kamehameha is left out, and so are the lines
  that fighters shout during their attacks.

### How it is drawn

The scene's logic is in `bt2_story.c`, the light in `eft_n.c`.

| Part | Where | Note |
| --- | --- | --- |
| Beams | `kAttack`, `kBeams`, `Bt2Story_SizeOf` | The attacks of characters 108 (Cell) and 16 (Gohan), slot 4, with a size for every shot. The mask in `kAttack` leaves out their own charge effects, which would cover the scene's |
| Light at the palms | `kPieces`, `Bt2Story_PartSize` | Sizes of single parts of those attacks. Cell's flare is small in the shots from afar, or it would cover him |
| Attack lines | `Bt2Story_NoVoice` | No fighter's own line is played in this scene |
| Dome | `Bt2Clash_Dome`, `clash_hue` | This game's Spirit Bomb inside white light that turns blue outwards. The bomb has its own copy of Goku's file (`sBomb`), because Gohan's attack is in the slot it used |
| No seam at the dome | `Bt2Clash_Layer`, `Bt2Clash_Body` | In shots 8 and 11 a beam's light is drawn in one layer. Sorted by distance, its triangles would lie partly over and partly under the dome |
| Ground and light, side view | `Bt2Story_LightFrontAt` | Shot 11: past Cell's palm the beam is drawn over the uneven ground, which would cut pieces off. Cell himself stays in front of it |
| Beam near Gohan | `Bt2Story_LightAt` | Makes the light weaker around him. The light of his charge also comes up here, over 20 frames |
| Sky and light | `Bt2Story_BackLight`, `Bt2Story_ObjLight` | Tint the backdrop in many small steps, so that no border shows on the ground, and light the fighters |
| Flare at the palms | `load_flare`, `Bt2Clash_Flare` | Drawn with six pictures out of BT2's own file for these beams (2143, command 4007, copied by `tools/story.py`): fans, shafts, needles, two crosses and a star, at uneven angles that change. Cell's lies mostly behind him, Goku and Gohan's before them. Without the file the older streaks are drawn |
| Torn edge of the beam | `Bt2Clash_Skirt`, `Bt2Clash_Swell` | Only in the shots with Goku and Gohan together, once for the lower and once for the upper half. The beam leaves the palm thick and opens a little. Three layers lie over each other (deep blue, light blue, white), each torn on its own (`clash_torn`), with tips drawn out along the beam. All of a layer is drawn out by one measure, or it folds over itself and shows flat patches |
| Lightning in Cell's close-ups | `Bt2Story_BoltPace`, `Bt2Story_BoltSize` | This game's own bolts, smaller, at set times after the cut and drawn over him. Inside his body they would not be seen. None while the last beam carries him away |
| Soft light at the palms | `Bt2Clash_Burst`, `Bt2Clash_Veil` | The soft white lies in front of what they hold into the beam. Behind Goku and Gohan there is little of it, or it looks like a halo around their heads |
| Light on the fighters | `body_light`, `Bt2Clash_BodyLight` | Added before the outlines are drawn, where each fighter's number is still in the picture's alpha: only there the sky and the ground can be left out of it. It is centred where the hand is seen, at the fighter's own distance, and worked out in the picture it is drawn in: a shot's first picture was dark without it |
| Cell's ball | `Bt2Clash_Core` | The white-hot middle |
| Cell's end | `Bt2Clash_Swallow`, `Bt2Clash_Wisps`, `Bt2Story_Tint`, `push_blur` | The light opens on him once he is far enough away to be seen whole. From frame 62 of the shot the light over him goes from blue to white, closes in and softens his outline, and he is gone by frame 108. The few wisps are BT2's soft light picture. His model is not changed |
| Beam past the camera | `past_camera`, `Bt2Clash_Cover`, `Bt2Clash_Skirt` | Shots 7 and 12: it passes the camera at the same side all the time, its lower edge is one long fade, and light runs through its blue without changing the outline |
| White beginning | `Bt2Story_DrawOpening` | Shot 7, drawn under the subtitles, and a flash of 9 frames in shot 15 |
| Dust | `side_haze`, `charge_dust`, `blown_dust`, `EftGndDust_Haze`, `Bt2Story_DustAt` | `Bt2Story_DustAt` fades all of it, and the stage's own smoke, towards the middle of the picture |
| Blur | `push_blur` | This game's own `StgBlur`, also a little while they gather. It runs from the scene's beginning to Cell's end, at a strength of 1 where none is wanted: the first picture after a pause is a dark grey square, as strong as the blur is. That was the black flash as Gohan starts to charge. It shows only when the scene is played from its real start, and not with `BT2_SHOT_FROM` |
| Charge-up | `Bt2Clash_Power` | A glow on top of this game's own charge effect in gold |
| Gathering | `draw_charge`, `cell_ball`, `Bt2Clash_Spill`, `Bt2Story_SoftRays`, `Bt2Story_BlueRays` | Cell's ball lies a little out of his palms towards the camera, or his fingers cut it. The rays are BT3's (piece 1 of the charge), put into the ball as they are drawn: placed earlier they follow a hand one picture late |
| Lightning | `Bt2Story_BoltPace`, `EftBolt_Spawn` | Only how many and how rare, for each of them and each part of the scene. The bolts themselves are the game's (asked for 2026-12-25) |
| Speed | `clash_sin`, `TEST_SWITCH` | Sine out of a table and the test switches looked up once: both are asked for with every point of light, and the scene lagged |
| When Gohan's ball begins | `orbs`, `orb_grown` | 40 frames into shot 2. It goes by the shots, not by the attack's age, which is not the same at every start |
| First picture of a shot | `poses_ahead`, `Bt2Cast_PoseAhead` | The game places its light before it works out the poses, so in a new shot it was still where the hands were in the shot before. The joints of that picture are worked out once before. The pose that is drawn is the same |
| Gohan's ball while he moves | `hand_ahead`, `Bt2Cast_PoseAhead` | The game places its light before it works out the poses, one picture late. Gohan's joints are worked out before that in every picture while he gathers and fires, so the ball and all its rays stay in his palm, also as he thrusts it forward and where his pose changes one picture before the camera does. Do not add the movement of the hand on top of it: the joints are already where they will be |
| Room for BT2's pictures | `flare_pictures` | They take 16 KB of the 4 MB of video memory. At its fullest the scene uses 82 of 128 places for pictures and 186 of 256 blocks for palettes |
| Room for the light | `Dma_StoryBuffers` | The dome's light does not fit in the game's display list of 1 MB, and what came after it was overwritten. While a BT2 story runs there are two of 4 MB |
| Distance | `spread_out` | `sSpread` is 30 until the shot of Vegeta's blast |

Cell charges up at the start of the scene. Gohan does when he gathers his Kamehameha.

Tried and dropped, at the user's request: a beam with wavy edges, thick straight rays from the palms, strokes and strands wound around the beam, a blue skin over it, a smooth round front, light of its own on Goku's upper hand, and Cell crumbling to pieces at the end.

### Sounds

BT2 has a rumble for the struggle. The rest is this game's own:

| Moment | Sound |
| --- | --- |
| Cell charges up | 0x15, then 0x16 as a loop, quietly, and quieter while Gohan is in the picture |
| Gathering a Kamehameha | 0x2E, then 0x3F. Gohan's begin with his ball; his line "KAMEHAME..." keeps BT2's timing |
| Firing it | 0x0F and 0x2F |
| Vegeta's blast | 0x0F, then the explosion 0x11 |
| The struggle | BT2's rumble (files 2080 and 2081) and this game's own struggle of beams (0x8D30, its end 0x8D31) |

### Keeping the light steady

With the fight's own random puffs, the light flickered in the still shots. Three things prevent it:

- The glows send out the same light in every frame (`Bt2Story_Calm`).
- The places of the hands are averaged over three pictures (`Bt2Story_Steady`).
- The smooth motion rules of [all voiced events](#smooth-motion).

## Menus and saves

### BT2's story menu

- Its own main menu entry opens it. It is `DATA/ZS2US_1.AFS` file 1363, with three screens.
- `tools/menus.py` prepares both of BT2's menus, the guide's voice lines and the two modes' BT2 icons for the main menu, all from
  the user's disc.
- Goku asks for the game level and says one line once it is chosen, the same for all three, as in BT2's own menu program.
- Episode 24 has no fights on the disc and is left out, as in BT2.

### How BT2's screens look

- **Widescreen:** each part sits where BT2 has it on its 4:3 screen, at its true shape, on the side it belongs to
  (`Port_MenuMovie`, and `bt2_part` in `gs_marker.c`, screens 60 to 70). Messages are laid out again to the width of their band.
  With 4:3, the screens are as on the disc.
- **Sharp pictures:** BT2's menu pictures are enlarged four times with sharp edges when no texture pack replaces them
  (`art_sharp.c`), also the two BT2 entries of the main menu. BT3's own art is left alone. `BT3_SHARP_ART=0` turns it off.

### Saves

- What is cleared in the story and the tower is kept in `bt2_progress.bin` in the saves folder. Money goes into BT3's save.
- Both are written after each won chapter. A cleared chapter gets its star, and the achievement ratio counts it.
- The tower's best points of a course and level are saved after every won battle, so a run lost later still counts.

## BT2's tower

Ultimate Battle Z has its own main menu entry, with BT2's own menus from the user's disc instead of BT3's course screen.

### A run

1. **Course select** (`bt2_menu.c`), with BT2's own rules for opening courses and for which opponents are still hidden.
2. **Character select** (screen 3), with BT2's own list of fighters and forms.
3. **The battles,** in BT2's order, with BT2's opponents and computer levels for each game level. BT2's own screens frame them: the
   match screen with the next opponents, and the points and bonuses of each battle.
4. **The end screen,** with time, record and newly opened courses. The points become money once the course is cleared.

### Rules

- A tag match has two fighters on each side. Every other rule gives the player one.
- A survival course is a single battle against five opponents. The last rule is one against two.
- Stage and music of each battle, and when a course's hidden opponent joins, follow BT2's tables.

### On the disc

- 15 courses with 108 fights, in `DATA/ZS2US_1.AFS` file 1369: 7 packed screens (`tools/bpe.py`). Screen 4 has the courses (part
  20), the fights (35) and the items (36, 37).
- The menu movies are an older version of BT3's format. `tools/movie.py` converts all 27.
- Which picture goes where comes from BT2's menu program.

### Checked

- All 84 battles were checked against BT2's rosters.
- Played by the test switch: a normal course, tag, one against two, survival (won and lost), and the hidden opponent on the highest
  level.
- **Not known:** whether BT2 carries health between the battles of a normal course. Each starts full here.

## Changes to the port

They are kept in `patches/`, on top of release 0.1.39.6 of Tenkaichi3Decomp (commit 48d66c1). `build.py` fetches that version,
applies them and builds the game.

Release 0.1.39.6 brings the port's own fixes for stutters in fights, so there is no patch for that here.

The port can update itself, but only to its own releases. Our builds count as development builds and are never offered an update,
which would replace the merged game with the plain port.

### `0001-music-distortion.patch`

The port added the music's left and right channels at full level and cut off what went over the limit, up to 3.4% of a stretch of
BT2's song 1. It now mixes at half level and restores the volume at the output. BT3's own music has the same problem: 20 of its 30
stereo tracks go over the limit. Offered to z3xox on 2026-12-24 as
[pull request 312](https://github.com/z3xox/Tenkaichi3Decomp/pull/312). Once it is in a release we move to, drop that part here and
keep only `Port_AdxPosition`, which BT2's story needs to move the mouths.

### `0002-bt2-story.patch`

The story module, BT2's story menu and the tower. It also fixes a crash:

- The port recognises a texture by the memory pages it lies in. The subtitle font shares its first page with palettes that change in
  nearly every frame, so it was loaded as a new texture each time.
- That took up to 9 GB of graphics memory in one chapter, and the game crashed. The part of the page before a texture no longer
  counts.

## Testing

Environment variables for tests:

| Variable | What it does |
| --- | --- |
| `BT2_STORY=<file>` | Starts that story scene at once, for example 659 for Gohan vs Cell |
| `BT2_STORY_LOG=1` | Writes what the story module does, with times |
| `BT2_STORY_TEST=win` or `lose` | Decides the fight ten seconds in |
| `BT2_STORY_FAST=1` | Shows each line for 40 frames, whatever its voice |
| `BT2_STORY_SKIP=<frames>` | Presses START that long into every scene |
| `BT2_SHOT_FROM=<shot>` | Begins a voiced event at that shot; 4 is the start of Gohan vs Cell's beams. The lines still begin with the first one, so they do not fit the shots |
| `BT2_BEAMS=<key>@<a>,<b>,<c>;...` | Tries other sizes and strengths in Gohan vs Cell without a build |
| `BT2_STORY_AGAIN=<times>` | Plays the scene again that often in the same session |
| `BT2_SKIP4=<mask>`, `BT2_SKIP5=<mask>` | Leaves out other pieces of Cell's and Gohan's charge |
| `BT2_LATE=<pictures>` | For how many pictures after a cut BT3's own light is left out, 1 by default |
| `BT3_SE_DUMP=<file>` | Writes the sound effects that are really mixed |

## Risks

| Risk | State |
| --- | --- |
| BT2's cutscenes may depend on its map engine | They do not: all 200 parts run without it |
| BT2's menus may not load in BT3's menu system | They do, once their movies are converted |
| Story fights tuned for BT2 may be too easy or too hard in BT3 | Open: needs playing by hand |
| A change to BT3's own fights would put online players out of step | BT2's changes only apply in BT2's battles |
| Gohan vs Cell crashed once in testing (2026-12-25), after the dome from above: the display list pointed to address 0 | Cause not found, and not seen again. The program now reads zeros there and says so in its log |
| HD texture packs are made per game, so BT2's content needs a BT2 pack | Open |
