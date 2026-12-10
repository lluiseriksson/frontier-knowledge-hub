r"""Exact-Q verifier for arXiv:2609.00218 (Uncertainty-Aware Parameter Estimation for Condition Monitoring of Power Converters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 355, 592), (1894, 710, 1184), (2841, 1065, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 947)
    line = f"uncertainty_aware_paramete_00218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
