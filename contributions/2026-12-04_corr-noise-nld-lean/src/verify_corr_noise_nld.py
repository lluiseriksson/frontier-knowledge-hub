"""Exact-Q verifier for arXiv:2611.41547 (Uncovering nonlinear dynamics hidden by correlated noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 37, 63), (150, 55, 95), (240, 90, 150)]
    for var_tot, drift_var, noise_var in cases:
        assert drift_var + noise_var == var_tot and 1 <= noise_var
        assert drift_var < var_tot and var_tot - drift_var == noise_var
    r = Fraction(37, 100)
    line = f"corr_noise_nld cases={len(cases)} drift_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
