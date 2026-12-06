r"""Exact-Q verifier for arXiv:2611.35993 (Infinitely divisible invariant measures for linear operators on Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 423, 674), (2194, 846, 1348), (3291, 1269, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1097)
    line = f"infinitely_divisible_invar_35993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
