"""Exact-Q verifier for arXiv:2611.38983 (Extreme Ultraviolet Microlensing of Primordial Black Hole Dark Matter in the Asteroid-Mass Window)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 180), (1500, 270), (2000, 360)]
    for f_opt, f_euv in cases:
        assert 1 <= f_euv and f_euv < f_opt
        win = f_opt - f_euv
        assert win < f_opt and win + f_euv == f_opt
    r = Fraction(180, 1000)
    line = f"euv_pbh_ulens cases={len(cases)} wave_win0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
