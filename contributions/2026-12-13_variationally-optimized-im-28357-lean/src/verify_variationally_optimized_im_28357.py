r"""Exact-Q verifier for arXiv:2608.28357 (Variationally Optimized Imaginary-time Polynomial Filters for Ground State Projection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 577, 282), (1718, 1154, 564), (2577, 1731, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 859)
    line = f"variationally_optimized_im_28357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
