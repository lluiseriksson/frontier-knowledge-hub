"""Exact-Q verifier for arXiv:2612.11105 (TV sensitivity & contradiction rate)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def tv_dist(p: list[Fraction], q: list[Fraction]) -> Fraction:
    assert len(p) == len(q) and sum(p) == 1 and sum(q) == 1
    tv = sum(abs(a - b) for a, b in zip(p, q)) / 2
    overlap_tv = 1 - sum(min(a, b) for a, b in zip(p, q))
    assert tv == overlap_tv
    return tv


def check_consistency_cluster(dists: list[list[Fraction]], preds: list[int], gold: int) -> dict[str, str]:
    n = len(dists)
    assert n >= 2 and len(preds) == n
    pair_sum = Fraction(0, 1)
    for i in range(n):
        for j in range(i + 1, n):
            pair_sum += tv_dist(dists[i], dists[j])
    ss = 2 * pair_sum / (n * (n - 1))
    counts: dict[int, int] = {}
    for y in preds:
        counts[y] = counts.get(y, 0) + 1
    cr = Fraction(n - max(counts.values()), n // 2)
    acc = Fraction(sum(1 for y in preds if y == gold), n)
    if len(counts) <= 2:
        assert Fraction(0, 1) <= cr <= Fraction(1, 1)
    assert Fraction(0, 1) <= ss <= Fraction(1, 1)
    return {"ss": str(ss), "cr": str(cr), "acc": str(acc)}


def main() -> None:
    cases = [
        (
            [[Fraction(1, 1), Fraction(0, 1)]] * 4,
            [0, 0, 0, 0],
            1,
        ),
        (
            [[Fraction(3, 4), Fraction(1, 4)], [Fraction(1, 4), Fraction(3, 4)], [Fraction(3, 4), Fraction(1, 4)]],
            [0, 1, 0],
            0,
        ),
        (
            [[Fraction(4, 5), Fraction(1, 5)], [Fraction(3, 5), Fraction(2, 5)], [Fraction(1, 2), Fraction(1, 2)], [Fraction(2, 5), Fraction(3, 5)]],
            [0, 0, 0, 1],
            0,
        ),
    ]
    out = [check_consistency_cluster(*c) for c in cases]
    assert out[0]["ss"] == "0" and out[0]["cr"] == "0" and out[0]["acc"] == "0"
    assert out[1]["cr"] == "1" and out[1]["ss"] == "1/3"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
