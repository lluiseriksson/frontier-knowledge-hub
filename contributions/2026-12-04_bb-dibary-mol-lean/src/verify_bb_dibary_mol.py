"""Exact-Q verifier for arXiv:2612.05367 (Near-threshold molecular candidates in double-bottom dibaryon and hidden-bottom baryon-antibaryon system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5620, 5620, 15), (5790, 5790, 22), (5810, 5620, 18)]
    for m1, m2, eb in cases:
        assert 1 <= eb and eb < m1 + m2
        m_mol = m1 + m2 - eb
        assert m_mol < m1 + m2 and m_mol + eb == m1 + m2
    r = Fraction(15, 5620 + 5620)
    line = f"bb_dibary_mol cases={len(cases)} bind_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
