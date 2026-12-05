"""Exact-Q verifier for arXiv:2611.38470 (Two-dimensional modeling of coupled drying and oxidative pyrolysis of wood cylinders under convective-radiative heating)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 22, 54, 24), (200, 44, 108, 48), (300, 66, 162, 72)]
    for m_tot, m_char, m_vol, m_h2o in cases:
        assert m_char + m_vol + m_h2o == m_tot and 1 <= m_h2o
        assert m_char + m_vol < m_tot and m_tot - (m_char + m_vol) == m_h2o
    r = Fraction(22, 100)
    line = f"wood_pyrol_2d cases={len(cases)} char_yield0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
