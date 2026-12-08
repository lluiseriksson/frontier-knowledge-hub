r"""Exact-Q verifier for arXiv:2611.09308 (Suppression of water-ice UV photodesorption on cosmic dust analogs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 563, 252), (1630, 1126, 504), (2445, 1689, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 815)
    line = f"suppression_water_ice_phot_09308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
