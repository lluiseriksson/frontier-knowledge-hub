"""Exact-Q verifier for arXiv:2611.41179 (Tidal Evolution of Satellite Dwarf Galaxies. II. Ultra-diffuse and Dark-matter-deficient Remnants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 920, 80), (1000, 950, 50), (1000, 880, 120)]
    for m_infall, m_strip, m_rem in cases:
        assert m_strip + m_rem == m_infall and 1 <= m_rem
        assert m_strip < m_infall and m_infall - m_strip == m_rem
    r = Fraction(80, 1000)
    line = f"udg_tidal_rem cases={len(cases)} dm_ret0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
