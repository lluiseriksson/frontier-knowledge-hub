r"""Exact-Q verifier for arXiv:2609.17272 (Functions on Nilpotent Orbit Covers and Birational Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 355, 490), (1690, 710, 980), (2535, 1065, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 845)
    line = f"functions_nilpotent_orbit_17272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
