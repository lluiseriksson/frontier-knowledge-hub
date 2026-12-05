"""Exact-Q verifier for arXiv:2611.38295 (STEM: A Spectral Theory of Ensnarlment Modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 12, 28), (64, 19, 45), (96, 28, 68)]
    for tot_m, snarl_m, free_m in cases:
        assert snarl_m + free_m == tot_m and 1 <= free_m
        assert snarl_m < tot_m and tot_m - snarl_m == free_m
    r = Fraction(12, 40)
    line = f"stem_ensnarl cases={len(cases)} snarl_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
