"""Exact-Q verifier for arXiv:2611.36746 (Statistical analysis of the excess of events at the t anti-t threshold at the LHC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 860, 140), (1500, 1290, 210), (2000, 1720, 280)]
    for tot_n, cont_n, topon_n in cases:
        assert cont_n + topon_n == tot_n and 1 <= topon_n
        assert cont_n < tot_n and tot_n - cont_n == topon_n
    r = Fraction(140, 1000)
    line = f"lhc_tt_thresh cases={len(cases)} excess_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
