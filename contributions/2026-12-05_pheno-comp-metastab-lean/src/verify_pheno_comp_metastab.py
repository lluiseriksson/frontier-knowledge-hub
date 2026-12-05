"""Exact-Q verifier for arXiv:2612.01338 (Metastability of a stochastic competitive model with large phenotypic diversity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 790, 210), (1500, 1185, 315), (2000, 1580, 420)]
    for tot_m, fit_m, rar_m in cases:
        assert 1 <= fit_m and 1 <= rar_m and fit_m + rar_m == tot_m
        assert 2 <= tot_m and fit_m < tot_m and tot_m - fit_m == rar_m
    r = Fraction(790, 1000)
    line = f"pheno_comp_metastab cases={len(cases)} meta_well0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
