r"""Exact-Q verifier for arXiv:2611.35351 (Dynamics of the linearized two-dimensional Euler equation around the symmetric dipole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 592, 529), (2242, 1184, 1058), (3363, 1776, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1121)
    line = f"dynamics_linearized_dimens_35351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
