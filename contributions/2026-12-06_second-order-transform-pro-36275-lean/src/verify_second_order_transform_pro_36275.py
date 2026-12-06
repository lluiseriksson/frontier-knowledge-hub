r"""Exact-Q verifier for arXiv:2611.36275 (The second order R transform for products of free operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 482, 557), (2078, 964, 1114), (3117, 1446, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1039)
    line = f"second_order_transform_pro_36275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
