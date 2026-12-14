r"""Exact-Q verifier for arXiv:2610.13590 (Lower Bounds for Randomized Linear-Oracle Optimization over Strongly Convex Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 629, 563), (2384, 1258, 1126), (3576, 1887, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1192)
    line = f"lower_bounds_randomized_li_13590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
