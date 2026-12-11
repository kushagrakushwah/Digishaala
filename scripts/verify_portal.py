#!/usr/bin/env python3
"""
DigiShaala Repository & Portal Verification Suite.

Validates:
1. Required portal entrypoints and Cloudflare configuration files (_headers, _redirects).
2. JSON files (data/content.json, package.json).
3. Synced mirror hash parity inside DigiShaala (certificates JS, DCAIS data JS, 11 CPD PDFs).
4. Local relative asset references across all HTML portals.
5. JavaScript syntax across standalone .js files and every inline <script> block via Node.js.
6. Dataset sanity counts for KVS_DATA, CPD_CERTIFICATES_DATA, and DCAIS_DATA.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HTML_FILES = [
    "index.html",
    "404.html",
    "kvs/index.html",
    "kvs/student/index.html",
    "kvs/teacher/index.html",
    "kvs/principal/index.html",
    "cbse/index.html",
    "cbse/student/index.html",
    "cbse/teacher/index.html",
    "biharboard/index.html",
    "biharboard/student/index.html",
    "biharboard/teacher/index.html",
]

JS_FILES = [
    "js/app.js",
    "js/data.js",
    "js/student.js",
    "js/teacher.js",
    "assets/cpd-certificates-data.js",
    "cbse/dcais-data.js",
    "cbse/student/dcais-data.js",
    "kvs/teacher/assets/cpd-certificates-data.js",
    "kvs/principal/app.js",
    "kvs/principal/data.js",
    "kvs/principal/cpd-certificates-data.js",
]

MIRROR_GROUPS = [
    [
        "assets/cpd-certificates-data.js",
        "kvs/teacher/assets/cpd-certificates-data.js",
        "kvs/principal/cpd-certificates-data.js",
    ],
    [
        "cbse/dcais-data.js",
        "cbse/student/dcais-data.js",
    ],
    [
        "assets/bihar-board-logo.png",
        "biharboard/assets/bihar-board-logo.png",
        "biharboard/student/assets/bihar-board-logo.png",
        "biharboard/teacher/assets/bihar-board-logo.png",
    ],
]

EXPECTED_CPDS = [f"CPD-{i:02d}.pdf" for i in range(1, 11)] + ["CPD-L.pdf"]
CPD_DIRS = [
    "assets/cpd",
    "kvs/teacher/assets/cpd",
    "cbse/teacher/assets/cpd",
    "biharboard/teacher/assets/cpd",
]


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check_core_files() -> None:
    required = HTML_FILES + [
        "_headers",
        "_redirects",
        "data/content.json",
        "package.json",
        "README.md",
        ".gitattributes",
    ]
    missing = [rel for rel in required if not os.path.isfile(os.path.join(ROOT, rel))]
    assert not missing, f"Missing required repository files: {missing}"
    print(f"[OK] Core files present ({len(required)} verified)")


def check_json_files() -> None:
    for rel, enc in [("data/content.json", "utf-8-sig"), ("package.json", "utf-8")]:
        fp = os.path.join(ROOT, rel)
        with open(fp, "r", encoding=enc) as f:
            json.load(f)
    print("[OK] JSON files valid (data/content.json, package.json)")


def check_cloudflare_configs() -> None:
    with open(os.path.join(ROOT, "_redirects"), "r", encoding="utf-8") as f:
        lines = [ln.strip() for ln in f if ln.strip() and not ln.strip().startswith("#")]
    assert len(lines) >= 10, f"_redirects has unexpectedly few rules ({len(lines)})"
    for ln in lines:
        parts = ln.split()
        assert len(parts) == 3 and parts[2] in {"200", "301", "302"}, f"Invalid _redirects rule: {ln}"

    with open(os.path.join(ROOT, "_headers"), "r", encoding="utf-8") as f:
        headers_txt = f.read()
    for required_hdr in ["X-Frame-Options:", "X-Content-Type-Options:", "Cache-Control:"]:
        assert required_hdr in headers_txt, f"_headers missing header: {required_hdr}"
    print(f"[OK] Cloudflare _redirects ({len(lines)} rules) & _headers valid")


def check_bihar_board_boundaries() -> None:
    bseb_htmls = [
        "biharboard/index.html",
        "biharboard/student/index.html",
        "biharboard/teacher/index.html",
    ]
    for rel in bseb_htmls:
        with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as f:
            txt = f.read()
        assert "dcais" not in txt.lower(), f"Unexpected DCAIS reference inside {rel}"
    print("[OK] Bihar Board DCAIS-exclusion boundary verified (0 DCAIS hits across 3 portals)")


def check_mirrors() -> None:
    for group in MIRROR_GROUPS:
        hashes = [(rel, sha256_file(os.path.join(ROOT, rel))) for rel in group]
        base_rel, base_hash = hashes[0]
        for rel, h in hashes[1:]:
            assert h == base_hash, f"Mirror drift detected: {rel} != {base_rel}"
    print(f"[OK] Mirror parity verified ({len(MIRROR_GROUPS)} shared JS groups)")

    for fn in EXPECTED_CPDS:
        cpd_hashes = []
        for d in CPD_DIRS:
            fp = os.path.join(ROOT, d, fn)
            assert os.path.isfile(fp) and os.path.getsize(fp) > 1000, f"Missing/corrupt PDF: {d}/{fn}"
            cpd_hashes.append((d, sha256_file(fp)))
        base_d, base_h = cpd_hashes[0]
        for d, h in cpd_hashes[1:]:
            assert h == base_h, f"CPD PDF mismatch for {fn}: {d} != {base_d}"
    print(f"[OK] CPD PDF parity verified ({len(EXPECTED_CPDS)} PDFs x {len(CPD_DIRS)} dirs)")


def check_html_and_js() -> None:
    node = shutil.which("node")
    assert node, "Node.js is required to syntax-check JS files and inline portal scripts"

    missing_refs = []
    inline_script_count = 0

    for rel in HTML_FILES:
        full = os.path.join(ROOT, rel)
        base_dir = os.path.dirname(full)
        with open(full, "r", encoding="utf-8") as f:
            html = f.read()

        # Verify static relative href/src references to local assets, scripts, stylesheets, downloads
        for m in re.finditer(
            r"""(?:src|href)=["']((?:assets|downloads|css|js)/[^"'#?{}<>+\s]+|(?:styles\.css|app\.js|data\.js|dcais-data\.js|cpd-certificates-data\.js)(?:\?[^"']*)?)["']""",
            html,
        ):
            ref = m.group(1).split("?", 1)[0]
            target = os.path.join(base_dir, ref.replace("/", os.sep))
            if not os.path.exists(target):
                missing_refs.append((rel, ref))

        scripts = re.findall(r"<script(?:\s+[^>]*)?>(.*?)</script>", html, flags=re.S | re.I)
        for idx, sc in enumerate(scripts):
            if not sc.strip():
                continue
            inline_script_count += 1
            with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
                tf.write(sc)
                tf_path = tf.name
            try:
                res = subprocess.run([node, "--check", tf_path], capture_output=True, text=True)
                if res.returncode != 0:
                    raise AssertionError(f"JS syntax error in {rel} inline script #{idx}:\n{res.stderr}")
            finally:
                os.unlink(tf_path)

    assert not missing_refs, f"Missing local asset references: {missing_refs}"

    for js_rel in JS_FILES:
        res = subprocess.run([node, "--check", os.path.join(ROOT, js_rel)], capture_output=True, text=True)
        if res.returncode != 0:
            raise AssertionError(f"JS syntax error in {js_rel}:\n{res.stderr}")

    print(
        f"[OK] Asset refs & JS syntax verified ({len(HTML_FILES)} HTML files, "
        f"{inline_script_count} inline scripts, {len(JS_FILES)} standalone JS files)"
    )


