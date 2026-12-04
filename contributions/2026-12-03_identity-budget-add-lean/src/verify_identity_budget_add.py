#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.01930 (Identity budget intersectional additivity)."""
import hashlib
from fractions import Fraction

def main() -> None:
    b = Fraction(50, 100)
    y1 = Fraction(64, 100)   # delta1 = +0.14
    y2 = Fraction(68, 100)   # delta2 = +0.18
    y_add = b + (y1 - b) + (y2 - b)
    assert y_add == Fraction(82, 100)
    # Sub-additive LLM intersectional response (theta = 5/8)
    theta = Fraction(5, 8)
    y12 = b + theta * ((y1 - b) + (y2 - b))
    res = y12 - y_add
    assert res == (y12 - y1) - (y2 - b) == (y12 - y2) - (y1 - b)
    assert res == -(1 - theta) * ((y1 - b) + (y2 - b))
    assert res < 0
    lines = [f"y_add={y_add} y12={y12} residual={res} theta={theta}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
