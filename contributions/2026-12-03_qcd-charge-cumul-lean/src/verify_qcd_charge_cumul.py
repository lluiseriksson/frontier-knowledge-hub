#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02671 (QCD charge fluctuations under diffusion)."""
import hashlib
from fractions import Fraction

def k2_diff(p: Fraction, k0: Fraction, n_tot: Fraction) -> Fraction:
    return p * p * k0 + p * (1 - p) * n_tot

def main() -> None:
    k0 = Fraction(180, 1)
    n_tot = Fraction(100, 1)
    m = max(k0, n_tot)
    assert k2_diff(Fraction(0, 1), k0, n_tot) == 0
    assert k2_diff(Fraction(1, 1), k0, n_tot) == k0
    vals = []
    for num in range(0, 11):
        p = Fraction(num, 10)
        v = k2_diff(p, k0, n_tot)
        assert Fraction(0, 1) <= v <= m
        vals.append(v)
    lines = [f"p=0.5:{k2_diff(Fraction(1, 2), k0, n_tot)} p=0.2:{k2_diff(Fraction(1, 5), k0, n_tot)} max={m}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
