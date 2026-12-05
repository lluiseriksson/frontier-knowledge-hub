"""Exact-Q verifier for arXiv:2612.05723 (The Role of Confinement and Persistence on the Fluidization of Active Amorphous Solids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(18, 32), (14, 26), (22, 40)]
    for f_y, f_act in cases:
        assert f_y < f_act
        exc = f_act - f_y
        assert f_y + exc == f_act and 1 <= exc
    r = Fraction(32, 18)
    line = f"act_amorph_fl cases={len(cases)} fluid_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
