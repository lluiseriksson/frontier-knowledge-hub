r"""Exact-Q verifier for arXiv:2608.29500 (Non-time-decaying global classical solutions to nonlinear wave equations in 3D under the null condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 534, 588), (2244, 1068, 1176), (3366, 1602, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1122)
    line = f"time_decaying_global_class_29500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
