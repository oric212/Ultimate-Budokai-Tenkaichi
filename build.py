"""Builds Ultimate Budokai Tenkaichi from this repository and your own two disc images.

    python build.py --bt2 <BT2 .iso> --bt3 <BT3 .iso>      everything: program, both games' data
    python build.py --program                              only the program, no discs needed

Needs git, Docker (running) and Python 3.9 or newer. No game files are downloaded: they all come from your discs and
stay on your computer. Run it again after an update: it rebuilds the program and keeps saves, settings and data.
"""
import argparse
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
from disc import Disc  # noqa: E402

PORT = "https://github.com/z3xox/Tenkaichi3Decomp.git"
COMMIT = "48d66c1f66fdcaf71428a06c9fa9eb036e994e2b"  # release 0.1.39.6, which the patches are made for
IMAGE = "bt3-port-release:jammy"
WINDOWS = os.name == "nt"
TARGET = "win64" if WINDOWS else "clang64"
ARCHIVE = f"Tenkaichi3Decomp-{'windows' if WINDOWS else 'linux'}-x64.zip"
EXE = ".exe" if WINDOWS else ""
BUILD = """set -e
export BT3_SKELETON=1
python3 port/tools/undefined.py > port/build/compile.txt 2>&1 || { tail -5 port/build/compile.txt; exit 1; }
if grep "^FAILED" port/build/compile.txt; then exit 1; fi
python3 port/tools/link.py
sh port/setup/build.sh %s
python3 port/tools/package.py
""" % ("win" if WINDOWS else "")


def stop(text):
    raise SystemExit(f"\nStopped: {text}")


def step(text):
    print(f"\n== {text}", flush=True)


def run(*command, cwd=ROOT, **more):
    return subprocess.run([str(c) for c in command], cwd=cwd, **more)


def check_disc(path, program, name):
    if not path.is_file():
        stop(f"there is no file {path}")
    try:
        right = program in Disc(str(path)).files
    except Exception:
        right = False
    if not right:
        stop(f"{path.name} is not an .iso of the USA release of {name} ({program.replace('_', '-').replace('.', '')})")


def check_tools():
    for tool in ("git", "docker"):
        if shutil.which(tool) is None:
            stop(f"{tool} is not installed")
    if run("docker", "info", capture_output=True).returncode:
        stop("Docker is installed but not running; start it and try again")


def get_port(engine):
    """The port at the version our patches are for, with the patches applied. A folder that is patched already stays."""
    if not (engine / ".git").exists():
        if engine.exists() and any(engine.iterdir()):
            stop(f"{engine} exists but is not a copy of the port")
        run("git", "clone", "-c", "core.autocrlf=false", PORT, engine, check=True)
        run("git", "checkout", "-q", COMMIT, cwd=engine, check=True)
    head = run("git", "rev-parse", "HEAD", cwd=engine, capture_output=True, text=True).stdout.strip()
    if head != COMMIT:
        stop(f"{engine} is at another version of the port ({head[:7]}, needed {COMMIT[:7]}); move it away and try again")
    for patch in sorted((ROOT / "patches").glob("*.patch")):
        if run("git", "apply", "--check", patch, cwd=engine, capture_output=True).returncode == 0:
            run("git", "apply", "--whitespace=nowarn", patch, cwd=engine, check=True)
            print("applied", patch.name)
        elif run("git", "apply", "--check", "-R", patch, cwd=engine, capture_output=True).returncode == 0:
            print("already there:", patch.name)
        else:
            stop(f"{patch.name} does not fit {engine}: it holds other changes, or an older version of the patches.\n"
                 "Move that folder away and try again; a fresh one is fetched.")


def build_program(engine):
    out = engine / "port/build_release"
    out.mkdir(parents=True, exist_ok=True)
    (out / ARCHIVE).unlink(missing_ok=True)
    run("docker", "build", "-t", IMAGE, engine / "port/release", check=True)
    user = [] if WINDOWS else ["-u", f"{os.getuid()}:{os.getgid()}"]
    done = run("docker", "run", "--rm", *user, "-e", "HOME=/tmp", "-e", f"BT3_CC={TARGET}", "-v", f"{engine.as_posix()}:/src",
               "-v", f"{out.as_posix()}:/src/port/build", "-w", "/src", IMAGE, "sh", "-c", BUILD)
    if done.returncode or not (out / ARCHIVE).is_file():
        stop(f"the program did not build; see {out / 'compile.txt'}")
    return out / ARCHIVE


def unpack(archive, game):
    with zipfile.ZipFile(archive) as z:
        for item in z.infolist():
            name = item.filename.split("/", 1)[-1]  # without the archive's top folder
            if not name or item.is_dir():
                continue
            to = game / name
            to.parent.mkdir(parents=True, exist_ok=True)
            try:
                to.write_bytes(z.read(item))
            except PermissionError:
                stop(f"{to} is in use; close the game and try again")
            if item.external_attr >> 16 & 0o111:
                to.chmod(0o755)


def add_bt3(game, iso):
    if (game / "gamedata/pzs3us2").is_dir() and (game / "gamedata/.bt3-done").exists():
        print("already there")
        return
    setup = game / f"Tenkaichi3Decomp-setup{EXE}"
    if run(setup, "--install", iso, cwd=game).returncode or not (game / "gamedata/pzs3us2").is_dir():
        stop(f"the BT3 disc could not be unpacked; see {game / 'install.log'}")
    (game / "gamedata/.bt3-done").touch()


def add_bt2(game, iso):
    for tool, where in (("songs", game / "songs"), ("story", game / "gamedata"), ("menus", game)):
        run(sys.executable, ROOT / "tools" / f"{tool}.py", iso, where, check=True)


def main():
    say = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    say.add_argument("--bt2", type=Path, help="your disc image of Budokai Tenkaichi 2, USA")
    say.add_argument("--bt3", type=Path, help="your disc image of Budokai Tenkaichi 3, USA")
    say.add_argument("--out", type=Path, default=ROOT / "game", help="where the game goes (default: game)")
    say.add_argument("--program", action="store_true", help="build only the program")
    a = say.parse_args()
    if not a.program and not (a.bt2 and a.bt3):
        say.error("give both discs with --bt2 and --bt3, or use --program")
    game, engine = a.out.resolve(), ROOT / "engine"
    if not a.program:
        a.bt2, a.bt3 = a.bt2.resolve(), a.bt3.resolve()
        step("Checking your discs")
        check_disc(a.bt2, "SLUS_214.41", "Budokai Tenkaichi 2")
        check_disc(a.bt3, "SLUS_216.78", "Budokai Tenkaichi 3")
        print("both are right")
    check_tools()
    step("Getting the BT3 port and adding our changes")
    get_port(engine)
    step("Building the program (the first time takes a while)")
    unpack(build_program(engine), game)
    if not a.program:
        step("Unpacking BT3 from your disc (about 4 GB)")
        add_bt3(game, a.bt3)
        step("Adding BT2's story, menus and music from your disc")
        add_bt2(game, a.bt2)
    print(f"\nDone. {'The program is in' if a.program else 'Start'} {game if a.program else game / f'Tenkaichi3Decomp{EXE}'}")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as e:
        stop(f"this step failed: {' '.join(map(str, e.cmd))[:300]}")
