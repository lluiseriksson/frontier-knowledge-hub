#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02883 (Leggett-Garg Luders bound K_3 <= 3/2)."""
import hashlib
from fractions import Fraction

def k3(cos_phi: Fraction) -> Fraction:
    c12 = cos_phi
    c23 = cos_phi
    c13 = 2 * cos_phi * cos_phi - 1
    return c12 + c23 - c13

def main() -> None:
    lines = []
    # Check Luders bound K_3 <= 3/2 across dense rational grid in [-1, 1]
    max_k3 = Fraction(-10, 1)
    for num in range(-24, 25):
        c = Fraction(num, 24)
        val = k3(c)
        assert val <= Fraction(3, 2), f"Luders violated at {c}: {val}"
        assert val == Fraction(3, 2) - 2 * (c - Fraction(1, 2)) ** 2
        if 0 < c < 1:
            assert val > 1, f"Macrorealism not violated at {c}: {val}"
        if val > max_k3:
            max_k3 = val
    assert max_k3 == Fraction(3, 2)
    assert k3(Fraction(1, 2)) == Fraction(3, 2)
    assert k3(Fraction(0, 1)) == Fraction(1, 1)
    assert k3(Fraction(1, 1)) == Fraction(1, 1)
    lines.append(f"k3(1/2)={k3(Fraction(1, 2))} k3(1/3)={k3(Fraction(1, 3))} k3(2/3)={k3(Fraction(2, 3))}")
    lines.append(f"max_grid={max_k3} luders_bound=3/2")
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
