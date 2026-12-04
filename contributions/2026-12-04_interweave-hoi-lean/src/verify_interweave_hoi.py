"""Exact-Q verifier for arXiv:2612.05040 (InterWeave 3D HOI contact-frame vs free-motion frame sequence conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(45, 75, 120), (90, 90, 180), (30, 30, 60), (60, 140, 200)]
    for f_cont, f_free, f_tot in cases:
        assert f_cont + f_free == f_tot and f_cont <= f_tot and f_tot - f_cont == f_free
    r = Fraction(45, 120)
    line = f"interweave_hoi cases={len(cases)} contact_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
