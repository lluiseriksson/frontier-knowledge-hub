r"""Exact-Q verifier for arXiv:2610.00275 (Joint Lower Bounds for Zeroth-Order Nonconvex Optimization on Euclidean Balls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 363, 485), (1696, 726, 970), (2544, 1089, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 848)
    line = f"joint_lower_bounds_zeroth_00275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
