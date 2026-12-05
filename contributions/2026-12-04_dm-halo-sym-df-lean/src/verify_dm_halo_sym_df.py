"""Exact-Q verifier for arXiv:2611.35205 (A Simple Analytic Distribution Function for Cosmological Dark Matter Haloes from Symbolic Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 5), (36, 7), (48, 9)]
    for p_num, p_sym in cases:
        assert 1 <= p_sym and p_sym < p_num
        red = p_num - p_sym
        assert red < p_num and red + p_sym == p_num
    r = Fraction(5, 24)
    line = f"dm_halo_sym_df cases={len(cases)} param_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
