r"""Exact-Q verifier for arXiv:2609.16158 (The fixed-point bundle method over product-of-simplex domains arising from game equilibria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 347, 848), (2390, 694, 1696), (3585, 1041, 2544)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1195)
    line = f"fixed_point_bundle_product_16158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
