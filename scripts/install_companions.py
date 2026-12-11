#!/usr/bin/env python3
"""Safe zero-dependency installer for companion open-source Agent Skills.

Reads companions.json, shallow-clones each selected upstream repo into a temp
directory, extracts only declared skill subpaths, validates YAML frontmatter,
strips conflicting nested AGENTS.md/CLAUDE.md/GEMINI.md files, and preserves
upstream LICENSE files.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.dirname(SCRIPT_DIR)
MANIFEST_PATH = os.path.join(SKILL_ROOT, "companions.json")

STRIP_FILES = {"AGENTS.MD", "CLAUDE.MD", "GEMINI.MD", ".PRE-COMMIT-CONFIG.YAML", ".COMMITLINTRC.JSON"}
IGNORE_DIRS = {".git", ".github", "__pycache__", "node_modules"}


def has_valid_frontmatter(skill_md_path: str) -> bool:
    if not os.path.isfile(skill_md_path):
        return False
    txt = open(skill_md_path, encoding="utf-8", errors="replace").read()
    m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    if not m:
        return False
    fm = m.group(1)
    return bool(re.search(r"^name:\s*\S+", fm, re.M) and re.search(r"^description:\s*\S+", fm, re.M))


def copy_clean_skill(src_dir: str, repo_root: str, dest_dir: str) -> None:
    if os.path.exists(dest_dir):
        shutil.rmtree(dest_dir)

    def _ignore(directory, names):
        ignored = []
        for n in names:
            if n in IGNORE_DIRS or n.upper() in STRIP_FILES:
                ignored.append(n)
        return ignored

    shutil.copytree(src_dir, dest_dir, ignore=_ignore)

    # Ensure upstream LICENSE is carried into the installed skill directory
    has_lic = any("LICENSE" in f.upper() for f in os.listdir(dest_dir))
    if not has_lic:
        for cand in ("LICENSE", "LICENSE.md", "LICENSE.txt"):
            root_lic = os.path.join(repo_root, cand)
            if os.path.isfile(root_lic):
                shutil.copy2(root_lic, os.path.join(dest_dir, cand))
                break


def main() -> int:
    parser = argparse.ArgumentParser(description="Install companion Agent Skills from companions.json")
    parser.add_argument("--target", default=".agents/skills", help="Target skills directory (default: .agents/skills)")
    parser.add_argument("--mit-only", action="store_true", help="Only install skills with explicit MIT license")
    parser.add_argument("--recommended-only", action="store_true", help="Only install recommended core companions")
    parser.add_argument("--dry-run", action="store_true", help="Print planned actions without cloning or writing")
    args = parser.parse_args()

    if not os.path.isfile(MANIFEST_PATH):
        print(f"Manifest not found: {MANIFEST_PATH}", file=sys.stderr)
        return 1

    manifest = json.load(open(MANIFEST_PATH, encoding="utf-8"))
    companions = manifest.get("companions", [])
    selected = []
    for item in companions:
        if args.recommended_only and not item.get("recommended", False):
            continue
        if args.mit_only and item.get("license") != "MIT":
            continue
        selected.append(item)

    print(f"Selected {len(selected)}/{len(companions)} companion repositories -> target: {args.target}")
    for item in selected:
        warn = " [UPSTREAM-ONLY: no license file]" if item["license"] != "MIT" else ""
        print(f"  - {item['id']:26s} | {item['license']:10s} | {item['repo']} ({item['pinned_sha']}){warn}")

    if args.dry_run:
        print("\n[DRY-RUN] No files cloned or modified.")
        return 0

    os.makedirs(args.target, exist_ok=True)
    installed = 0
    with tempfile.TemporaryDirectory(prefix="adhd_cram_companions_") as tmp:
        for item in selected:
            clone_dir = os.path.join(tmp, item["id"])
            res = subprocess.run(
                ["git", "clone", "--depth", "1", item["repo"], clone_dir],
                capture_output=True,
                text=True,
            )
            if res.returncode != 0:
                print(f"[FAIL] clone {item['id']}: {res.stderr.strip()}", file=sys.stderr)
                continue
            pinned = item.get("pinned_sha", "").strip()
            if pinned:
                full_head = subprocess.run(
                    ["git", "-C", clone_dir, "rev-parse", "HEAD"],
                    capture_output=True,
                    text=True,
                ).stdout.strip()
                if not full_head.startswith(pinned):
                    # Fetch full history only when upstream HEAD moved past pinned_sha, then fail-closed if checkout fails
                    subprocess.run(["git", "-C", clone_dir, "fetch", "--unshallow"], capture_output=True, text=True)
                    co = subprocess.run(["git", "-C", clone_dir, "checkout", "--detach", pinned], capture_output=True, text=True)
                    if co.returncode != 0:
                        print(f"[SKIP] {item['id']}: failed to checkout pinned_sha {pinned} (HEAD={full_head[:10]})", file=sys.stderr)
                        continue
            for sub in item["skill_subpaths"]:
                src = clone_dir if sub == "." else os.path.join(clone_dir, sub)
                skill_md = os.path.join(src, "SKILL.md")
                if not has_valid_frontmatter(skill_md):
                    print(f"[SKIP] invalid or missing SKILL.md frontmatter: {item['id']}/{sub}")
                    continue
                folder_name = item["id"] if len(item["skill_subpaths"]) == 1 else f"{item['id']}--{os.path.basename(src)}"
                dest = os.path.join(args.target, folder_name)
                copy_clean_skill(src, clone_dir, dest)
                installed += 1
                print(f"[OK] installed {dest}")

    print(f"\nDone. Installed {installed} validated companion skills into {args.target}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
