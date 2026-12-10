#!/usr/bin/env python3
"""
Compile Principal & Teacher CPD Certificate records from an Excel (.xlsx) workbook
into compact `cpd-certificates-data.js` and sync across all DigiShaala mirrors.

Zero third-party Python dependencies required (parses OOXML directly via zipfile + xml.etree).

Usage:
    python scripts/build_certificates.py --xlsx "Principal_and_Teacher_CPD_Certificate.xlsx"
"""

from __future__ import annotations

import argparse
from datetime import datetime, timedelta
import json
import os
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DIGISHAALA_TARGETS = [
    os.path.join(REPO_ROOT, "assets", "cpd-certificates-data.js"),
    os.path.join(REPO_ROOT, "kvs", "teacher", "assets", "cpd-certificates-data.js"),
    os.path.join(REPO_ROOT, "kvs", "principal", "cpd-certificates-data.js"),
]


def format_excel_date(val: object) -> str:
    if val is None:
        return ""
    s = str(val).strip()
    if not s:
        return ""
    try:
        num = float(s)
        dt = datetime(1899, 12, 30) + timedelta(days=num)
        return dt.strftime("%d-%b-%Y")
    except ValueError:
        return s


def norm_region(val: object) -> str:
    s = " ".join(str(val or "").split()).strip()
    return s.title() if s else ""


