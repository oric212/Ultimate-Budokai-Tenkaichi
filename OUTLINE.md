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
| Dragon Balls and items from BT2's map | Given as fight rewards |
| BT2's 41 optional town fights | Kept as a separate list of extra battles |
| BT3's own story mode | Kept, as its own main menu entry |
| Stages | The same stage in both games: BT3's version. Otherwise both are kept |
| Main menu | BT2's menu, loaded from the user's disc. If that proves too hard: BT3's menu with new entries |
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

**Dropped with the map:** the world map, 73 towns, BT2's shop and the chases. The towns' Dragon Balls and items become fight
rewards, and their 41 optional fights become the extra battles list.

## Steps

1. **Base:** build the BT3 port unchanged from the user's disc and play a fight.
2. **Content test:** compare the two discs' stages and fighters, and play a BT2 song in BT3.
3. **Story test:** episode 0 part 0 (Piccolo against Raditz) from cutscene to fight to results. This part can be lost and
   still continue, so it also tests the special rule.
4. **Lists:** compare the modes of the two games, and add BT2's other 35 songs (`tools/songs.py`).
5. **Whole story:** convert every episode, then sweep all 200 parts automatically. Then add the 41 extra battles.
6. **BT2-only modes,** once step 4 shows which there are.
7. **Main menu and one save.** First a short test: does BT2's menu file load in BT3's menu system? That decides between BT2's
   menu and the fallback.
8. **Loading times:** measure, then load ahead during cutscenes and menus.
9. **Online, 60 fps and HD textures:** check each with the BT2 content added. The base port has all three; its online play and
   60 fps are experimental.

## What the discs hold (compared 2026-12-22)

- **Stages:** each of BT2's 16 is on the BT3 disc under the same number, by model data. The two weakest matches, 0 and 14, were
  checked further: 0 is the Wasteland in both, and 14 is an ice stage (BT3's Glacier), going by BT2's cut-off file name.
- **Fighters:** each of BT2's 130 has a BT3 counterpart, matched by model and animation data. Least certain: Arale (BT3's 156),
  whose data is almost all new. BT2's fighter slots 130 to 139 are empty.
- **Songs:** none of BT2's 36 is on the BT3 disc.

So the BT2 content to add is the songs, the story and any BT2-only modes. No stage or fighter needs converting.

## Z-items (decided 2026-12-22)

- Every Z-item can be obtained, except the green ones that unlock characters: BT3's own story unlocks those characters.
- Items that came from BT2's map, towns and shop move to fight rewards or BT3's shop.
- To check: which BT2 items also exist in BT3, and under which numbers. Scene files name items by BT2's numbers, so the story
  module needs a table from BT2's to BT3's.

## How the story runs (decided 2026-12-22)

A native story module in the port, written for this project, runs BT2's scene files as they are on the user's disc.

- Both games use the same script container, and BT3's script machine (`src/sys/gsc.c`) takes any command table. The module is a
  table of BT2's commands, carried out with BT3's fighters, camera, text and fades.
- The 400 cutscene files use about 40 commands. BT2-Recomp is the reference for what each one does.
- Text files have the same layout in both games. Command 1010 holds a fight's rules, teams and rewards.
- The map, towns, shop and chases are not needed.

## Changes to the port

Kept in `patches/`, on top of Tenkaichi3Decomp commit aec1f8a.

- **BT2's story** (`0002-bt2-story.patch`): the native story module. Working for the first part: cutscene, voices, mouths,
  outfits, then the fight. Subtitles are laid out again in wide lines and continue by themselves (BT2 waits for a
  button). Not yet: the scene after the fight, rewards, the next part, scenes with more than two characters.
- **Music distortion** (`0001-music-distortion.patch`): the port added the music's left and right channels at full level and
  cut off what went over the limit, up to 3.4% of a stretch of BT2's song 1. It now mixes at half level and restores the volume at
  the output. This affects BT3's own music too, and the newest upstream code (checked 2026-12-22) still has it, so it is worth
  reporting to z3xox.

## Risks

| Risk | Checked by |
| --- | --- |
| BT2 cutscenes may depend on its map engine | Step 3 |
| Story fights tuned for BT2 may be too easy or hard in BT3 | Step 5 |
| BT2's menu may not load in BT3's menu system | Step 7's short test |
| Online: both players need identical added content | Step 9 |
| HD textures: packs are made per game, so BT2 content needs a BT2 pack | Step 9 |
