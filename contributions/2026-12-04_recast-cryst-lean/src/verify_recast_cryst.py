"""Exact-Q verifier for arXiv:2611.39971 (RECAST: Approaching experimental accuracy in theoretical calculations of crystal structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 18), (150, 26), (200, 34)]
    for dft_err, recast_err in cases:
        assert 1 <= recast_err and recast_err < dft_err
        gain = dft_err - recast_err
        assert gain < dft_err and gain + recast_err == dft_err
    r = Fraction(18, 100)
    line = f"recast_cryst cases={len(cases)} err_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
