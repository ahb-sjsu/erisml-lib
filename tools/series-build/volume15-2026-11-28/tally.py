"""Tally the candidate tables of the Volume 15 inventory reports.

Usage: python -I tally.py <inv_dir>
Prints, per report, rows and approximate words per disposition, from every
markdown table whose header has both a 'disposition' and a 'file' column.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

KINDS = ["V15", "HOME", "ERRATA", "SIMULATED", "UNCLEAR"]


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def words_of(cell):
    m = re.search(r"(\d[\d,]*)", cell.replace(" ", ""))
    return int(m.group(1).replace(",", "")) if m else 0


def kind_of(cell):
    c = cell.upper().replace("*", "").replace("`", "")
    for k in KINDS:
        if c.startswith(k):
            return k
    for k in KINDS:
        if k in c:
            return k + "?"
    return "OTHER"


def tally(path):
    rows = defaultdict(lambda: [0, 0])
    homes = defaultdict(int)
    lines = path.read_text(encoding="utf-8").splitlines()
    hdr = None
    for line in lines:
        if not line.lstrip().startswith("|"):
            hdr = None
            continue
        c = cells(line)
        if set("".join(c)) <= set("-: "):
            continue
        if hdr is None:
            low = [x.lower() for x in c]
            dk = next((x for x in ("disposition", "disp.", "disp") if x in low), None)
            if dk and "file" in low:
                hdr = {"d": low.index(dk),
                       "w": next((i for i, x in enumerate(low) if x in ("words", "w", "approx. words")), None)}
            else:
                hdr = {}
            continue
        if not hdr:
            continue
        if len(c) <= hdr["d"]:
            continue
        k = kind_of(c[hdr["d"]])
        w = words_of(c[hdr["w"]]) if hdr["w"] is not None and len(c) > hdr["w"] else 0
        rows[k][0] += 1
        rows[k][1] += w
        if k == "HOME":
            m = re.search(r"HOME:?\s*([A-Za-z\- ]+)", c[hdr["d"]].replace("*", "").replace("`", ""))
            homes[(m.group(1).strip() if m else "?")] += 1
    return rows, homes


def main():
    d = Path(sys.argv[1])
    total = defaultdict(lambda: [0, 0])
    for p in sorted(d.glob("*.md")):
        rows, homes = tally(p)
        line = "  ".join(f"{k} {rows[k][0]}/{rows[k][1]:,}" for k in sorted(rows))
        print(f"{p.stem:28s} {line}")
        if homes:
            print(f"{'':28s} homes: {dict(homes)}")
        for k, (n, w) in rows.items():
            total[k][0] += n
            total[k][1] += w
    print("TOTAL", "  ".join(f"{k} {total[k][0]}/{total[k][1]:,}" for k in sorted(total)))


if __name__ == "__main__":
    main()
