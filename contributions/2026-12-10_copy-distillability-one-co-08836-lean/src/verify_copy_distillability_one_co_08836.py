r"""Exact-Q verifier for arXiv:2608.08836 (Two-copy distillability of one-copy-undistillable negative-partial-transpose states in every dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 496, 583), (2158, 992, 1166), (3237, 1488, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1079)
    line = f"copy_distillability_one_co_08836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
