#!/usr/bin/env python3
"""Refresh _data/scholar.yml with citation stats.

Tries the Google Scholar profile page first. Scholar often blocks
automated requests from cloud machines (such as GitHub Actions), so if
that fails and the file already holds Google Scholar numbers (fetched
earlier or entered by hand), the file is left unchanged: Semantic Scholar
counts fewer citations, so it is only used when there is nothing better.
"""
import datetime
import json
import re
import sys
import urllib.request

SCHOLAR_USER = "Jy7NZNwAAAAJ"
S2_AUTHOR = "2408460560"
OUT = "_data/scholar.yml"
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def from_google_scholar():
    html = get(f"https://scholar.google.com/citations?user={SCHOLAR_USER}&hl=en")
    # Stats table: Citations / h-index / i10-index, columns "All" and "Since <year>"
    cells = re.findall(r'<td class="gsc_rsb_std">(\d+)</td>', html)
    if len(cells) < 6:
        raise RuntimeError("stats table not found (blocked or layout changed)")
    return {
        "source": "Google Scholar",
        "url": f"https://scholar.google.com/citations?user={SCHOLAR_USER}",
        "citations": int(cells[0]),
        "h_index": int(cells[2]),
        "i10_index": int(cells[4]),
    }


def from_semantic_scholar():
    data = json.loads(get(
        f"https://api.semanticscholar.org/graph/v1/author/{S2_AUTHOR}"
        "?fields=citationCount,hIndex,paperCount"))
    return {
        "source": "Semantic Scholar",
        "url": f"https://www.semanticscholar.org/author/{S2_AUTHOR}",
        "citations": int(data["citationCount"]),
        "h_index": int(data["hIndex"]),
        "papers": int(data["paperCount"]),
    }


def main():
    stats = None
    try:
        existing = open(OUT, encoding="utf-8").read()
    except FileNotFoundError:
        existing = ""
    sources = [from_google_scholar]
    if 'source: "Google Scholar"' not in existing:
        sources.append(from_semantic_scholar)
    for fetch in sources:
        try:
            stats = fetch()
            break
        except Exception as e:  # noqa: BLE001
            print(f"{fetch.__name__} failed: {e}", file=sys.stderr)
    if stats is None:
        print("No source reachable; keeping the existing file.", file=sys.stderr)
        return 0
    stats["updated"] = datetime.date.today().isoformat()
    lines = ["# Written by scripts/update_scholar_stats.py (weekly GitHub Action). Do not edit by hand."]
    for k, v in stats.items():
        lines.append(f'{k}: "{v}"' if isinstance(v, str) else f"{k}: {v}")
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(open(OUT).read())
    return 0


if __name__ == "__main__":
    sys.exit(main())
