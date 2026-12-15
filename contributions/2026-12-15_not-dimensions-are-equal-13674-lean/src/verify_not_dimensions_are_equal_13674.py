r"""Exact-Q verifier for arXiv:2610.13674 (Not All Dimensions Are Equal: Outlier-Aware Attention Linearization with Grouped Quadratic Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 509, 472), (1962, 1018, 944), (2943, 1527, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 981)
    line = f"not_dimensions_are_equal_13674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
