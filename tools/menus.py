"""Prepares BT2's own menu screens for the port, from the user's disc: the tower (Ultimate Battle Z) and the story menu.

Each screen is unpacked, its menu movies are converted (tools/movie.py) and it is written as one added file,
gamedata/mods/pzs3us2/<160000 + 100 * menu + screen>.bin. Pictures and tables stay exactly as they are on the disc.
usage: menus.py <BT2 iso> <game folder>"""
import os
import struct
import sys

import bpe
import movie
from disc import Disc

MENUS = (("tower", 1369), ("story", 1363))
FACES = {("tower", 0): 27, ("tower", 3): 2, ("tower", 4): 19}  # the packed part with the fighters' small pictures
MENU_FILES = 160000  # past the numbers of BT2's own files (100000 + n), which tools/story.py uses
PORTRAITS, FIGHTERS = 1387, 130  # the large pictures of the character select, one file per fighter


def parts(d):
    n, = struct.unpack_from("<I", d)
    o = struct.unpack_from(f"<{n + 1}I", d, 4)
    return [d[o[i]:o[i + 1]] for i in range(n)]


def pack(ps):
    head = 4 * (len(ps) + 2)
    p = head + -head % 128
    ofs, body = [], b"\0" * (p - head)
    for x in ps:
        ofs.append(p)
        x += b"\0" * (-len(x) % 64)
        body += x
        p += len(x)
    return struct.pack(f"<{len(ps) + 2}I", len(ps), *ofs, p) + body


def main():
    files = Disc(sys.argv[1]).archive("DATA/ZS2US_1.AFS")
    out = os.path.join(sys.argv[2], "gamedata", "mods", "pzs3us2")
    os.makedirs(out, exist_ok=True)
    for m, (name, n) in enumerate(MENUS):
        for s, x in enumerate(parts(files[n])):
            ps = [movie.convert(y)[0] if y[:3] == b"FOD" else y for y in parts(bpe.unpack(x))]
            if (name, s) in FACES:
                ps[FACES[name, s]] = bpe.unpack(ps[FACES[name, s]])
            data = pack(ps)
            assert [y[:len(z)] for y, z in zip(parts(data), ps)] == ps
            with open(os.path.join(out, f"{MENU_FILES + 100 * m + s}.bin"), "wb") as f:
                f.write(data)
            print(name, "screen", s, len(ps), "parts", len(data), "bytes")
    for i in range(FIGHTERS):
        with open(os.path.join(out, f"{MENU_FILES + 200 + i}.bin"), "wb") as f:
            f.write(bpe.unpack(files[PORTRAITS + i]))
    print("portraits", FIGHTERS)


if __name__ == "__main__":
    main()
