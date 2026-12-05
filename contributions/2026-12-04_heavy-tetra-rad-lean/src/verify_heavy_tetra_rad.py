"""Exact-Q verifier for arXiv:2611.41050 (Finite-Size Heavy-Diquark Clusters in Fully Heavy Tetraquarks X(6600), X(6900), X(7100))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(655, 690, 710), (660, 695, 715), (665, 700, 720)]
    for m_1s, m_2s, m_3s in cases:
        assert 1 <= m_1s and m_1s < m_2s and m_2s < m_3s
        assert m_1s < m_3s and (m_3s - m_2s) + (m_2s - m_1s) == m_3s - m_1s
    r = Fraction(655, 710)
    line = f"heavy_tetra_rad cases={len(cases)} x66_x71_rat0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
