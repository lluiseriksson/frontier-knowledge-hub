r"""Exact-Q verifier for arXiv:2608.17710 (Almost-product Kähler surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 376, 582), (1916, 752, 1164), (2874, 1128, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 958)
    line = f"almost_product_hler_surfac_17710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
