<p align="center">
  <img src="assets/logo/logo.jpeg" alt="Ultimate Budokai Tenkaichi" width="100%">
</p>

<p align="center">
  <b>Budokai Tenkaichi 3's combat and Budokai Tenkaichi 2's story, in one PC game.</b>
</p>

<p align="center">
  <a href="#what-is-this">What is this?</a> ·
  <a href="#features">Features</a> ·
  <a href="#gohan-vs-cell">Gohan vs Cell</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#installation">Installation</a> ·
  <a href="#playing">Playing</a> ·
  <a href="#problems-and-fixes">Problems and fixes</a>
</p>

> **This repository contains no game files.** You need your own copies of both PS2 games, **USA versions**, as `.iso` disc images.

## What is this?

Budokai Tenkaichi 3 has the best fighting of the series. Budokai Tenkaichi 2 has the longest story. This project puts them
together: you play BT2's story and its tower with BT3's combat, in one program that runs directly on Windows. No emulator is
needed.

It is an unofficial fan project, built on [Tenkaichi3Decomp](https://github.com/z3xox/Tenkaichi3Decomp), the BT3 PC port by
[z3xox](https://github.com/z3xox) and its contributors. They made the port; this project adds BT2 to it.

It started with [BT2-Recomp](https://github.com/oric212/BT2-Recomp), our own PC version of Budokai Tenkaichi 2. Building it
first is what made this possible: it showed us how BT2's story, scenes and menus really work, and it is what we compare
this version against.

## Features

- **BT2's story:** all 200 chapters with their cutscenes, open from the start. The world map between chapters is left out.
- **BT2's cutscenes:** with voices, subtitles that follow them, beams, auras and hit sounds.
- **BT2's tower:** Ultimate Battle Z with its own menus. Your best score is saved after every battle you win.
- **Everything in BT3:** its fighters, stages, modes and its own story are all still there.
- **Online play:** the BT3 port's own online battles still work, also against players who have the plain port, if both are on
  the same release. BT2's story and tower are single player.
- **Music from both games:** BT2's 36 songs next to BT3's.
- **English or Japanese voices** in BT2's scenes.
- **Made for PC:** widescreen, high resolutions, smooth motion at 60 fps, controller support, and almost no loading.
- **HD textures:** BT3 texture packs made for PCSX2 can be used.

<p align="center">
  <img src="assets/screenshots/piccolo-raditz.jpg" width="49%" alt="Piccolo faces Raditz in a BT2 cutscene">
  <img src="assets/screenshots/raditz.jpg" width="49%" alt="Raditz in a BT2 cutscene">
  <img src="assets/screenshots/cell.jpg" width="49%" alt="Cell in a BT2 cutscene">
  <img src="assets/screenshots/super-saiyan-4.jpg" width="49%" alt="Vegeta and Goku as Super Saiyan 4 in a BT2 cutscene">
</p>
<p align="center"><i>BT2's cutscenes, running in this version.</i></p>

**Still rough:** an automatic test has won and lost every chapter, but not every fight has been played by hand. Smooth motion
has been tried in BT2's eight big voiced scenes, not in every chapter. What is planned is in the [outline](OUTLINE.md).

## Gohan vs Cell

We made the final beam struggle between Gohan and Cell more anime accurate than in the original.

| Budokai Tenkaichi 2 | This version |
| :---: | :---: |
| <img src="assets/gohan-vs-cell/cell-beam-bt2.jpg" alt="Cell fires his Kamehameha, in BT2"> | <img src="assets/gohan-vs-cell/cell-beam-v3.jpg" alt="Cell fires the Solar Kamehameha, in this version"> |
| <img src="assets/gohan-vs-cell/dome-bt2.jpg" alt="The beams meet, in BT2"> | <img src="assets/gohan-vs-cell/dome-v3.jpg" alt="The beams meet in a dome of light, in this version"> |
| <img src="assets/gohan-vs-cell/father-son-bt2.jpg" alt="Goku and Gohan fire together, in BT2"> | <img src="assets/gohan-vs-cell/father-son-v3.jpg" alt="Goku and Gohan fire the Father-Son Kamehameha, in this version"> |
| <img src="assets/gohan-vs-cell/last-push-bt2.jpg" alt="Gohan's last push, in BT2"> | <img src="assets/gohan-vs-cell/last-push-v3.jpg" alt="Gohan's last push, in this version"> |
| <img src="assets/gohan-vs-cell/cell-bt2.jpg" alt="Cell is defeated, in BT2"> | <img src="assets/gohan-vs-cell/cell-v3.jpg" alt="Cell is defeated, in this version"> |

## How it works

1. **The base** is the BT3 PC port. It runs BT3's own game code on Windows.
2. **Our changes** teach it to play BT2's chapters: who fights, what happens in each scene, who speaks and when.
3. **Your discs** supply the rest. The build script reads the models, music, voices and text from your two disc images and
   puts them in a folder on your computer.

This repository holds only step 2 and the script, which is why you need both discs.

## Installation

There is no ready-made download. One script builds the game for you.

### What you need

- Windows 10 or 11, 64-bit
- About 10 GB of free space
- Your own disc images, as `.iso` files:
  - *Budokai Tenkaichi 2*, USA (SLUS-21441)
  - *Budokai Tenkaichi 3*, USA (SLUS-21678)
- Three free programs:
  - [Git](https://git-scm.com/downloads)
  - [Python](https://www.python.org/downloads/) 3.9 or newer. In its installer, tick **Add python.exe to PATH**.
  - [Docker Desktop](https://www.docker.com/products/docker-desktop/)

### Steps

**1. Start Docker Desktop** and wait until it says it is running.

**2. Open PowerShell** in the folder where you want the project, and download it:

```powershell
git clone https://github.com/oric212/Ultimate-Budokai-Tenkaichi.git
```

**3. Go into its folder:**

```powershell
cd Ultimate-Budokai-Tenkaichi
```

**4. Build the game.** Replace the two paths with your own, and keep the quotation marks:

```powershell
python build.py --bt2 "C:\Games\BT2.iso" --bt3 "C:\Games\BT3.iso"
```

The script checks your discs first, then does everything else. The first time takes a while. It is finished when it prints
`Done`.

**5. Play.** Open the new `game` folder and start `Tenkaichi3Decomp.exe`.

### Updating

Close the game, start Docker Desktop, and run this in the project's folder. Then run the command from step 4 again.

```powershell
git pull
```

Your saves and settings are kept. If the script says a patch does not fit, delete the project's `engine` folder and run it
again. The script downloads a fresh copy.

## Playing

BT2's story and tower have their own entries in the main menu.

**Press F1 in the game for the settings:** resolution, widescreen, sound, controls and more. F11 switches full screen.

A controller works as soon as it is connected. The keyboard starts like this, and every key can be changed under
**F1 > Controls**:

| Button | Key | | Button | Key |
| --- | --- | --- | --- | --- |
| D-pad | Arrow keys | | L1 | U |
| Left stick | W A S D | | R1 | O |
| Cross | K | | L2 | 7 |
| Circle | L | | R2 | 9 |
| Square | J | | Start | Enter |
| Triangle | I | | Select | Right Shift |

- **Voice language in BT2's scenes:** F1 > Audio > BT2 story voices.
- **Smooth motion:** F9, or F1 > Video. It adds pictures in between, so fights and cutscenes move at 60 fps or more. It is off
  at first.
- **HD textures:** put the pack's `SLUS-21678` folder into `game\textures`, then turn on **Texture pack** under F1 > Video.
- **Saves:** they are in `game\saves`. Copy that folder to back them up.

## Problems and fixes

| What you see | What to do |
| --- | --- |
| `python` or `git` is not recognized | Install it, then open a new PowerShell window. For Python, tick **Add python.exe to PATH**. |
| Docker is installed but not running | Start Docker Desktop, wait until it is ready, and run the script again. |
| The file is not an .iso of the USA release | Only the two USA versions work. Check that `--bt2` and `--bt3` are not swapped. |
| A file is in use | Close the game and run the script again. |
| The program did not build | Check your free space and that Docker is running, then try again. The message names a file with the details. |
| The game closes or misbehaves | [Open an issue](https://github.com/oric212/Ultimate-Budokai-Tenkaichi/issues). Say which chapter or mode it was, and attach `bt3_log.txt` from the `game` folder. |

Please report problems with this version here, not to the BT3 port.

## Game files

This repository contains no game files: everything comes from your own discs and stays on your computer.

## For developers

| Path | Contents |
| --- | --- |
| `build.py` | The build script. `--program` builds only the program, without discs; `--out <folder>` puts the game elsewhere. |
| `patches/` | The changes to the BT3 port |
| `tools/` | Read BT2's story, menus, characters and songs from your disc |
| `OUTLINE.md` | Decisions, how things work, what is left |

The script has a Linux path too, but it has not been tried.

## Credits

- **[Tenkaichi3Decomp](https://github.com/z3xox/Tenkaichi3Decomp)** by z3xox and contributors: the whole BT3 port, which is
  this project's engine. Its licences and notices stay in place.
- **[BT2-Recomp](https://github.com/oric212/BT2-Recomp)** by oric212: our PC version of BT2, built before this project. What
  we learned from it made the BT2 side possible, and it is still the reference for how BT2 behaves.

## Licence

The code here is under the GNU Affero General Public License v3.0, like the port it changes; see [LICENSE](LICENSE). The
licence does not cover the games or anything read from your discs.

This project is not affiliated with or endorsed by Spike or Bandai Namco.
*Dragon Ball Z: Budokai Tenkaichi 2* and *3* © Spike / Bandai Namco.
