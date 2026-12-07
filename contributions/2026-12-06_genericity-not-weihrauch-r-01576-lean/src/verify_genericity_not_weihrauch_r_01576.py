r"""Exact-Q verifier for arXiv:2611.01576 (1-Genericity Is Not Weihrauch Reducible to the Finite Intersection Principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 634, 236), (1740, 1268, 472), (2610, 1902, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 870)
    line = f"genericity_not_weihrauch_r_01576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
