"""Check the facts file and the pages that rely on it.

* every fact has id, fact, source (https) and a last_checked date;
* warn at 90 days since last_checked, fail at 180;
* every id a page lists in its front matter `facts:` exists;
* every fact marked `status: to-verify` is listed, so nobody forgets it.

    python scripts/check_facts.py [--today 2027-06-01]
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
WARN_DAYS, FAIL_DAYS = 90, 180


def main(today: date) -> int:
    facts = yaml.safe_load((ROOT / "data" / "regulations.yml").read_text(encoding="utf-8"))
    errors: list[str] = []
    ids: set[str] = set()
    for f in facts:
        fid = f.get("id", "?")
        if fid in ids:
            errors.append(f"{fid}: duplicate id")
        ids.add(fid)
        for key in ("fact", "source", "last_checked"):
            if not f.get(key):
                errors.append(f"{fid}: no {key}")
        if not str(f.get("source", "")).startswith("https://"):
            errors.append(f"{fid}: source is not an https link")
        checked = f.get("last_checked")
        if isinstance(checked, date):
            days = (today - checked).days
            if days >= FAIL_DAYS:
                errors.append(f"{fid}: last checked {days} days ago")
            elif days >= WARN_DAYS:
                print(f"warn: {fid} last checked {days} days ago")
        if f.get("status") == "to-verify":
            print(f"to verify: {fid}")
    for page in sorted((ROOT / "docs").rglob("*.md")):
        m = re.search(r"^facts: \[(.*)\]\s*$", page.read_text(encoding="utf-8"), re.M)
        for fid in (x.strip() for x in (m.group(1).split(",") if m else []) if x.strip()):
            if fid not in ids:
                errors.append(f"{page.relative_to(ROOT)}: unknown fact {fid!r}")
    for e in errors:
        print(f"error: {e}")
    print(f"{len(facts)} facts, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--today", type=date.fromisoformat, default=date.today())
    sys.exit(main(parser.parse_args().today))
