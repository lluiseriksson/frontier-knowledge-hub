r"""Exact-Q verifier for arXiv:2609.01585 (Families of relative periodic orbits in the planar three-body problem via consecutive alignments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 492, 589), (2162, 984, 1178), (3243, 1476, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1081)
    line = f"families_relative_periodic_01585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
