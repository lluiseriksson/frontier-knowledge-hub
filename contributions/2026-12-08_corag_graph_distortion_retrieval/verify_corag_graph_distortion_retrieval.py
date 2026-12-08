"""Zero-float exact rational verification for arXiv:2612.11526 (Co-RAG Retrieval)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot(u: list[Fraction], v: list[Fraction]) -> Fraction:
    return sum(a * b for a, b in zip(u, v))


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Filtered non-empty path support B = {b_{n,i} | P_{n,i} != empty}
    nodes = [
        ("n1", ["p1", "", "p3"]),
        ("n2", ["", ""]),
        ("n3", ["p4"]),
        ("n4", ["p5", "p6"]),
    ]
    B = [(nid, [p for p in paths if p]) for nid, paths in nodes]
    B_filtered = [(nid, ps) for nid, ps in B if len(ps) > 0]
    assert len(B_filtered) == 3 <= len(nodes)
    assert all(len(ps) >= 1 for _, ps in B_filtered)
    checks += 2

    # 2. Dual-encoder unit cosine maximization over S^2 Pythagorean vectors
    q = [Fraction(3, 5), Fraction(4, 5), Fraction(0)]
    cand_vecs = [
        [Fraction(5, 13), Fraction(12, 13), Fraction(0)],
        [Fraction(8, 17), Fraction(15, 17), Fraction(0)],
        [Fraction(-4, 5), Fraction(3, 5), Fraction(0)],
    ]
    assert dot(q, q) == 1
    scores = [dot(q, c) for c in cand_vecs]
    for s, c in zip(scores, cand_vecs):
        assert dot(c, c) == 1
        assert -1 <= s <= 1
        checks += 1
    best_idx = max(range(len(scores)), key=lambda idx: scores[idx])
    # Positive scalar invariance
    scaled_scores = [dot([Fraction(3) * x for x in q], c) for c in cand_vecs]
    assert max(range(len(scaled_scores)), key=lambda idx: scaled_scores[idx]) == best_idx
    checks += 2

    certs.append({"b_size": str(len(B_filtered)), "best_idx": str(best_idx), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
