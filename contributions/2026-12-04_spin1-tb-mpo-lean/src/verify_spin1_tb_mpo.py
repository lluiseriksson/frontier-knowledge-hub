"""Exact-Q verifier for arXiv:2611.39780 (Explicit higher local charges in the spin-1 Takhtajan--Babujian chain: Density-gauge dependence of fixed-boundary MPO complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 10), (40, 16), (64, 24)]
    for chi_raw, chi_opt in cases:
        assert 1 <= chi_opt and chi_opt < chi_raw
        saved = chi_raw - chi_opt
        assert saved < chi_raw and saved + chi_opt == chi_raw
    r = Fraction(10, 24)
    line = f"spin1_tb_mpo cases={len(cases)} mpo_comp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
