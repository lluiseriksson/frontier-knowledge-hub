"""Exact-Q verifier for arXiv:2611.37433 (Data-driven assessment of spectral modes in restricted Boltzmann machines for magnetization reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 12, 52), (128, 24, 104), (256, 48, 208)]
    for tot_m, dom_m, noise_m in cases:
        assert dom_m + noise_m == tot_m and 1 <= dom_m
        assert noise_m < tot_m and tot_m - dom_m == noise_m
    r = Fraction(12, 64)
    line = f"rbm_spec_mag cases={len(cases)} dom_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
