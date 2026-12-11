#!/usr/bin/env python3
"""Read-only forensic auditor for messy course directories.

Inspects root files, ZIP contents (handling Windows GB18030/UTF-8 names),
DOCX text vs embedded-image density, and PDF text length plus font color specs.
Requires only Python 3 stdlib and optional poppler-utils (pdfinfo/pdftotext/pdftohtml).
"""

import collections
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile

NOISE_PATTERNS = (
    "__MACOSX",
    ".DS_Store",
    "查重",
    "PaperYY",
    "PaperGe",
    "~WRL",
    ".tmp",
)

DOCX_NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def decode_zip_name(info: zipfile.ZipInfo) -> str:
    if info.flag_bits & 0x800:
        return info.filename
    try:
        raw = info.filename.encode("cp437")
        for enc in ("gb18030", "utf-8"):
            try:
                return raw.decode(enc)
            except UnicodeDecodeError:
                pass
    except Exception:
        pass
    return info.filename


def inspect_docx(path: str) -> dict:
    with zipfile.ZipFile(path, "r") as zf:
        media = [n for n in zf.namelist() if n.startswith("word/media/")]
        root = ET.fromstring(zf.read("word/document.xml"))
        paras = [
            "".join(t.text for t in p.findall(".//w:t", DOCX_NS) if t.text).strip()
            for p in root.findall(".//w:p", DOCX_NS)
        ]
        paras = [p for p in paras if p]
    return {
        "paragraphs": len(paras),
        "chars": sum(len(p) for p in paras),
        "images": len(media),
        "sample": paras[0][:80] if paras else "",
    }


def inspect_pdf(path: str) -> dict:
    out = {"pages": "?", "chars": "?", "colors": []}
    if shutil.which("pdfinfo"):
        res = subprocess.run(["pdfinfo", path], capture_output=True, text=True)
        m = re.search(r"Pages:\s+(\d+)", res.stdout)
        if m:
            out["pages"] = int(m.group(1))
    if shutil.which("pdftotext"):
        res = subprocess.run(["pdftotext", path, "-"], capture_output=True)
        out["chars"] = len(res.stdout.decode("utf-8", errors="replace").strip())
    if shutil.which("pdftohtml"):
        res = subprocess.run(
            ["pdftohtml", "-i", "-xml", "-f", "1", "-l", "5", "-stdout", path],
            capture_output=True,
        )
        xml_txt = res.stdout.decode("utf-8", errors="replace")
        colors = sorted(set(re.findall(r'color="(#[0-9a-fA-F]{6})"', xml_txt)))
        out["colors"] = [c for c in colors if c.lower() not in ("#000000", "#ffffff")]
    return out


def inspect_zip(path: str) -> dict:
    folders = collections.Counter()
    noise_count = 0
    real_count = 0
    with zipfile.ZipFile(path, "r") as zf:
        for info in zf.infolist():
            name = decode_zip_name(info)
            if info.is_dir():
                continue
            if any(pat in name for pat in NOISE_PATTERNS):
                noise_count += 1
                continue
            real_count += 1
            parts = name.split("/")
            bucket = "/".join(parts[:3]) if len(parts) > 3 else "/".join(parts[:-1])
            folders[bucket] += 1
    return {
        "real_files": real_count,
        "noise_files": noise_count,
        "folders": dict(sorted(folders.items())),
    }


def main() -> int:
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    if not os.path.isdir(target):
        print(f"Directory not found: {target}", file=sys.stderr)
        return 1

    print(f"=== Course Workspace Audit: {os.path.abspath(target)} ===")
    entries = sorted(os.listdir(target))
    for name in entries:
        if name.startswith("."):
            continue
        full = os.path.join(target, name)
        if not os.path.isfile(full):
            continue
        size_mb = os.path.getsize(full) / (1024 * 1024)
        ext = os.path.splitext(name)[1].lower()
        print(f"\n[FILE] {name} ({size_mb:.2f} MB)")
        if ext == ".docx":
            info = inspect_docx(full)
            density = info["chars"] / max(1, info["images"])
            flag = " [IMAGE-HEAVY]" if info["images"] >= 30 and density < 300 else ""
            print(
                f"  DOCX: {info['chars']} chars, {info['paragraphs']} paras, "
                f"{info['images']} images{flag}"
            )
            if info["sample"]:
                print(f"  First line: {info['sample']}")
        elif ext == ".pdf":
            info = inspect_pdf(full)
            scan_flag = " [SCANNED?]" if isinstance(info["chars"], int) and info["chars"] < 300 else ""
            color_note = f", accent colors: {', '.join(info['colors'])}" if info["colors"] else ""
            print(f"  PDF: {info['pages']} pages, {info['chars']} chars{color_note}{scan_flag}")
        elif ext == ".zip":
            info = inspect_zip(full)
            print(f"  ZIP: {info['real_files']} signal files, {info['noise_files']} noise/plagiarism files")
            for folder, count in info["folders"].items():
                print(f"    - {folder}: {count} files")
        elif ext in (".txt", ".md"):
            with open(full, "r", encoding="utf-8", errors="replace") as f:
                txt = f.read()
            print(f"  TEXT: {len(txt)} chars, {len(txt.splitlines())} lines")

    print("\n=== Local Tooling Check ===")
    for tool in ("pdftohtml", "pdftotext", "pdfinfo", "libreoffice", "git", "node", "npx"):
        print(f"  {tool:12s}: {'OK' if shutil.which(tool) else 'MISSING'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