def check_dataset_integrity() -> None:
    node = shutil.which("node")
    assert node, "Node.js required for dataset sanity checks"
    probe = r"""
const fs = require('fs'), vm = require('vm');
const certCtx = { window: {} };
vm.runInNewContext(fs.readFileSync('assets/cpd-certificates-data.js', 'utf8'), certCtx);
const cert = certCtx.window.CPD_CERTIFICATES_DATA;
if (!cert || !cert.principal.length || !cert.teacher.length) {
  throw new Error('Empty CPD_CERTIFICATES_DATA');
}
const dcCtx = { window: {} };
vm.runInNewContext(fs.readFileSync('cbse/dcais-data.js', 'utf8'), dcCtx);
const dc = dcCtx.window.DCAIS_DATA;
if (!dc || !dc.aimActivities || !dc.kaushalBodh) {
  throw new Error('Invalid DCAIS_DATA');
}
const kvsCode = fs.readFileSync('kvs/principal/data.js', 'utf8').replace('const KVS_DATA', 'var KVS_DATA');
const kvsCtx = {};
vm.runInNewContext(kvsCode, kvsCtx);
const kvs = kvsCtx.KVS_DATA;
if (!kvs || !kvs.REGIONS || !kvs.SCHOOLS || !Object.keys(kvs.SCHOOLS).length) {
  throw new Error('Invalid KVS_DATA');
}
console.log(JSON.stringify({
  principals: cert.principal.length,
  teachers: cert.teacher.length,
  kvsRegions: kvs.REGIONS.length,
  kvsSchools: Object.keys(kvs.SCHOOLS).length,
  aimTracks: Object.keys(dc.aimActivities).length,
}));
"""
    res = subprocess.run([node, "-e", probe], cwd=ROOT, capture_output=True, text=True)
    if res.returncode != 0:
        raise AssertionError(f"Dataset integrity check failed:\n{res.stderr}")
    stats = json.loads(res.stdout.strip())
    print(f"[OK] Dataset integrity verified: {stats}")


def main() -> int:
    check_core_files()
    check_json_files()
    check_cloudflare_configs()
    check_bihar_board_boundaries()
    check_mirrors()
    check_html_and_js()
    check_dataset_integrity()
    print("\nALL DIGISHAALA VERIFICATION CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except AssertionError as exc:
        print(f"\nVERIFICATION FAILED: {exc}", file=sys.stderr)
        sys.exit(1)
