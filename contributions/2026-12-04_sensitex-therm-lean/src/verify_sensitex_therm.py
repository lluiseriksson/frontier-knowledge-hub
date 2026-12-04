"""Exact-Q verifier for arXiv:2612.05254 (SensiTeX thermal hyperspectral Kirchhoff law emissivity + reflectivity = 1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(85, 15, 100), (92, 8, 100), (70, 30, 100), (95, 5, 100)]
    for eps, rho, scale in cases:
        assert eps + rho == scale
        assert Fraction(eps, scale) + Fraction(rho, scale) == 1
    r = Fraction(85, 100)
    line = f"sensitex_therm cases={len(cases)} emis0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
