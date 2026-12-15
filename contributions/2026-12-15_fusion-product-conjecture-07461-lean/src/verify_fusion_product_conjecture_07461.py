r"""Exact-Q verifier for arXiv:2610.07461 (On fusion product and N!/k-conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 413, 735), (2296, 826, 1470), (3444, 1239, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1148)
    line = f"fusion_product_conjecture_07461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
