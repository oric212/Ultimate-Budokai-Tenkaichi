<p align="center">
  <img src="assets/logo/logo.png" alt="Ultimate Budokai Tenkaichi" width="100%">
</p>

<p align="center">
  <b>Budokai Tenkaichi 3's combat and Budokai Tenkaichi 2's story, in one PC game.</b>
</p>

<p align="center">
  <a href="#features">Features</a> ·
  <a href="#installation">Installation</a> ·
  <a href="#playing">Playing</a> ·
  <a href="#what-is-different-from-bt2">Different from BT2</a> ·
  <a href="#problems-and-fixes">Problems and fixes</a> ·
  <a href="#credits">Credits</a>
</p>

Budokai Tenkaichi 3 has the best fighting of the series, and Budokai Tenkaichi 2 has the longest story. This fan project brings them
together: all of BT2's story, its tower and its music, played with BT3's combat. It runs directly on Windows, without an emulator.

It is a mod of [Tenkaichi3Decomp](https://github.com/z3xox/Tenkaichi3Decomp), the PC version of Budokai Tenkaichi 3 made by [z3xox](https://github.com/z3xox) and contributors. The
whole game runs on their work, and this project would not be possible without it.

**This repository and its downloads contain no game files:** no disc images, models, textures, music, voices or videos from either
game. You need your own USA discs of both games as `.iso` files. A setup window reads what it needs from them in a minute or two, and
all of it stays on your computer.

**[Download the latest version](https://github.com/oric212/Ultimate-Budokai-Tenkaichi/releases/latest)** or read
[how to install it](#installation).

<p align="center">
  <img src="assets/screenshots/piccolo-raditz.jpg" width="49%" alt="Piccolo faces Raditz in a BT2 cutscene">
  <img src="assets/screenshots/raditz.jpg" width="49%" alt="Raditz in a BT2 cutscene">
  <img src="assets/screenshots/cell.jpg" width="49%" alt="Cell in a BT2 cutscene">
  <img src="assets/screenshots/super-saiyan-4.jpg" width="49%" alt="Vegeta and Goku as Super Saiyan 4 in a BT2 cutscene">
</p>
<p align="center"><i>BT2's cutscenes, running in this version.</i></p>

## Features

**From Budokai Tenkaichi 2**

- **The whole story:** 200 chapters with their cutscenes and fights, in English or Japanese
- **The places of its cutscenes,** such as Kame House, Capsule Corp and Frieza's ship
- **The tower,** Ultimate Battle Z, with its own menus and high scores
- **The music:** 36 songs, next to BT3's

**From Budokai Tenkaichi 3**

- **The complete game:** its combat, fighters, stages, modes and its own story

**From Tenkaichi3Decomp**

- Widescreen, high resolutions and smooth motion at 60 fps or more
- Online battles, also against players who have Tenkaichi3Decomp 0.1.39.6, the release this version is built on
- HD texture packs made for BT3 in PCSX2
- Controller support and mods

BT2's story and tower are single player.

## Installation

### What you need

- Windows 10 or 11 (64-bit) and about 5 GB of free space
- *Budokai Tenkaichi 3*, USA (SLUS-21678), as an `.iso` file
- *Budokai Tenkaichi 2*, USA (SLUS-21441), as an `.iso` file

Neither game is included in the download. Tenkaichi3Decomp is, with our changes, so you do not need to get it separately.

### Steps

1. **Download** the newest `.zip` from [Releases](https://github.com/oric212/Ultimate-Budokai-Tenkaichi/releases) and unpack it to a
   normal folder, such as Documents or Games (not "Program Files").
2. **Start `Ultimate-Budokai-Tenkaichi-Setup.exe`,** drop both disc images on its window and press **Install**.
3. **Press Play.** From then on, start `Tenkaichi3Decomp.exe`.

Windows may warn about an unknown program, because this one is not signed. Choose **More info**, then **Run anyway**.

### Updating

Close the game and unpack the new version over your folder. Your saves, settings and game files stay. If the setup opens or the
release notes ask for it, start the setup, choose your BT2 disc image again and press **Install**.

This version is not available in RecompLauncher, because it is a mod of another decompilation project. New versions appear on the
Releases page.

## Playing

BT2's story and tower have their own entries in the main menu, next to BT3's modes. In BT2's story, every episode and chapter is open
from the start. Cleared chapters and money are saved after each win.

### Settings

Press **F1** in the game.

| Setting | Where |
| --- | --- |
| Resolution and widescreen | F1 > Video |
| Full screen | F11 |
| Smooth motion, off at first | F9, or F1 > Video |
| Voice language in BT2's scenes | F1 > Audio > BT2 story voices |
| HD textures | Put the pack's `SLUS-21678` folder into the `textures` folder, then turn on **Texture pack** under F1 > Video |

Your saves are in the `saves` folder. Copy it to back them up.

### Controls

A controller works as soon as it is connected. These are the keyboard's keys, which you can change under **F1 > Controls**:

| Button | Key | | Button | Key |
| --- | --- | --- | --- | --- |
| D-pad | Arrow keys | | L1 | U |
| Left stick | W A S D | | R1 | O |
| Cross | K | | L2 | 7 |
| Circle | L | | R2 | 9 |
| Square | J | | Start | Enter |
| Triangle | I | | Select | Right Shift |

## What is different from BT2

The chapters, opponents, scenes and voices are BT2's. These things work differently:

| | In BT2 | In this version |
| --- | --- | --- |
| **Fights** | BT2's combat, costumes and stages | BT3's combat, costumes and stages. Each costume matches the scene |
| **Difficulty** | The game level changes the opponents a lot | It changes them more gently |
| **Chapters** | Unlocked by playing | All open, in any order |
| **Between chapters** | You fly over a world map, with towns and a shop | You go straight to the next chapter |
| **Rewards** | Money, items and Dragon Balls | Money only, at most 9999 a chapter |
| **Cutscenes** | Every line waits for a button | They play by themselves, and a button still skips |
| **Text** | In boxes over the picture | Subtitles that follow the voices |

Two parts of the story were changed further.

### Gohan vs Cell

We remade the final beam struggle to be closer to the anime. Cell fires BT3's Solar Kamehameha, Goku and Gohan answer with the
Father-Son Kamehameha, and the beams meet in a dome of light under a darkened sky. The shots, animations and voices are still BT2's.

<table>
  <tr><th>Budokai Tenkaichi 2</th><th>This version</th></tr>
  <tr>
    <td width="50%"><img src="assets/gohan-vs-cell/charge-bt2.jpg" alt="Cell gathers his Kamehameha, in BT2"></td>
    <td width="50%"><img src="assets/gohan-vs-cell/charge-v5.jpg" alt="Cell gathers his Kamehameha, in this version"></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/gohan-vs-cell/cell-beam-bt2.jpg" alt="Cell fires his Kamehameha, in BT2"></td>
    <td width="50%"><img src="assets/gohan-vs-cell/cell-beam-v5.jpg" alt="Cell fires the Solar Kamehameha, in this version"></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/gohan-vs-cell/dome-bt2.jpg" alt="The beams meet, in BT2"></td>
    <td width="50%"><img src="assets/gohan-vs-cell/dome-v5.jpg" alt="The beams meet in a dome of light, in this version"></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/gohan-vs-cell/father-son-bt2.jpg" alt="Goku and Gohan fire together, in BT2"></td>
    <td width="50%"><img src="assets/gohan-vs-cell/father-son-v6.jpg" alt="Goku and Gohan fire the Father-Son Kamehameha, in this version"></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/gohan-vs-cell/last-push-bt2.jpg" alt="Gohan's last push, in BT2"></td>
    <td width="50%"><img src="assets/gohan-vs-cell/last-push-v5.jpg" alt="Gohan's last push, in this version"></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/gohan-vs-cell/cell-bt2.jpg" alt="Cell is defeated, in BT2"></td>
    <td width="50%"><img src="assets/gohan-vs-cell/cell-v5.jpg" alt="Cell is defeated, in this version"></td>
  </tr>
</table>

### The Story of Trunks

BT2 has no Future Gohan, so the grown-up Gohan of the Buu story plays his part. BT3 has him, so here he appears in the episode's
scenes and fights, as a Super Saiyan wherever BT2 shows him as one.

<table>
  <tr><th>Budokai Tenkaichi 2</th><th>This version</th></tr>
  <tr>
    <td width="50%"><img src="assets/story-of-trunks/future-gohan-bt2.jpg" alt="Gohan trains Trunks, in BT2"></td>
    <td width="50%"><img src="assets/story-of-trunks/future-gohan.jpg" alt="Future Gohan trains Trunks, in this version"></td>
  </tr>
</table>

## Problems and fixes

| What you see | What to do |
| --- | --- |
| The setup says it is not the right disc image | Only the two USA versions work, as unchanged `.iso` files. |
| The setup says a folder is missing | Unpack the whole `.zip` again, not only the programs. |
| The game closes or misbehaves | [Open an issue](https://github.com/oric212/Ultimate-Budokai-Tenkaichi/issues). Say which chapter or mode it was, and attach `bt3_log.txt` from the game's folder. |

Please report problems here and not to Tenkaichi3Decomp, whose developers are not involved in this mod.

**What is still rough**

- An automatic test has played all 200 chapters without a crash, but it decides the fights by itself. Some may still be too easy or
  too hard.
- Version 1.0 has been tested on one computer only.
- Smooth motion has been checked closely in BT2's eight big voiced scenes, not in every chapter.
- The attacks in those scenes are BT3's nearest match, so a few look a little different from BT2's.

## For developers

Tenkaichi3Decomp runs BT3's own game code on Windows. Our patches teach it to play BT2's chapters: who fights, what happens in each
scene, who speaks and when. The setup then reads the models, music, voices and text from the player's discs. This repository holds
only our changes and scripts, and the pictures on this page. Please keep it free of game files: do not attach anything taken from a
disc to an issue or a pull request.

| Path | Contents |
| --- | --- |
| `patches/` | Our changes to Tenkaichi3Decomp: its music, BT2's story, and the setup window |
| `tools/` | Scripts that read BT2's story, menus, characters and songs from the disc. The setup runs them |
| `build.py` | The build script. `--program` builds only the program, without discs; `--release <version>` makes the download; `--out <folder>` puts the game elsewhere |
| `release/` | The guide that comes with the download |
| `.github/workflows/` | Builds the download on GitHub for every version tag |
| [`OUTLINE.md`](OUTLINE.md) | Decisions, how things work, and what is planned |

### Build it yourself

You need [Git](https://git-scm.com/downloads), [Python](https://www.python.org/downloads/) 3.9 or newer, a running
[Docker Desktop](https://www.docker.com/products/docker-desktop/) and about 10 GB of free space.

```powershell
git clone https://github.com/oric212/Ultimate-Budokai-Tenkaichi.git
cd Ultimate-Budokai-Tenkaichi
python build.py --bt2 "C:\Games\BT2.iso" --bt3 "C:\Games\BT3.iso"
```

The game is in the new `game` folder. To update, run `git pull` and the last command again. If a patch does not fit, delete the
`engine` folder and run it once more. The script has a Linux path too, but it has not been tried.

## Credits

**Budokai Tenkaichi 3 on PC**

- **[BT3-Decompiled](https://github.com/z3xox/BT3-Decompiled)** by [z3xox](https://github.com/z3xox) turned BT3 back into readable code.
- **[Tenkaichi3Decomp](https://github.com/z3xox/Tenkaichi3Decomp)** by [z3xox](https://github.com/z3xox) and
  [contributors](https://github.com/z3xox/Tenkaichi3Decomp/graphs/contributors) is the PC port built on it. The program, its
  graphics, sound, controls, online play and setup window are their work.

This project would not exist without them. If you enjoy it, please visit theirs too.

**Budokai Tenkaichi 2**

- **[BT2-Recomp](https://github.com/oric212/BT2-Recomp)** by oric212 is our own PC version of BT2, where this project started. It
  showed us how BT2's story, scenes and menus work, and we still compare this version against it.

## Licence

The code here is under the GNU Affero General Public License v3.0, like Tenkaichi3Decomp's own code; see [LICENSE](LICENSE). The
licences of everything the program uses are in the download's `licenses` folder. They do not cover the games or anything read from
your discs.

This is an unofficial project, not affiliated with or endorsed by Spike or Bandai Namco.
*Dragon Ball Z: Budokai Tenkaichi 2* and *3* © Spike / Bandai Namco.
