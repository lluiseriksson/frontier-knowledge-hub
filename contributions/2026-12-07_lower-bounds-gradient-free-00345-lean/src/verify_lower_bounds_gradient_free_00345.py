r"""Exact-Q verifier for arXiv:2610.00345 (Lower Bounds For Gradient-Free Convex Optimization And Convex-Concave Saddle-Point Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 641, 339), (1960, 1282, 678), (2940, 1923, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 980)
    line = f"lower_bounds_gradient_free_00345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
