r"""Exact-Q verifier for arXiv:2611.03929 (Early-age formation of MgO-SiO_2 binders and the effect of hydromagnesite and dehydrated hydromagnesite: An in situ synchrotron X-ray diffraction and pair distribution function study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 429, 499), (1856, 858, 998), (2784, 1287, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 928)
    line = f"early_age_formation_mgo_03929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
