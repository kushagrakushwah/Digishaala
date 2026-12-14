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
import hashlib
import os
import re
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


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


_REWRITE_DUP_RE = re.compile(
    r"^(?:kvs|cbse|biharboard)/(?:teacher|student)/(assets|downloads)/(.+)$"
)


def is_redundant_mirror(rel_path: str, abs_path: str, root_hashes: dict[str, str]) -> bool:
    """Skip board-local assets/downloads copies identical to root /assets or /downloads
    because Cloudflare _redirects serves them with HTTP 200 from one shared cache entry."""
    m = _REWRITE_DUP_RE.match(rel_path)
    if not m:
        return False
    # Only teacher/downloads is rewritten in _redirects; assets covers both teacher & student.
    bucket, splat = m.group(1), m.group(2)
    if bucket == "downloads" and "/student/" in rel_path:
        return False
    canonical = f"{bucket}/{splat}"
    if canonical not in root_hashes:
        return False
    return sha256_file(abs_path) == root_hashes[canonical]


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
    deduped = 0
    deduped_bytes = 0
    total_raw = 0
    largest = ("", 0)
    oversized = []

    # Pre-hash canonical root /assets and /downloads files for safe deduplication
    root_hashes: dict[str, str] = {}
    for bucket in ("assets", "downloads"):
        bdir = os.path.join(REPO_ROOT, bucket)
        if not os.path.isdir(bdir):
            continue
        for cur_root, _, filenames in os.walk(bdir):
            for fn in filenames:
                fp = os.path.join(cur_root, fn)
                rp = os.path.relpath(fp, REPO_ROOT).replace("\\", "/")
                root_hashes[rp] = sha256_file(fp)

    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for cur_root, dirnames, filenames in os.walk(REPO_ROOT):
            dirnames[:] = sorted(d for d in dirnames if d not in EXCLUDE_DIRS)
            for fn in sorted(filenames):
                abs_p = os.path.join(cur_root, fn)
                rel_p = os.path.relpath(abs_p, REPO_ROOT).replace("\\", "/")
                if not should_include(rel_p):
                    continue
                size = os.path.getsize(abs_p)
                if is_redundant_mirror(rel_p, abs_p, root_hashes):
                    deduped += 1
                    deduped_bytes += size
                    continue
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
    print(f"  Runtime files : {count} (deduplicated {deduped} redundant copies, saved {deduped_bytes/(1024*1024):.2f} MB)")
    print(f"  Uncompressed  : {raw_mb:.2f} MB")
    print(f"  Zip size      : {zip_mb:.2f} MB")
    print(f"  Largest file  : {largest[0]} ({max_mb:.2f} MB / 25.00 MiB CF limit)")
    print("  Integrity     : testzip=OK, git entries=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
