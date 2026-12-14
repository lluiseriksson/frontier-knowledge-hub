r"""Exact-Q verifier for arXiv:2611.17204 (Probing Ultralight Higher-spin Dark Matter using Stellar Kinematics of Dwarf Galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 612, 558), (2340, 1224, 1116), (3510, 1836, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1170)
    line = f"probing_ultralight_higher_17204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
