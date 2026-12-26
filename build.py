"""Builds Ultimate Budokai Tenkaichi from this repository and your own two disc images.

    python build.py --bt2 <BT2 .iso> --bt3 <BT3 .iso>      everything: program, both games' data
    python build.py --program                              only the program, no discs needed
    python build.py --release 1.0                          the download for players, in dist/, no discs needed

Needs git, Docker (running) and Python 3.9 or newer. No game files are downloaded: they all come from your discs and
stay on your computer. Run it again after an update: it rebuilds the program and keeps saves, settings and data.
"""
import argparse
import ast
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
from disc import Disc  # noqa: E402

CONVERTERS = "songs", "story", "menus"  # the tools the setup runs on the BT2 disc

PORT = "https://github.com/z3xox/Tenkaichi3Decomp.git"
COMMIT = "48d66c1f66fdcaf71428a06c9fa9eb036e994e2b"  # release 0.1.39.6, which the patches are made for
IMAGE = "bt3-port-release:jammy"
WINDOWS = os.name == "nt"
TARGET = "win64" if WINDOWS else "clang64"
EXE = ".exe" if WINDOWS else ""
NAME = "Ultimate-Budokai-Tenkaichi"
SETUP = f"Ultimate Budokai Tenkaichi Setup{EXE}"  # engine/port/src/plat_mem.c starts it by this name
BUILD = """set -e
export BT3_SKELETON=1
python3 port/tools/undefined.py > port/build/compile.txt 2>&1 || { tail -5 port/build/compile.txt; exit 1; }
if grep "^FAILED" port/build/compile.txt; then exit 1; fi
python3 port/tools/link.py
if [ $BT3_CC = win64 ]; then sh port/setup/build.sh win; else sh port/setup/build.sh; fi
python3 port/tools/package.py
"""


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


def build_program(engine, target):
    name = f"Tenkaichi3Decomp-{'windows' if target == 'win64' else 'linux'}-x64.zip"
    out = engine / "port/build_release"
    out.mkdir(parents=True, exist_ok=True)
    (out / name).unlink(missing_ok=True)
    run("docker", "build", "-t", IMAGE, engine / "port/release", check=True)
    user = [] if WINDOWS else ["-u", f"{os.getuid()}:{os.getgid()}"]
    done = run("docker", "run", "--rm", *user, "-e", "HOME=/tmp", "-e", f"BT3_CC={target}", "-v", f"{engine.as_posix()}:/src",
               "-v", f"{out.as_posix()}:/src/port/build", "-w", "/src", IMAGE, "sh", "-c", BUILD)
    if done.returncode or not (out / name).is_file():
        stop(f"the program did not build; see {out / 'compile.txt'}")
    return out / name


def unpack(archive, game):
    with zipfile.ZipFile(archive) as z:
        for item in z.infolist():
            name = item.filename.split("/", 1)[-1]  # without the archive's top folder
            if not name or item.is_dir():
                continue
            if name == f"Tenkaichi3Decomp-setup{EXE}":  # the port's name for it
                (game / name).unlink(missing_ok=True)
                name = SETUP
            to = game / name
            to.parent.mkdir(parents=True, exist_ok=True)
            try:
                to.write_bytes(z.read(item))
            except PermissionError:
                stop(f"{to} is in use; close the game and try again")
            if item.external_attr >> 16 & 0o111:
                to.chmod(0o755)


def add_converters(game):
    """The tools the setup runs on the BT2 disc, and on Windows a small Python for them, so that nobody has to install it."""
    ours, theirs, todo = set(), set(), list(CONVERTERS)
    while todo:
        name = todo.pop()
        if not (ROOT / "tools" / f"{name}.py").exists():
            theirs.add(name)
        elif name not in ours:
            ours.add(name)
            for line in ast.walk(ast.parse((ROOT / "tools" / f"{name}.py").read_bytes())):
                if isinstance(line, ast.Import):
                    todo += [part.name for part in line.names]
                elif isinstance(line, ast.ImportFrom):
                    todo.append(line.module)
    for folder in ("tools", "python"):
        shutil.rmtree(game / folder, ignore_errors=True)
    (game / "tools").mkdir(parents=True)
    for name in sorted(ours):
        shutil.copyfile(ROOT / "tools" / f"{name}.py", game / "tools" / f"{name}.py")
    if not WINDOWS:
        return
    base, short = Path(sys.base_prefix), f"python{sys.version_info[0]}{sys.version_info[1]}"
    to, lib = game / "python", base / "Lib"
    to.mkdir()
    for name in ("pythonw.exe", f"{short}.dll", "vcruntime140.dll"):
        shutil.copyfile(base / name, to / name)
    shutil.copyfile(base / "LICENSE.txt", to / "LICENSE.txt")
    listed = run(sys.executable, "-S", "-c", f"import sys, {', '.join(sorted(theirs))}\n"
                 "for m in list(sys.modules.values()): print(getattr(m, '__file__', None) or '')", capture_output=True, text=True, check=True)
    files = {Path(line) for line in listed.stdout.split("\n") if line} | set((lib / "encodings").glob("*.py"))
    with zipfile.ZipFile(to / f"{short}.zip", "w") as z:  # not packed: reading a packed one would need more of Python
        for f in sorted(files):
            if f.suffix == ".pyd":
                shutil.copyfile(f, to / f.name)
            elif lib in f.parents:
                z.writestr(f.relative_to(lib).with_suffix(".pyc").as_posix(), compiled(f))
    (to / f"{short}._pth").write_text(f"{short}.zip\n.\n../tools\n")


