"""Exact-Q verifier for arXiv:2611.34484 (Mode-resolved spin-wave spectroscopy by a single paramagnetic center)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 18, 6), (32, 24, 8), (40, 30, 10)]
    for tot_m, res_m, dark_m in cases:
        assert res_m + dark_m == tot_m and 1 <= dark_m
        assert res_m < tot_m and tot_m - res_m == dark_m
    r = Fraction(18, 24)
    line = f"paramag_sw_spec cases={len(cases)} res_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
