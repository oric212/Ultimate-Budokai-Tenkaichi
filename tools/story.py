"""Copies BT2's story files (scenes, text, voices) from the user's own disc image into the game's data folder, unchanged.
usage: python tools/story.py <bt2.iso> <gamedata folder> [first scene file] [how many]   (default: every story scene)"""
import pathlib, sys
from disc import Disc
import scripts

VOICE_EN = 5110  # the English voice of a line = the Japanese one's file number + this
FIRST, COUNT = 33, 621  # three scene files per story part: the map (not used here), before the fight, after it


def main():
    disc = Disc(sys.argv[1])
    archive, second = disc.archive("DATA/ZS2US_1.AFS"), disc.archive("DATA/ZS2US_2.AFS")
    file = lambda n: archive[n] if n < len(archive) else second[n - len(archive)]
    out = pathlib.Path(sys.argv[2]) / "mods/pzs3us2"
    first = int(sys.argv[3]) if len(sys.argv) > 3 else FIRST
    count = int(sys.argv[4]) if len(sys.argv) > 4 else COUNT
    files = set()
    for n in range(first, first + count):
        data = archive[n]
        if data[:4] != b"GSCF" or (n - FIRST) % 3 == 0:
            continue
        files.add(n)
        for code in scripts.load(data)[0].values():
            for kind, command, ops, options in code:
                if kind == "cmd" and command == 4004:
                    files.add(ops[0])
                if kind == "cmd" and command == 4001:
                    files.add(ops[2])  # the fighter's scene animations
                if kind == "cmd" and command == 13002:
                    lines = options.get("d", [])
                    files.update(v + k for v in lines[5::8] if v >= 0 for k in (0, VOICE_EN))
    out.mkdir(parents=True, exist_ok=True)
    size = sum((out / f"{100000 + n}.bin").write_bytes(file(n)) for n in files)
    print(f"{len(files)} files, {size / 1e6:.1f} MB -> {out}")


main()
