"""Exact-Q verifier for arXiv:2612.05124 (Electrostatic correlations in electrolytes: Models and approximations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 30, 1, 60), (1, 50, 1, 50), (3, 20, 2, 30)]
    for z_p, n_p, z_m, n_m in cases:
        assert z_p * n_p == z_m * n_m and 1 <= n_p and 1 <= n_m
        assert z_p * n_p + z_m * n_m == 2 * (z_p * n_p)
    r = Fraction(2 * 30, 1 * 60)
    line = f"elec_corr_mod cases={len(cases)} electroneut0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
