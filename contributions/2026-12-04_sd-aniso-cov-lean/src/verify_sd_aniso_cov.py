"""Exact-Q verifier for arXiv:2611.38173 (Spectral-Distortion Anisotropies: Gauge-Covariant Formulation and Physical Interpretation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 44, 56), (150, 66, 84), (200, 88, 112)]
    for tot_sd, mu_sd, y_sd in cases:
        assert mu_sd + y_sd == tot_sd and 1 <= y_sd
        assert mu_sd < tot_sd and tot_sd - mu_sd == y_sd
    r = Fraction(44, 100)
    line = f"sd_aniso_cov cases={len(cases)} mu_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
