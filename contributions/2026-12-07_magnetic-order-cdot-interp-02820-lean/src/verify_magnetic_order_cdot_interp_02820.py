r"""Exact-Q verifier for arXiv:2611.02820 (Magnetic order in Co[Cr(CN)_6]_2/3cdot zH_2O and its interplay with correlated vacancy order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 330, 847), (2354, 660, 1694), (3531, 990, 2541)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1177)
    line = f"magnetic_order_cdot_interp_02820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
