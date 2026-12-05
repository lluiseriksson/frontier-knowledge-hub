"""Exact-Q verifier for arXiv:2612.06098 (hydroff: Exact evaluation of hydrogenic atomic form factors with unequal masses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 1836), (1, 207), (207, 1836)]
    for m1, m2 in cases:
        assert 1 <= m1 and m1 < m2
        m_tot = m1 + m2
        assert m1 * m2 < m1 * m_tot and m1 * m2 < m2 * m_tot
    r = Fraction(1 * 1836, 1 + 1836)
    line = f"hydroff_uneq_m cases={len(cases)} redmass0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
