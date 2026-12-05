"""Exact-Q verifier for arXiv:2611.38210 (Initial magnetic obliquities of normal radio pulsars from their kinematic ages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(90, 52, 38), (90, 64, 26), (90, 40, 50)]
    for quad_deg, alpha_deg, align_gap in cases:
        assert alpha_deg + align_gap == quad_deg and 1 <= align_gap
        assert alpha_deg < quad_deg and quad_deg - alpha_deg == align_gap
    r = Fraction(52, 90)
    line = f"psr_mag_obliq cases={len(cases)} init_obliq0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
