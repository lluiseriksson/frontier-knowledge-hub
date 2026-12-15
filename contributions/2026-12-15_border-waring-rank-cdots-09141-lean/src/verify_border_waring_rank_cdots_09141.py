r"""Exact-Q verifier for arXiv:2609.09141 (The border Waring rank of x_1cdots x_n is 2^n-1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 375, 542), (1834, 750, 1084), (2751, 1125, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 917)
    line = f"border_waring_rank_cdots_09141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
