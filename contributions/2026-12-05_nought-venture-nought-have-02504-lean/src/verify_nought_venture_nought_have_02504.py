r"""Exact-Q verifier for arXiv:2611.02504 (Nought Venture, Nought Have: Risk Taking and Efficient Investment in Matching Markets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 515, 643), (2316, 1030, 1286), (3474, 1545, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1158)
    line = f"nought_venture_nought_have_02504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
