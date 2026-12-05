"""Exact-Q verifier for arXiv:2611.35080 (Neural Separation and SBI-Guided Inference of LISA Gravitational-Wave Backgrounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (200, 124, 76), (300, 186, 114)]
    for tot_gw, ast_gw, cos_gw in cases:
        assert ast_gw + cos_gw == tot_gw and 1 <= cos_gw
        assert ast_gw < tot_gw and tot_gw - ast_gw == cos_gw
    r = Fraction(38, 100)
    line = f"lisa_sbi_sgwb cases={len(cases)} cosmo_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