def compiled(source):
    import importlib.util
    import marshal
    code = compile(source.read_bytes(), source.name, "exec", dont_inherit=True, optimize=2)
    return importlib.util.MAGIC_NUMBER + bytes(12) + marshal.dumps(code)


def add_games(game, bt3, bt2):
    if run(game / SETUP, "--install", bt3, bt2, cwd=game).returncode:
        stop(f"the discs could not be unpacked; see {game / 'install.log'}")


def make_release(archive, version):
    dist = ROOT / "dist"
    folder = dist / NAME
    shutil.rmtree(folder, ignore_errors=True)
    unpack(archive, folder)
    add_converters(folder)
    for extra in ("README.txt", "recomplauncher.json"):
        shutil.copyfile(ROOT / "release" / extra, folder / extra)
    (folder / "licenses").mkdir(exist_ok=True)
    shutil.copyfile(ROOT / "LICENSE", folder / "licenses" / "ultimate-budokai-tenkaichi-agpl.txt")
    out = dist / f"{NAME}-v{version.lstrip('v')}-{'Windows' if WINDOWS else 'Linux'}-x64.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in sorted(folder.rglob("*")):
            if f.is_file():
                z.write(f, f"{NAME}/{f.relative_to(folder).as_posix()}")
    return out


def main():
    say = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    say.add_argument("--bt2", type=Path, help="your disc image of Budokai Tenkaichi 2, USA")
    say.add_argument("--bt3", type=Path, help="your disc image of Budokai Tenkaichi 3, USA")
    say.add_argument("--out", type=Path, default=ROOT / "game", help="where the game goes (default: game)")
    say.add_argument("--program", action="store_true", help="build only the program")
    say.add_argument("--release", metavar="VERSION", help="make the download for players instead")
    say.add_argument("--archive", type=Path, help="a program built before (the .zip of an earlier run), instead of building it")
    say.add_argument("--target", choices=("win64", "clang64"), help="with --program: build for this system and leave the .zip in dist/")
    a = say.parse_args()
    a.program = a.program or bool(a.target)
    discs = not a.program and not a.release
    if discs and not (a.bt2 and a.bt3):
        say.error("give both discs with --bt2 and --bt3, or use --program or --release")
    game, engine = a.out.resolve(), ROOT / "engine"
    if discs:
        a.bt2, a.bt3 = a.bt2.resolve(), a.bt3.resolve()
        step("Checking your discs")
        check_disc(a.bt2, "SLUS_214.41", "Budokai Tenkaichi 2")
        check_disc(a.bt3, "SLUS_216.78", "Budokai Tenkaichi 3")
        print("both are right")
    archive = a.archive
    if archive is None:
        check_tools()
        step("Getting the BT3 port and adding our changes")
        get_port(engine)
        step("Building the program (the first time takes a while)")
        archive = build_program(engine, a.target or TARGET)
    if a.target:
        (ROOT / "dist").mkdir(exist_ok=True)
        print("\nDone.", shutil.copyfile(archive, ROOT / "dist" / f"program-{a.target}.zip"))
        return
    if a.release:
        step("Packing the download")
        out = make_release(archive, a.release)
        print(f"\nDone. {out} ({out.stat().st_size / 1e6:.1f} MB)")
        return
    unpack(archive, game)
    add_converters(game)
    if discs:
        step("Unpacking both games from your discs (about 5 GB)")
        add_games(game, a.bt3, a.bt2)
    print(f"\nDone. {'The program is in' if a.program else 'Start'} {game if a.program else game / f'Tenkaichi3Decomp{EXE}'}")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as e:
        stop(f"this step failed: {' '.join(map(str, e.cmd))[:300]}")
