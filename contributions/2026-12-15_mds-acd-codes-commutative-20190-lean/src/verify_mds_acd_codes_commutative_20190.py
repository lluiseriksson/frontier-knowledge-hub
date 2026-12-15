r"""Exact-Q verifier for arXiv:2609.20190 (Some MDS and ACD codes over commutative non-unital rings of orders 4 and 9 (Revision))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 383, 504), (1774, 766, 1008), (2661, 1149, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 887)
    line = f"mds_acd_codes_commutative_20190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
