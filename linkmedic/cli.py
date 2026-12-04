"""Usage: link-medic <path> [--json]"""
from __future__ import annotations

import argparse
import json
import os

from . import __version__
from .core import scan_tree


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="link-medic", description=__doc__)
    parser.add_argument("path", nargs="?", default=os.getcwd())
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    args = parser.parse_args(argv)
    files, broken = scan_tree(args.path)
    if args.json:
        print(json.dumps({"files_scanned": len(files),
                          "broken": [{"file": b.file, "line": b.line, "target": b.target} for b in broken]}, indent=2))
    else:
        for b in broken:
            print(f"{b.file}:{b.line} -> {b.target} (missing)")
        print(f"Scanned {len(files)} markdown files, {len(broken)} broken local links")
    return 1 if broken else 0


if __name__ == "__main__":
    raise SystemExit(main())
