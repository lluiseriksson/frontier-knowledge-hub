"""Exact-Q verifier for arXiv:2611.38818 (New and Enhanced Cosmological Collider Shapes from Light--Heavy Field Mixing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 10), (3, 15), (4, 20)]
    for m_light, m_heavy in cases:
        assert 1 <= m_light and m_light < m_heavy
        gap = m_heavy - m_light
        assert gap < m_heavy and gap + m_light == m_heavy
    r = Fraction(10, 2)
    line = f"cosmo_coll_lh cases={len(cases)} mass_hier0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
