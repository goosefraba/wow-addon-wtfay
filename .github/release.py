"""Checks a WoW addon and builds its release. The same file is used in KeepAlive and WTFAY.

    python .github/release.py check           everything a release needs (needs: pip install lupa)
    python .github/release.py build <folder>  the zip for players and notes.md, the changelog of this version

The version in the .toc decides. .github/workflows/release.yml releases it once it is new on main.
"""
import pathlib
import re
import subprocess
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]


def fail(message):
    sys.exit(f"Not ready for release: {message}")


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def git(*args):
    run = subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True, text=True, encoding="utf-8")
    return run.stdout.splitlines()


TOCS = sorted(ROOT.glob("*.toc"))
if len(TOCS) != 1:
    fail(f"expected one .toc file, found {len(TOCS)}")
NAME = TOCS[0].stem
TOC = read(TOCS[0].name)


def field(name):
    found = re.search(rf"^## {re.escape(name)}:[ \t]*(\S.*?)[ \t]*$", TOC, re.M)
    return found.group(1) if found else fail(f"no '## {name}:' in {TOCS[0].name}")


VERSION = field("Version")


def numbers(version):
    return tuple(int(part) for part in version.split("."))


def notes():
    """The part of CHANGELOG.md about this version, without its heading."""
    parts = re.split(r"^## v(\S+)[^\n]*\n", read("CHANGELOG.md"), flags=re.M)
    sections = list(zip(parts[1::2], parts[2::2]))
    if not sections or sections[0][0] != VERSION:
        fail(f"CHANGELOG.md must start with '## v{VERSION}'")
    return sections[0][1].strip() or fail(f"the changelog of v{VERSION} is empty")


def loaded():
    lines = [line.strip().replace("\\", "/") for line in TOC.splitlines()]
    return [line for line in lines if line and not line.startswith("#")]


def package():
    """The files players get: what is in git, without the ignore list of .pkgmeta (CurseForge uses the same list)."""
    block = re.search(r"^ignore:\s*\n((?:[ \t]+-[^\n]*\n?)+)", read(".pkgmeta"), re.M)
    ignore = [line.split("-", 1)[1].strip().strip("\"'") for line in block.group(1).splitlines()] if block else []
    files = [f for f in git("-c", "core.quotepath=off", "ls-files")
             if not any(f == i or f.startswith(i.rstrip("/") + "/") for i in ignore)]
    return [f for f in files if f != ".pkgmeta"]


def check():
    if not re.fullmatch(r"\d+\.\d+\.\d+", VERSION):
        fail(f"version '{VERSION}' is not like 1.2.3")
    field("Interface")
    if not field("X-Curse-Project-ID").isdigit():
        fail("X-Curse-Project-ID is not a number")
    if f"package-as: {NAME}" not in read(".pkgmeta").splitlines():
        fail(f".pkgmeta needs 'package-as: {NAME}'")
    notes()

    tags = [t[1:] for t in git("tag", "--list", "v*") if re.fullmatch(r"v\d+\.\d+\.\d+", t)]
    newest = max(tags, key=numbers, default=None)
    if newest and numbers(VERSION) < numbers(newest):
        fail(f"version {VERSION} is older than the released {newest}")

    files, code = package(), loaded()
    for f in code + [TOCS[0].name, "LICENSE"]:
        if f not in files:
            fail(f"{f} is missing in the package (not in git, or on the ignore list)")
    for f in files:
        if f.startswith(".") or f.endswith((".py", ".sh", ".yml")):
            fail(f"{f} is for development only, add it to the ignore list in .pkgmeta")
        if f.endswith(".lua") and f not in code:
            fail(f"{f} is not in the .toc, the game would not load it")

    # Compiled by the Lua version of the game, which also finds a file with more than 200 locals.
    from lupa.lua51 import LuaRuntime
    compile_lua = LuaRuntime().eval("function(s, n) local f, e = loadstring(s, n) return f and '' or e end")
    for f in (f for f in files if f.endswith(".lua")):
        source = read(f)
        error = compile_lua(source, "@" + f)
        if error:
            fail(error)
        # Copies of the version: a constant, or a banner in the first lines.
        copies = re.findall(r'\bADDON_VERSION\s*=\s*"([^"]+)"', source)
        copies += re.findall(r"\bv(\d+\.\d+\.\d+)\b", "\n".join(source.splitlines()[:5]))
        for copy in copies:
            if copy != VERSION:
                fail(f"{f} says version {copy}, the .toc says {VERSION}")
    print(f"{NAME} {VERSION}: ready, {len(files)} files for players")


def build(folder):
    folder = pathlib.Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f"{NAME}-v{VERSION}.zip"
    if target.exists():
        fail(f"{target} exists already")
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for f in package():
            z.write(ROOT / f, f"{NAME}/{f}")
    (folder / "notes.md").write_text(notes() + "\n", encoding="utf-8")
    print(target)


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        check()
    elif sys.argv[1:] == ["version"]:
        print(VERSION)
    elif len(sys.argv) == 3 and sys.argv[1] == "build":
        build(sys.argv[2])
    else:
        sys.exit(__doc__)
