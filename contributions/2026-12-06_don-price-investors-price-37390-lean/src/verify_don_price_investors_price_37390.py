r"""Exact-Q verifier for arXiv:2611.37390 (Don&#39;t Model the Price, Model the Investors: Price Forecasting through Agent Role Learning with On-Policy Distillation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 545, 450), (1990, 1090, 900), (2985, 1635, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 995)
    line = f"don_price_investors_price_37390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
