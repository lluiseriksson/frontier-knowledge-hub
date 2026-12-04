#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02682 (FCC-ee Higgs SUEP sphericity & multiplicity)."""
import hashlib
from fractions import Fraction

def sphericity(l1: Fraction, l2: Fraction, l3: Fraction) -> Fraction:
    return Fraction(3, 2) * (l2 + l3) / (l1 + l2 + l3)

def main() -> None:
    lines = []
    # Isotropic SUEP event
    s_iso = sphericity(Fraction(1, 3), Fraction(1, 3), Fraction(1, 3))
    assert s_iso == Fraction(1, 1)
    # Dijet-like QCD background event
    s_jet = sphericity(Fraction(92, 100), Fraction(5, 100), Fraction(3, 100))
    assert Fraction(0, 1) <= s_jet < Fraction(1, 5)
    # Exhaustive ordered eigenvalue triples
    for a in range(1, 12):
        for b in range(0, a + 1):
            for c in range(0, b + 1):
                s = sphericity(Fraction(a), Fraction(b), Fraction(c))
                assert Fraction(0, 1) <= s <= Fraction(1, 1)
                if s == 1:
                    assert a == b == c
    # Higgs 125 GeV multiplicity cap for dark meson mass m_D = 1, 2, 5 GeV
    mh = Fraction(125, 1)
    for md in [Fraction(1, 1), Fraction(2, 1), Fraction(5, 1)]:
        nmax = int(mh // md)
        assert nmax * md <= mh < (nmax + 1) * md
    lines.append(f"s_iso={s_iso} s_jet={s_jet} nmax_mD2={int(mh // 2)}")
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
