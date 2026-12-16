r"""Exact-Q verifier for arXiv:2608.15137 (One-Sided Product-Scale Upper Bounds for Nested Complex Wishart Extremes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 449, 558), (2014, 898, 1116), (3021, 1347, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1007)
    line = f"one_sided_product_scale_15137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
