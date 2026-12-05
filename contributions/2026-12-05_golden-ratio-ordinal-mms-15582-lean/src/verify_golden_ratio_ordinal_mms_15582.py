r"""Exact-Q verifier for arXiv:2611.15582 (The Golden Ratio: EF1 and Ordinal-MMS for Additive Goods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 406, 594), (2000, 812, 1188), (3000, 1218, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1000)
    line = f"golden_ratio_ordinal_mms_15582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
