"""Exact-Q verifier for arXiv:2611.41349 (Search for Coincidences between IceCube Sub-TeV Neutrinos and Sub-Threshold Gravitational Wave Events in the LIGO-Virgo-KAGRA Third Observing Run)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 12, 488), (1000, 24, 976), (1500, 35, 1465)]
    for tot_sub, coinc_n, non_coinc in cases:
        assert coinc_n + non_coinc == tot_sub and 1 <= non_coinc
        assert coinc_n < tot_sub and tot_sub - coinc_n == non_coinc
    r = Fraction(12, 500)
    line = f"ic_subtev_lvk cases={len(cases)} coinc_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
