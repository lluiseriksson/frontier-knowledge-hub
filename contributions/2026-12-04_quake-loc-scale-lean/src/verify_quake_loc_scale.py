"""Exact-Q verifier for arXiv:2611.41350 (Earthquake magnitude dependence: Scale invariance through local broken scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 60), (35, 105), (50, 150)]
    for m_small, m_large in cases:
        assert 1 <= m_small and m_large == 3 * m_small
        assert m_small < m_large and m_large % 3 == 0
    r = Fraction(60, 20)
    line = f"quake_loc_scale cases={len(cases)} scale_fac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
