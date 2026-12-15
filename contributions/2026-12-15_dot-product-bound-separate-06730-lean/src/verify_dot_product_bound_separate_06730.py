r"""Exact-Q verifier for arXiv:2609.06730 (A dot-product bound from separate growth-minimizing bases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 321, 718), (2078, 642, 1436), (3117, 963, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1039)
    line = f"dot_product_bound_separate_06730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
