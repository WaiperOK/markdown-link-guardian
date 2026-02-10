from __future__ import annotations

import argparse
import sys

from .checker import find_broken_links


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="markdown-local-link-checker")
    p.add_argument("path", help="Markdown file or directory")
    ns = p.parse_args(argv)

    broken = find_broken_links(ns.path)
    if not broken:
        sys.stdout.write("OK: no broken local links found\n")
        return 0

    for b in broken:
        sys.stdout.write(f"{b.markdown_file}: {b.link}\n")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
