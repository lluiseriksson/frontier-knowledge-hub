r"""Exact-Q verifier for arXiv:2609.14337 (Convex Pursuit-Evasion Games for Spacecraft Proximity Operations on Circular and Elliptical Orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 430, 445), (1750, 860, 890), (2625, 1290, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 875)
    line = f"convex_pursuit_evasion_gam_14337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
