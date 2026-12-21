#!/usr/bin/env python3
"""Build data/corpus.csv from the entries in README.md.

Uses only the Python standard library and the GitHub CLI (`gh`), which must be
installed and authenticated. For GitHub repository links, metadata is fetched
with `gh api repos/OWNER/NAME`; other links get empty GitHub columns.

Usage: python3 scripts/build_corpus.py [README.md] [data/corpus.csv]
"""

import csv
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENTRY = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\) - (?P<desc>.+)$")
SECTION = re.compile(r"^## (?P<title>.+)$")
REPO = re.compile(r"^https://github\.com/(?P<owner>[^/\s]+)/(?P<repo>[^/\s#?]+)/?$")
SKIP_SECTIONS = {"Contents", "Disclosure", "Contributing", "License"}
COLUMNS = [
    "section",
    "name",
    "url",
    "owner_repo",
    "stars",
    "license_spdx",
    "pushed_at",
    "archived",
    "description_from_github",
]


def parse_entries(readme):
    section = None
    for line in readme.read_text(encoding="utf-8").splitlines():
        m = SECTION.match(line)
        if m:
            section = m.group("title").strip()
            continue
        if section is None or section in SKIP_SECTIONS:
            continue
        m = ENTRY.match(line)
        if m:
            yield section, m.group("name"), m.group("url")


def github_meta(owner_repo):
    proc = subprocess.run(
        ["gh", "api", f"repos/{owner_repo}"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"gh api failed for {owner_repo}: {proc.stderr.strip()}")
    return json.loads(proc.stdout)


def main():
    readme = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "README.md"
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "data" / "corpus.csv"
    out.parent.mkdir(parents=True, exist_ok=True)

    rows = []
    problems = []
    for section, name, url in parse_entries(readme):
        row = dict.fromkeys(COLUMNS, "")
        row.update(section=section, name=name, url=url)
        m = REPO.match(url)
        if m:
            requested = f"{m.group('owner')}/{m.group('repo')}"
            try:
                meta = github_meta(requested)
            except RuntimeError as err:
                problems.append(str(err))
            else:
                canonical = meta["full_name"]
                if canonical.lower() != requested.lower():
                    problems.append(f"{requested} redirects to {canonical}")
                row.update(
                    owner_repo=canonical,
                    stars=meta.get("stargazers_count", ""),
                    license_spdx=(meta.get("license") or {}).get("spdx_id") or "",
                    pushed_at=meta.get("pushed_at") or "",
                    archived=str(bool(meta.get("archived"))).lower(),
                    description_from_github=(meta.get("description") or "").strip(),
                )
        rows.append(row)

    with out.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} entries to {out}")
    for p in problems:
        print(f"WARNING: {p}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
