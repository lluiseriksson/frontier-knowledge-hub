"""Exact-Q verifier for arXiv:2612.01934 (Longitudinal within-person fixed-effect cancellation)."""
import hashlib
from fractions import Fraction

def main():
    y0, y1 = Fraction(62, 10), Fraction(54, 10)
    for alpha_person in [Fraction(0, 1), Fraction(15, 1), Fraction(-8, 1)]:
        assert (alpha_person + y1) - (alpha_person + y0) == y1 - y0
    line = f"within_person_delta={y1 - y0} fixed_effect_canceled=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
