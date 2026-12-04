"""Scan markdown files for relative links whose targets do not exist."""
from __future__ import annotations

import os
import re
import urllib.parse
from dataclasses import dataclass

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist"}


@dataclass
class Broken:
    file: str
    line: int
    target: str


def is_local(target: str) -> bool:
    if target.startswith(("#", "mailto:", "tel:")):
        return False
    parsed = urllib.parse.urlparse(target)
    return not parsed.scheme and not target.startswith("//")


def scan_file(path: str) -> list[Broken]:
    broken = []
    base = os.path.dirname(os.path.abspath(path))
    with open(path, encoding="utf-8", errors="ignore") as fh:
        for i, line in enumerate(fh, 1):
            for m in LINK_RE.finditer(line):
                target = m.group(1).strip("<>")
                if not is_local(target):
                    continue
                rel = urllib.parse.unquote(urllib.parse.urlparse(target).path)
                if rel and not os.path.exists(os.path.normpath(os.path.join(base, rel))):
                    broken.append(Broken(path, i, target))
    return broken


def scan_tree(root: str) -> tuple[list[str], list[Broken]]:
    files, broken = [], []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in filenames:
            if f.lower().endswith((".md", ".markdown")):
                p = os.path.join(dirpath, f)
                files.append(p)
                broken.extend(scan_file(p))
    return files, broken
