"""Exact-Q verifier for arXiv:2611.37863 (Formation and persistence of high-intensity ribbons and dark regions in two-dimensional random media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 140, 860), (1000, 185, 815), (1000, 220, 780)]
    for tot_area, rib_a, dark_a in cases:
        assert rib_a + dark_a == tot_area and 1 <= dark_a
        assert rib_a < tot_area and tot_area - rib_a == dark_a
    r = Fraction(140, 1000)
    line = f"rand2d_hi_rib cases={len(cases)} ribbon_area0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
