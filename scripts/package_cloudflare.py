#!/usr/bin/env python3
"""
Package a clean DigiShaala static deployment bundle (`digishaala.zip`) for
Cloudflare Pages Direct Upload.

Excludes repository-only directories and governance files (.git/, .github/,
docs/, scripts/, *.md documentation, .gitignore, .gitattributes, .editorconfig,
package.json) while keeping every runtime HTML, CSS, JS, JSON, image, PDF,
Office workbook, and Cloudflare _redirects/_headers rule.

Also verifies Cloudflare Pages' 25 MiB per-file limit and runs `testzip()`.
"""

from __future__ import annotations

import argparse
import os
import sys
import zipfile

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_CF_FILE_BYTES = 25 * 1024 * 1024

EXCLUDE_DIRS = {".git", ".github", "docs", "scripts", "node_modules"}
EXCLUDE_FILES = {
    ".gitignore",
    ".gitattributes",
    ".editorconfig",
    ".DS_Store",
    "Thumbs.db",
    "desktop.ini",
    "package.json",
    "package-lock.json",
    "README.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
}


def should_include(rel_path: str) -> bool:
    parts = rel_path.split("/")
    if any(p in EXCLUDE_DIRS for p in parts[:-1]):
        return False
    if parts[-1] in EXCLUDE_FILES:
        return False
    if rel_path.endswith(".zip"):
        return False
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Build clean Cloudflare Pages deployment zip.")
    parser.add_argument(
        "--output",
        default=os.path.join(os.path.dirname(REPO_ROOT), "digishaala.zip"),
        help="Destination .zip path (defaults to ../digishaala.zip outside the repo)",
    )
    args = parser.parse_args()

    out_path = os.path.abspath(args.output)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    count = 0
    total_raw = 0
    largest = ("", 0)
    oversized = []

    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for cur_root, dirnames, filenames in os.walk(REPO_ROOT):
            dirnames[:] = sorted(d for d in dirnames if d not in EXCLUDE_DIRS)
            for fn in sorted(filenames):
                abs_p = os.path.join(cur_root, fn)
                rel_p = os.path.relpath(abs_p, REPO_ROOT).replace("\\", "/")
                if not should_include(rel_p):
                    continue
                size = os.path.getsize(abs_p)
                if size > MAX_CF_FILE_BYTES:
                    oversized.append((rel_p, size))
                if size > largest[1]:
                    largest = (rel_p, size)
                total_raw += size
                zf.write(abs_p, rel_p)
                count += 1

    if oversized:
        print(f"ERROR: Files exceed Cloudflare Pages 25 MiB per-file limit: {oversized}", file=sys.stderr)
        return 1

    with zipfile.ZipFile(out_path, "r") as zf:
        bad = zf.testzip()
        if bad is not None:
            print(f"ERROR: Zip integrity failure on entry: {bad}", file=sys.stderr)
            return 1
        names = zf.namelist()
        git_leak = [n for n in names if n == ".git" or n.startswith(".git/")]
        assert not git_leak, f".git metadata leaked into zip: {git_leak}"

    zip_mb = os.path.getsize(out_path) / (1024 * 1024)
    raw_mb = total_raw / (1024 * 1024)
    max_mb = largest[1] / (1024 * 1024)
    print(f"Packaged cleanly: {out_path}")
    print(f"  Runtime files : {count}")
    print(f"  Uncompressed  : {raw_mb:.2f} MB")
    print(f"  Zip size      : {zip_mb:.2f} MB")
    print(f"  Largest file  : {largest[0]} ({max_mb:.2f} MB / 25.00 MiB CF limit)")
    print("  Integrity     : testzip=OK, git entries=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