def parse_xlsx(path: str) -> dict[str, list[dict[str, str]]]:
    ns = {"a": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    out: dict[str, list[dict[str, str]]] = {}
    with zipfile.ZipFile(path, "r") as z:
        sst: list[str] = []
        if "xl/sharedStrings.xml" in z.namelist():
            sroot = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in sroot.findall("a:si", ns):
                sst.append(
                    "".join(
                        t.text or ""
                        for t in si.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t")
                    )
                )
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        rmap = {r.attrib["Id"]: r.attrib["Target"] for r in rels}

        for sh in wb.findall(".//a:sheet", ns):
            sname = sh.attrib["name"]
            rid = sh.attrib["{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"]
            target = "xl/" + rmap[rid].lstrip("/")
            if target.startswith("xl/xl/"):
                target = target[3:]
            ws_root = ET.fromstring(z.read(target))
            rows = []
            for row in ws_root.findall(".//a:sheetData/a:row", ns):
                rd: dict[str, str] = {}
                for c in row.findall("a:c", ns):
                    col = "".join(ch for ch in c.attrib.get("r", "") if ch.isalpha())
                    t = c.attrib.get("t", "")
                    v = c.find("a:v", ns)
                    is_el = c.find("a:is", ns)
                    val = ""
                    if t == "s" and v is not None:
                        val = sst[int(v.text)]
                    elif t == "inlineStr" and is_el is not None:
                        val = "".join(
                            x.text or ""
                            for x in is_el.iter(
                                "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t"
                            )
                        )
                    elif v is not None:
                        val = v.text or ""
                    rd[col] = (
                        " ".join(str(val).split())
                        if isinstance(val, str)
                        else (str(val) if val is not None else "")
                    )
                if any(str(v).strip() != "" for v in rd.values()):
                    rows.append(rd)
            out[sname] = rows[1:]
    return out


def build_payload(xlsx_path: str, updated_at: str) -> tuple[str, dict[str, object]]:
    sheets = parse_xlsx(xlsx_path)
    if "Principal" not in sheets or "Teacher" not in sheets:
        raise ValueError(f"Workbook must contain 'Principal' and 'Teacher' tabs. Found: {list(sheets.keys())}")

    links: list[str] = []
    link_map: dict[str, str] = {}

    def encode_link(raw: str) -> str:
        u = str(raw or "").strip()
        if not u:
            return ""
        if u == "Yet to Dispatch":
            return "!"
        prefix = "https://portal.itscredible.com/i/preview?key="
        if u.startswith(prefix):
            return "~" + u[len(prefix):]
        if u not in link_map:
            link_map[u] = "@" + str(len(links))
            links.append(u)
        return link_map[u]

    def pack_sheet(raw_rows: list[dict[str, str]]):
        packed = []
        issued = 0
        pending = 0
        yet_to_dispatch = 0
        for r in raw_rows:
            name = r.get("A", "").strip()
            branch = r.get("B", "").strip()
            kv = str(r.get("C", "")).strip()
            reg = norm_region(r.get("D", ""))
            cpd_raw = str(r.get("E", "")).strip()
            cpd: int | str = int(cpd_raw) if cpd_raw.isdigit() else cpd_raw
            batch_raw = str(r.get("F", "")).strip()
            batch: int | str = int(batch_raw) if batch_raw.isdigit() else batch_raw
            bdate = format_excel_date(r.get("G", ""))
            tok = encode_link(r.get("I", ""))
            if tok.startswith("~") or tok.startswith("@"):
                issued += 1
            elif tok == "!":
                yet_to_dispatch += 1
            else:
                pending += 1
            packed.append([name, branch, kv, reg, cpd, batch, bdate, tok])
        return packed, issued, yet_to_dispatch, pending

    p_rows, p_issued, p_ytd, p_pend = pack_sheet(sheets["Principal"])
    t_rows, t_issued, t_ytd, t_pend = pack_sheet(sheets["Teacher"])

    meta: dict[str, object] = {
        "sourceFile": os.path.basename(xlsx_path),
        "updatedAt": updated_at,
        "principalTotal": len(p_rows),
        "principalIssued": p_issued,
        "principalPending": p_ytd + p_pend,
        "teacherTotal": len(t_rows),
        "teacherIssued": t_issued,
        "teacherYetToDispatch": t_ytd,
        "teacherBlankPending": t_pend,
        "teacherPending": t_ytd + t_pend,
        "principalKVs": len({r[2] for r in p_rows if r[2]}),
        "teacherKVs": len({r[2] for r in t_rows if r[2]}),
    }

    js_payload = (
        f"/* Auto-generated from {os.path.basename(xlsx_path)} */\n"
        "(function(global){\n"
        "  var LINKS = " + json.dumps(links, ensure_ascii=False, separators=(",", ":")) + ";\n"
        "  var META = " + json.dumps(meta, ensure_ascii=False, separators=(",", ":")) + ";\n"
        "  var PRINCIPAL = " + json.dumps(p_rows, ensure_ascii=False, separators=(",", ":")) + ";\n"
        "  var TEACHER = " + json.dumps(t_rows, ensure_ascii=False, separators=(",", ":")) + ";\n"
        "  function resolveUrl(tok){\n"
        "    if(!tok) return '';\n"
        "    if(tok.charAt(0)==='~') return 'https://portal.itscredible.com/i/preview?key=' + tok.slice(1);\n"
        "    if(tok.charAt(0)==='@') return LINKS[parseInt(tok.slice(1),10)] || '';\n"
        "    if(tok==='!') return '';\n"
        "    return tok;\n"
        "  }\n"
        "  function resolveStatus(tok){\n"
        "    if(!tok) return 'Pending';\n"
        "    if(tok==='!') return 'Yet to Dispatch';\n"
        "    return 'Dispatched';\n"
        "  }\n"
        "  global.CPD_CERTIFICATES_DATA = {\n"
        "    meta: META,\n"
        "    links: LINKS,\n"
        "    principal: PRINCIPAL,\n"
        "    teacher: TEACHER,\n"
        "    resolveUrl: resolveUrl,\n"
        "    resolveStatus: resolveStatus\n"
        "  };\n"
        "})(typeof window !== 'undefined' ? window : globalThis);\n"
    )
    return js_payload, meta


def main() -> int:
    parser = argparse.ArgumentParser(description="Build cpd-certificates-data.js from Excel.")
    parser.add_argument("--xlsx", required=True, help="Path to Principal & Teacher CPD Certificate .xlsx")
    parser.add_argument(
        "--updated-at",
        default=datetime.now().strftime("%d %b %Y"),
        help="Display update date string stored in META (e.g. '10 Dec 2026')",
    )
    parser.add_argument(
        "--sync-workspace",
        action="store_true",
        help="Also copy to sibling legacy workspace portals if executed from parent Adobeintern repo",
    )
    args = parser.parse_args()

    js_payload, meta = build_payload(args.xlsx, args.updated_at)

    targets = list(DIGISHAALA_TARGETS)
    if args.sync_workspace:
        parent = os.path.dirname(REPO_ROOT)
        for rel in [
            "principal/cpd-certificates-data.js",
            "dashboard/principal/cpd-certificates-data.js",
            "kvspdashboard/cpd-certificates-data.js",
            "dashboard/assets/cpd-certificates-data.js",
            "dashboard/teacher/assets/cpd-certificates-data.js",
        ]:
            cand = os.path.join(parent, rel.replace("/", os.sep))
            if os.path.isdir(os.path.dirname(cand)):
                targets.append(cand)

    first = targets[0]
    os.makedirs(os.path.dirname(first), exist_ok=True)
    with open(first, "w", encoding="utf-8") as f:
        f.write(js_payload)
    for tp in targets[1:]:
        os.makedirs(os.path.dirname(tp), exist_ok=True)
        shutil.copy2(first, tp)

    node = shutil.which("node")
    if node:
        subprocess.run([node, "--check", first], check=True)

    print(f"Compiled {len(js_payload):,} bytes across {len(targets)} target files.")
    print("META:", json.dumps(meta, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
