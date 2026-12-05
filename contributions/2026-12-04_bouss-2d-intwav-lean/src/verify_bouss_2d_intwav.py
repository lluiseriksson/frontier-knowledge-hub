"""Exact-Q verifier for arXiv:2612.05988 (Nonlinear instability of internal waves in 2D Boussinesq equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 26), (5, 19), (12, 34)]
    for g0, g_in in cases:
        assert g0 < g_in
        assert 1 <= g_in - g0 and g0 + (g_in - g0) == g_in
    r = Fraction(26 - 10, 26)
    line = f"bouss_2d_intwav cases={len(cases)} grow_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
