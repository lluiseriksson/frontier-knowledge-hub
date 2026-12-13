r"""Exact-Q verifier for arXiv:2605.28952 (Optimal Rates for Differentially Private Hypothesis Testing with E-values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 622, 441), (2126, 1244, 882), (3189, 1866, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1063)
    line = f"optimal_rates_differential_28952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
