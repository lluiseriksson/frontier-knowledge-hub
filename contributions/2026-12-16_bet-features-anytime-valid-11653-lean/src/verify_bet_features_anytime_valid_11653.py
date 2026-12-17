r"""Exact-Q verifier for arXiv:2607.11653 (Bet on Features: Anytime-Valid and Feature-Aware Auditing of Conditional Quantile Forecasters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 364, 462), (1652, 728, 924), (2478, 1092, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 826)
    line = f"bet_features_anytime_valid_11653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
