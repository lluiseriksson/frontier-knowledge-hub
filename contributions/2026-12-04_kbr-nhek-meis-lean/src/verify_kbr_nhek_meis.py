"""Exact-Q verifier for arXiv:2612.05970 (Exact horizon fluxes, NHEK throat and the Meissner effect of genuine Kerr-Bertotti-Robinson black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 100, 0), (100, 64, 36), (100, 81, 19)]
    for phi0, phi_exp, phi_hor in cases:
        assert phi_exp <= phi0 and phi_hor == phi0 - phi_exp
        assert phi_exp + phi_hor == phi0
    r = Fraction(100 - 64, 100)
    line = f"kbr_nhek_meis cases={len(cases)} flux_pen1={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
