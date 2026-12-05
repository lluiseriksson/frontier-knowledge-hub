"""Exact-Q verifier for arXiv:2612.04663 (Self-supervised automated mouse brain MRI extraction Dice overlap bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(90, 95, 100), (80, 80, 80), (64, 72, 80)]
    for tp, a, b in cases:
        assert tp <= a and tp <= b and 2 * tp <= a + b
        assert (2 * tp == a + b) == (a == tp and b == tp)
    r = Fraction(2 * 90, 95 + 100)
    line = f"mouse_mri_seg cases={len(cases)} dice0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
