"""Encyclopedia exposure of inventory candidates.

Usage: python -I exposure.py <inv_dir> <cite_index.json>
For every candidate row (V15, HOME, UNCLEAR) whose file cell names a source file,
count the encyclopedia entries that cite that file, and the entries whose cited
line range overlaps a line range given in the row's 'where' cell.
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from tally import cells, kind_of  # noqa: E402

REPO_OF = {"geometric-ethics-core": "geometric-ethics", "geometric-ethics-part-vi": "geometric-ethics"}


def rows(path):
    hdr = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.lstrip().startswith("|"):
            hdr = None
            continue
        c = cells(line)
        if set("".join(c)) <= set("-: "):
            continue
        if hdr is None:
            low = [x.lower() for x in c]
            dk = next((x for x in ("disposition", "disp.", "disp") if x in low), None)
            hdr = {"d": low.index(dk), "f": low.index("file"),
                   "w": low.index("where") if "where" in low else None} if dk and "file" in low else {}
            continue
        if hdr and len(c) > max(hdr["d"], hdr["f"]):
            yield kind_of(c[hdr["d"]]), c[hdr["f"]], (c[hdr["w"]] if hdr["w"] is not None else "")


def ranges(where):
    out = []
    for a, b in re.findall(r"[lL](?:ines?|\.)?\s*(\d+)\s*[-–]\s*(\d+)", where):
        out.append((int(a), int(b)))
    return out


def main():
    inv, idx = Path(sys.argv[1]), json.load(open(sys.argv[2], encoding="utf-8"))
    by_repo = defaultdict(list)
    for k, v in idx.items():
        by_repo[k.split("/")[0]].append((k.split("/", 1)[1], v))
    total = defaultdict(set)
    for p in sorted(inv.glob("*.md")):
        repo = REPO_OF.get(p.stem, p.stem)
        hits = []
        for kind, fcell, where in rows(p):
            if kind not in ("V15", "HOME", "UNCLEAR"):
                continue
            names = re.findall(r"[\w./-]+\.(?:md|html)", fcell.replace("`", ""))
            for name in names:
                for cited, cites in by_repo.get(repo, []):
                    if not (cited.endswith(name) or name.endswith(cited)):
                        continue
                    ents = {c[0] for c in cites}
                    rs = ranges(where)
                    over = {c[0] for c in cites if c[2] and any(a <= (c[3] or c[2]) and c[2] <= b for a, b in rs)}
                    hits.append((kind, cited, len(ents), len(over)))
                    total[kind] |= {(repo, e) for e in (over if rs else ents)}
        files = {}
        for kind, cited, n, o in hits:
            f = files.setdefault(cited, [kind, n, 0])
            f[2] = max(f[2], o)
        print(f"== {p.stem}: {len(files)} candidate files cited by the encyclopedia")
        for cited, (kind, n, o) in sorted(files.items()):
            print(f"   {kind:8s} {cited}  entries citing file: {n}, overlapping a candidate's lines: {o}")
    print("distinct entries exposed:", {k: len(v) for k, v in total.items()})


if __name__ == "__main__":
    main()
