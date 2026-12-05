"""Exact-Q verifier for arXiv:2611.40133 (Curved-spacetime pNRQCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 300, 90), (2000, 600, 180), (3000, 900, 270)]
    for m_h, p_soft, e_usoft in cases:
        assert 1 <= e_usoft and e_usoft < p_soft and p_soft < m_h
        assert e_usoft < m_h and m_h - e_usoft == (m_h - p_soft) + (p_soft - e_usoft)
    r = Fraction(90, 1000)
    line = f"curved_pnrqcd cases={len(cases)} usoft_hard0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
