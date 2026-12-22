<p align="center">
  <img src="assets/logo/logo.jpeg" alt="Ultimate Budokai Tenkaichi" width="100%">
</p>

<p align="center">
  <b>Budokai Tenkaichi 3's combat and Budokai Tenkaichi 2's story, in one PC game.</b>
</p>

> **This repository contains no game files.** You need your own copies of both PS2 games, **USA versions**, as `.iso`
> disc images: *Budokai Tenkaichi 2* (SLUS-21441) and *Budokai Tenkaichi 3* (SLUS-21678). Other versions do not work.

> Ultimate Budokai Tenkaichi is built on [Tenkaichi3Decomp](https://github.com/z3xox/Tenkaichi3Decomp), the BT3 PC port
> created by [z3xox](https://github.com/z3xox) and its contributors. All credit for the port goes to them; this project simply
> extends it with content from BT2.

## What works now

| | |
| --- | --- |
| **Combat** | Budokai Tenkaichi 3's, with everything the port offers |
| **BT2's story** | All 200 chapters, open from the start: cutscenes, fight, scene after it. Without the world map. |
| **BT2's tower** | Ultimate Battle Z, with its own menus |
| **BT3's own modes** | Still there, its story included |
| **Music** | BT2's 36 songs next to BT3's |
| **Voices** | English or Japanese for BT2's scenes: F1 > Audio > BT2 story voices |
| **Loading** | Close to instant |

Every chapter has been played through by an automatic test. Playing the fights by hand, and listening to the sound, is
still to be done, so expect rough edges.

**Still to come:** the opponents' Z-items in BT2's fights, BT2's extra battles, and checking online play, 60 fps and HD
textures with the BT2 content. The plan is in the [project outline](OUTLINE.md).

## Build it

You need Windows 10 or 11 (64-bit), [Git](https://git-scm.com), [Python](https://www.python.org) 3.9 or newer,
[Docker Desktop](https://www.docker.com/products/docker-desktop/) (running), and about 10 GB of free space.

```
python build.py --bt2 "C:\path\to\BT2.iso" --bt3 "C:\path\to\BT3.iso"
```

The script checks your discs, fetches the BT3 port, adds this project's changes, builds the program, and unpacks what the
game needs from your two discs. The first run takes a while, mostly to prepare Docker. Then start
`game\Tenkaichi3Decomp.exe`; F1 opens the settings.

- **Updating:** `git pull`, then run the same command. Saves, settings and unpacked data stay. If the script says a patch
  does not fit, move the `engine` folder away and run it again.
- **Only the program:** `python build.py --program` needs no discs.
- **Another folder:** add `--out <folder>`.
- **Linux:** the script has a Linux path, but it has not been tried.

## What is in here

| Path | Contents |
| --- | --- |
| `build.py` | The build script |
| `patches/` | The changes to the BT3 port |
| `tools/` | Read BT2's story, menus, characters and songs from your disc |
| `OUTLINE.md` | Decisions, how things work, what is left |

## Game files

The repository holds no disc images, game data, models, textures, music, voices or dialogue, and no built program. Everything
from the games is read from your own discs on your own computer and stays there. The folders it goes into are left out of Git.

Please do not share a built `game` folder, and never attach disc images or anything from `gamedata` to an issue.

## Credits

- **[Tenkaichi3Decomp](https://github.com/z3xox/Tenkaichi3Decomp)** by z3xox and contributors: the whole BT3 port, which is
  this project's engine. The port's own code is under the AGPL-3.0; its licences and notices stay in place.
- **[BT2-Recomp](https://github.com/oric212/BT2-Recomp)** by oric212: the reference for BT2's story.

## Licence

The code in this repository is under the GNU Affero General Public License v3.0, like the port it changes; see
[LICENSE](LICENSE). The licence does not cover the games or anything read from your discs.

This is an unofficial fan project, not affiliated with or endorsed by Spike or Bandai Namco.
*Dragon Ball Z: Budokai Tenkaichi 2* and *3* © Spike / Bandai Namco.
