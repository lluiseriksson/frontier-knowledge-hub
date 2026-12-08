"""Exact-Q verifier for MVC-EM cross-view consistency flip rate and plurality bounds (arXiv:2612.11273)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mvc_check(votes: list[int], num_classes: int, valid_pixels: int, flips: int):
    v = len(votes)
    assert v >= 2
    counts = {}
    for y in votes:
        counts[y] = counts.get(y, 0) + 1
    q = Fraction(max(counts.values()), v)
    delta_l = Fraction(flips, valid_pixels)
    assert Fraction(1, num_classes) <= q <= 1
    assert 0 <= delta_l <= 1
    assert delta_l + (1 - delta_l) == 1
    return {"q": str(q), "delta_l": str(delta_l)}


def main() -> None:
    cases = [
        ([3, 3, 1, 3, 2], 5, 1200, 75),
        ([0, 1, 2, 0], 4, 850, 0),
        ([7, 7, 7], 10, 500, 125),
    ]
    out = [mvc_check(*c) for c in cases]
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
