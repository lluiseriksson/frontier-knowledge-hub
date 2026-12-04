#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.00256 (Graph-aware token coarsening for wireless FMs)."""
import hashlib
from fractions import Fraction

def main() -> None:
    n, m = 256, 96
    saved = n * n - m * m
    assert saved == (n - m) * (n + m)
    retain_frac = Fraction(m * m, n * n)
    assert retain_frac == Fraction(9, 64)
    # Degree sum conservation on a 4-node graph merged into 2 supernodes
    degs = [3, 2, 4, 3]
    merged = [degs[0] + degs[1], degs[2] + degs[3]]
    assert sum(degs) == sum(merged) == 12
    lines = [f"N={n} M={m} saved_pairs={saved} retain_attn={retain_frac}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
