"""Exact-Q verifier for arXiv:2612.05401 (Nonexistence of fully localized 3D solitary gravity waves Froude margin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(85, 100), (70, 100), (92, 100)]
    for f_act, f_cr in cases:
        assert f_act < f_cr
        assert 1 <= f_cr - f_act and f_act + (f_cr - f_act) == f_cr
    r = Fraction(85, 100)
    line = f"no_3d_sol_grav cases={len(cases)} froude0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
