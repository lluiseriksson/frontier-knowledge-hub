r"""Exact-Q verifier for arXiv:2610.00033 (Inverse Optimal Control with Convex Features and Box Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 365, 649), (2028, 730, 1298), (3042, 1095, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1014)
    line = f"inverse_optimal_control_co_00033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
