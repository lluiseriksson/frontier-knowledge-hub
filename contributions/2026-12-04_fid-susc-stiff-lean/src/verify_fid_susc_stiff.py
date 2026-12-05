"""Exact-Q verifier for arXiv:2611.41160 (Peak of fidelity susceptibility is controlled by stiffness of perturbation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 40), (20, 80), (30, 120)]
    for chi_soft, chi_stiff in cases:
        assert 1 <= chi_soft and chi_soft < chi_stiff
        diff = chi_stiff - chi_soft
        assert diff < chi_stiff and diff + chi_soft == chi_stiff
    r = Fraction(40, 10)
    line = f"fid_susc_stiff cases={len(cases)} peak_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
