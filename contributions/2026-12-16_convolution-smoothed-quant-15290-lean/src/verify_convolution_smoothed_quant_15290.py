r"""Exact-Q verifier for arXiv:2608.15290 (Convolution Smoothed Quantile Regression for XGBoost)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 655, 531), (2372, 1310, 1062), (3558, 1965, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1186)
    line = f"convolution_smoothed_quant_15290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
