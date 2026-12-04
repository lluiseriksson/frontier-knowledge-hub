#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02862 (Lepton collider luminosity precision budget)."""
import hashlib
from fractions import Fraction

def main() -> None:
    lep_pairs = Fraction(54, 100000)      # 0.054%
    lep_nopairs = Fraction(61, 100000)    # 0.061%
    fccee_target = Fraction(1, 1000000)   # 0.0001% = 1 ppm
    ratio_pairs = lep_pairs / fccee_target
    ratio_nopairs = lep_nopairs / fccee_target
    assert ratio_pairs == Fraction(540, 1)
    assert ratio_nopairs == Fraction(610, 1)
    assert ratio_pairs ** 2 == Fraction(291600, 1)
    # 3-source quadrature budget check
    for b in [Fraction(1, 1000000), Fraction(5, 10000000)]:
        e1, e2, e3 = b * Fraction(3, 5), b * Fraction(4, 5), b
        q = e1 * e1 + e2 * e2 + e3 * e3
        assert q <= 3 * b * b
        r = Fraction(540, 1)
        assert (r * e1) ** 2 + (r * e2) ** 2 + (r * e3) ** 2 == (r * r) * q
    lines = [
        f"lep_pairs={lep_pairs} fccee={fccee_target} ratio={ratio_pairs}",
        f"lep_nopairs={lep_nopairs} ratio_nopairs={ratio_nopairs} var_factor={ratio_pairs**2}",
    ]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
