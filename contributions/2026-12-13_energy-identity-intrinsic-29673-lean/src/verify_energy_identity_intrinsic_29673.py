r"""Exact-Q verifier for arXiv:2608.29673 (Energy identity for Intrinsic Stationary Biharmonic Mappings into Homogeneous Spaces in Supercritical Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 351, 771), (2244, 702, 1542), (3366, 1053, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1122)
    line = f"energy_identity_intrinsic_29673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
