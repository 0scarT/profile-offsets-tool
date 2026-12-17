"""Build the zip to upload to https://plugins.qgis.org.

Usage (from anywhere):  python scripts/build_zip.py
Output:                 dist/profile_offsets_tool-<version>.zip

Only files tracked by git are packaged, so caches, drafts and other local
files never end up in the upload. Commit your changes before building.
"""

import configparser
import subprocess
import sys
import zipfile
from pathlib import Path

PLUGIN_FOLDER = "profile_offsets_tool"

# Tracked paths that are for development only, not for the plugin package.
EXCLUDE_PREFIXES = (
    ".gitignore",
    "scripts/",
    "tests/",
    "icons/drafts/",
    "dist/",
)

root = Path(__file__).resolve().parent.parent

meta = configparser.ConfigParser()
meta.read(root / "metadata.txt", encoding="utf-8")
version = meta["general"]["version"]

dirty = subprocess.run(
    ["git", "status", "--porcelain", "--untracked-files=no"],
    cwd=root, capture_output=True, text=True, check=True,
).stdout.strip()
if dirty:
    print("Warning: uncommitted changes; the zip contains the working-tree "
          "version of tracked files:\n" + dirty, file=sys.stderr)

files = subprocess.run(
    ["git", "ls-files", "-z"],
    cwd=root, capture_output=True, text=True, check=True,
).stdout.split("\0")
files = sorted(
    f for f in files
    if f and not f.startswith(EXCLUDE_PREFIXES) and (root / f).is_file()
)

for required in ("metadata.txt", "__init__.py", "LICENSE"):
    if required not in files:
        sys.exit(f"Error: required file {required} is not tracked in git")

out = root / "dist" / f"{PLUGIN_FOLDER}-{version}.zip"
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
    for f in files:
        zf.write(root / f, f"{PLUGIN_FOLDER}/{f}")

print(f"Wrote {out} ({len(files)} files, {out.stat().st_size / 1e6:.1f} MB)")
