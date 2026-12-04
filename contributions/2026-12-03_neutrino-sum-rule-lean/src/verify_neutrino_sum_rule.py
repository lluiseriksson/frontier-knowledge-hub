#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02843 (Neutrino squared-mass sum rules)."""
import hashlib
from fractions import Fraction

def main() -> None:
    # Representative oscillation splittings in 10^-5 eV^2: d21 = 7.42, d31 = 251.5
    d21 = Fraction(742, 100)
    d31 = Fraction(2515, 10)
    cases = [
        (1, 1, 1),   # m1^2 + m2^2 = m3^2  -> m1^2 = d31 - d21
        (2, 1, 2),   # 2 m1^2 + m2^2 = 2 m3^2 -> m1^2 = 2 d31 - d21
        (1, 2, 2),   # m1^2 + 2 m2^2 = 2 m3^2 -> m1^2 = 2 d31 - 2 d21
        (3, 1, 2),   # 3 m1^2 + m2^2 = 2 m3^2 -> 2 m1^2 = 2 d31 - d21
    ]
    lines = []
    for a, b, c in cases:
        m1sq = Fraction(c * d31 - b * d21, a + b - c)
        m2sq = m1sq + d21
        m3sq = m1sq + d31
        assert m1sq > 0
        assert a * m1sq + b * m2sq == c * m3sq
        assert m1sq + m2sq + m3sq == 3 * m1sq + d21 + d31
        lines.append(f"({a},{b},{c}): m1sq={m1sq} sum_sq={m1sq+m2sq+m3sq}")
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
