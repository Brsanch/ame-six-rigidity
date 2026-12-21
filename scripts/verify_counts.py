"""Recalculate the labeled counts of the eight overlapping types in Table 1.

Use the auxiliary graphs of Section 2. Only permutations within equal-degree
classes are needed. No quantum-state property or implication is tested here.
"""
from itertools import permutations, product
from math import comb, factorial
from pathlib import Path
import sys


# Auxiliary edges use vertices 0,...,5. Omitted vertices are isolated.
GRAPHS = {
    r"$P_5$": "01 12 23 34",
    r"Two copies of $P_3$": "01 12 34 45",
    r"Five-vertex tree, degree max.\ 3": "01 02 03 34",
    "Triangle with leaf": "01 12 02 23",
    "Four-cycle": "01 12 23 03",
    "Triangle and edge": "01 02 12 34",
    "Star and edge": "01 02 03 45",
    r"$P_4$ and edge": "01 12 23 45",
}
OVERLAPS = {
    (1, 1, 2, 2): r"$P_4$",
    (2, 2, 2, 2): "Four-cycle",
    (0, 1, 1, 2): r"$P_3$ and isolate",
    (0, 0, 1, 1): "One edge, two isolates",
    (1, 1, 1, 1): "Two separate edges",
    (1, 2, 2, 3): "Triangle with leaf",
}


def classify(spec):
    edges = {frozenset(map(int, e)) for e in spec.split()}
    if len(edges) != 4 or any(len(e) != 2 or max(e) >= 6 for e in edges):
        raise ValueError("Invalid auxiliary graph")
    vertices = range(6)
    degree = [sum(v in e for e in edges) for v in vertices]
    blocks = [[v for v in vertices if degree[v] == d] for d in set(degree)]
    order = 0
    for images in product(*(permutations(b) for b in blocks)):
        f = {v: w for b, image in zip(blocks, images) for v, w in zip(b, image)}
        order += {frozenset(f[v] for v in e) for e in edges} == edges
    weights = {e: sum(e.isdisjoint(g) for g in edges) for e in edges}
    signature = tuple(sorted(weights.values()))
    if signature == (1, 1, 1, 3):
        # The three auxiliary leaf edges form a triangle or share a vertex.
        leaves = [e for e in edges if weights[e] == 1]
        label = "Star, opposite leaf" if set.intersection(*map(set, leaves)) else "Star, forced leaf"
    else:
        label = OVERLAPS[signature]
    return label, factorial(6) // order


def verify(source):
    rows = {}
    _, body = source.split(r"\begin{tabular*}")
    table, _ = body.split(r"\end{tabular*}")
    for line in table.splitlines():
        if "&" not in line or line.startswith("Overlap graph &"):
            continue
        fields = [s.strip() for s in line.removesuffix(r"\\").split("&")]
        if len(fields) == 2 and fields[0].startswith(r"\multicolumn"):
            key, value = "total", int(fields[1].replace(",", ""))
        else:
            label, key, _, count = fields
            value = label, int(count)
        if key in rows:
            raise ValueError("Duplicate row " + key)
        rows[key] = value
    expected = {key: classify(spec) for key, spec in GRAPHS.items()}
    total = sum(n for _, n in expected.values())
    # Four edges with no disjoint pair must share a common vertex.
    if total != comb(comb(6, 2), 4) - 6 * comb(5, 4):
        raise ValueError("Overlapping counts do not cover the target domain")
    expected["total"] = total
    if rows != expected:
        raise ValueError("Table differs from the calculated labels or counts")
    for key in GRAPHS:
        print(f"{key:36s} {rows[key][1]:4d}")
    print(f"Labeled sets with a shared physical pair: {total}")


if __name__ == "__main__":
    if len(sys.argv) != 1:
        raise SystemExit("Usage: python3 scripts/verify_counts.py")
    verify((Path(__file__).resolve().parents[1] / "paper.tex").read_text(encoding="utf-8"))
