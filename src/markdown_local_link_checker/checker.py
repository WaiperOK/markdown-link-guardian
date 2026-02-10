from __future__ import annotations

import os
import re
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote

_LINK_RE = re.compile(r"\]\(([^)]+)\)")


@dataclass(frozen=True)
class BrokenLink:
    markdown_file: str
    link: str


def _is_local_link(link: str) -> bool:
    l = link.strip()
    if not l:
        return False
    if l.startswith("#"):
        return False
    lowered = l.lower()
    for prefix in ("http://", "https://", "mailto:", "tel:", "javascript:"):
        if lowered.startswith(prefix):
            return False
    return True


def _iter_markdown_files(path: Path) -> list[Path]:
    if path.is_file():
        return [path]

    out: list[Path] = []
    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules", ".venv", "venv"}]
        for fn in files:
            if fn.lower().endswith((".md", ".markdown")):
                out.append(Path(root) / fn)
    return out


def find_broken_links(path: str) -> list[BrokenLink]:
    base = Path(path).resolve()
    broken: list[BrokenLink] = []

    for md in _iter_markdown_files(base):
        text = md.read_text(encoding="utf-8", errors="replace")
        for raw_link in _LINK_RE.findall(text):
            link = raw_link.strip().strip("<>").strip('"').strip("'")
            if not _is_local_link(link):
                continue

            file_part = link.split("#", 1)[0].strip()
            file_part = unquote(file_part)
            if not file_part:
                continue

            if file_part.startswith("/"):
                continue

            target = (md.parent / file_part).resolve()
            if not target.exists():
                broken.append(BrokenLink(markdown_file=str(md), link=link))

    return broken
