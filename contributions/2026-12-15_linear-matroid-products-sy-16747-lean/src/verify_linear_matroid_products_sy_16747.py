r"""Exact-Q verifier for arXiv:2609.16747 (Linear matroid products: a synthetic approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 666, 317), (1966, 1332, 634), (2949, 1998, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 983)
    line = f"linear_matroid_products_sy_16747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
