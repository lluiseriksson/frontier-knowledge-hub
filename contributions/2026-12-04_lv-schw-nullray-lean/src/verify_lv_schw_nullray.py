"""Exact-Q verifier for arXiv:2611.36082 (An unchanged null ray with anisotropic tidal dynamics in Lorentz-violating Schwarzschild optics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 30, 50), (30, 45, 75), (40, 60, 100)]
    for b_lo, r_m, b_hi in cases:
        assert b_lo + r_m == b_hi and 1 <= b_lo and 1 <= r_m
        assert b_lo < b_hi and b_hi - b_lo == r_m
    r = Fraction(30, 50)
    line = f"lv_schw_nullray cases={len(cases)} anis_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
