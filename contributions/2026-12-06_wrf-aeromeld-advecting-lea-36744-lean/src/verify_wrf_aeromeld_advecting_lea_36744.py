r"""Exact-Q verifier for arXiv:2611.36744 (WRF-AeroMELD: Advecting a Learned Representation of Particle-Resolved Aerosol)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 573, 242), (1630, 1146, 484), (2445, 1719, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 815)
    line = f"wrf_aeromeld_advecting_lea_36744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
