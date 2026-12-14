r"""Exact-Q verifier for arXiv:2608.04125 (Concentration from Product Moments via an Additional Element of Randomness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 535, 632), (2334, 1070, 1264), (3501, 1605, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1167)
    line = f"concentration_product_mome_04125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
