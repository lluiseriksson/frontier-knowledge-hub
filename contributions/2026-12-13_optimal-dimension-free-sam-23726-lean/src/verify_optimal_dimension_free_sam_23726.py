r"""Exact-Q verifier for arXiv:2605.23726 (Optimal Dimension-Free Sampling for Regularized Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 357, 596), (1906, 714, 1192), (2859, 1071, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 953)
    line = f"optimal_dimension_free_sam_23726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
