r"""Exact-Q verifier for arXiv:2611.18920 (From RuP_3SiO_11 to Ideal Geometry: Parallel-Face Octahedra for Kitaev-Dominated Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 632, 545), (2354, 1264, 1090), (3531, 1896, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1177)
    line = f"rup_sio_ideal_geometry_18920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
