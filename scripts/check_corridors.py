#!/usr/bin/env python3
"""Check that the corridor files only use facts already in this repo.

Checks:
1. Every source_file in corridors/corridors.json exists.
2. Every source_url (and source_urls_other) appears in the cited source_file.
3. Every number in a fact's claim appears in its source_file.
4. Every number and URL in corridors/corridor-guide.md appears in some
   repo file outside corridors/.

Standard library only. Run from the repo root:
    python3 scripts/check_corridors.py
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")
URL = re.compile(r"https?://[^\s)\]>|]+")


def numbers(text):
    """Number tokens, commas removed; drop bare 1-digit tokens like list markers."""
    out = set()
    for tok in NUM.findall(URL.sub(" ", text)):
        tok = tok.rstrip(",").replace(",", "")
        if tok:
            out.add(tok)
    return out


def source_numbers(text):
    return numbers(text) | {t.replace(",", "") for t in NUM.findall(text)}


def main():
    errors = []
    data = json.loads((ROOT / "corridors/corridors.json").read_text())
    facts = []
    for c in data["corridors"]:
        for g in c["groups"]:
            facts.extend(g["facts"])
    facts.extend(data.get("countywide_context", []))

    for f in facts:
        path = ROOT / f["source_file"]
        if not path.exists():
            errors.append(f"{f['id']}: missing source_file {f['source_file']}")
            continue
        src = path.read_text()
        urls = [f.get("source_url")] + f.get("source_urls_other", [])
        for u in filter(None, urls):
            if u not in src:
                errors.append(f"{f['id']}: URL not in {f['source_file']}: {u}")
        have = source_numbers(src)
        for n in numbers(f["claim"]):
            if n not in have:
                errors.append(f"{f['id']}: number {n} not in {f['source_file']}")

    for key in ("not_assigned_to_a_corridor", "held_back"):
        for item in data.get(key, []):
            if not (ROOT / item["source_file"]).exists():
                errors.append(f"{key}: missing source_file {item['source_file']}")

    repo_text = "\n".join(
        p.read_text()
        for p in ROOT.rglob("*.md")
        if "corridors" not in p.parts and ".git" not in p.parts
    )
    repo_nums = source_numbers(repo_text)
    guide = (ROOT / "corridors/corridor-guide.md").read_text()
    for u in set(URL.findall(guide)):
        if u not in repo_text:
            errors.append(f"guide: URL not found in repo: {u}")
    for n in numbers(guide):
        if n not in repo_nums:
            errors.append(f"guide: number {n} not found in repo")

    if errors:
        print("\n".join(errors))
        print(f"FAIL: {len(errors)} problem(s)")
        return 1
    print(f"OK: {len(facts)} facts and the guide match repo sources")
    return 0


if __name__ == "__main__":
    sys.exit(main())
