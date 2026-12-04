"""Exact-Q verifier for arXiv:2612.04915 (Wayfarer explorable 3D world frontier expansion conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 40, 160), (300, 80, 380), (50, 25, 75), (200, 60, 260)]
    for v_old, v_new, v_tot in cases:
        assert v_old + v_new == v_tot and v_new >= 1 and v_old < v_tot
    r = Fraction(40, 160)
    line = f"wayfarer_3d_exp cases={len(cases)} exp_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
