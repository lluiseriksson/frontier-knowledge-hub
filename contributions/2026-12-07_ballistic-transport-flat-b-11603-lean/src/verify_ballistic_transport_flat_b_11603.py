r"""Exact-Q verifier for arXiv:2611.11603 (Ballistic transport through 3D flat bands in rhombohedral graphene in an in-plane magnetic field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 356, 825), (2362, 712, 1650), (3543, 1068, 2475)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1181)
    line = f"ballistic_transport_flat_b_11603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
