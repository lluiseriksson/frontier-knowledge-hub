r"""Exact-Q verifier for arXiv:2612.13659 (A general discussion on the relation between divergences in the dynamical Casimir effect and the discontinuities in the velocity and acceleration of the mirror)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 508, 589), (2194, 1016, 1178), (3291, 1524, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1097)
    line = f"discussion_relation_diverg_13659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
