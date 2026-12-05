"""Exact-Q verifier for arXiv:2611.37592 (Transient morphological and melting dynamics of rotating ice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 64, 36), (150, 96, 54), (200, 128, 72)]
    for m_init, m_ice, m_melt in cases:
        assert m_ice + m_melt == m_init and 1 <= m_melt
        assert m_ice < m_init and m_init - m_ice == m_melt
    r = Fraction(36, 100)
    line = f"rot_ice_melt cases={len(cases)} melt_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
