#!/usr/bin/env python3
"""Check Markdown links in README.md / RESUME.md.

Offline by default: relative links must exist on disk, anchors/mailto are
skipped, external URLs are listed only. With --external, external URLs are
HEAD-checked and failures exit non-zero. Stdlib only.
"""
from __future__ import annotations

import argparse
import re
import sys
import urllib.request
from pathlib import Path

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def extract(text):
    return LINK.findall(text)


def check_file(path: Path, external: bool = False) -> list:
    problems, root = [], path.parent
    for url in extract(path.read_text(encoding="utf-8")):
        if url.startswith(("#", "mailto:")):
            continue
        if url.startswith(("http://", "https://")):
            if external:
                req = urllib.request.Request(
                    url, method="HEAD", headers={"User-Agent": "link-check"})
                try:
                    with urllib.request.urlopen(req, timeout=15) as resp:
                        if resp.status >= 400:
                            problems.append(f"{path.name}: {url} -> {resp.status}")
                except Exception as exc:  # report, then fail
                    problems.append(f"{path.name}: {url} -> {type(exc).__name__}")
            continue
        target = url.split("#", 1)[0]
        if target and not (root / target).exists():
            problems.append(f"{path.name}: missing relative link target {url}")
    return problems


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--external", action="store_true")
    ap.add_argument("files", nargs="*", default=["README.md", "RESUME.md"])
    args = ap.parse_args(argv)
    problems = []
    for name in args.files:
        p = Path(name)
        if not p.is_file():
            problems.append(f"{p}: missing or unreadable input file")
            continue
        try:
            problems += check_file(p, external=args.external)
        except (OSError, UnicodeError) as exc:
            problems.append(f"{p}: cannot read input ({type(exc).__name__})")
    for problem in problems:
        print("BROKEN:", problem)
    print(f"checked {len(args.files)} file(s), {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
