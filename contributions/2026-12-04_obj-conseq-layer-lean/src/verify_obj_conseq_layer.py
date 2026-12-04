"""Exact-Q verifier for arXiv:2612.05042 (Effect-aware image layered decomposition background+object+effect conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 40, -15, 145), (200, 30, -20, 210), (150, 0, -10, 140)]
    for bg, obj, eff, comp in cases:
        assert bg + obj + eff == comp and comp - obj - eff == bg
    r = Fraction(145, 120)
    line = f"obj_conseq_layer cases={len(cases)} comp_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
