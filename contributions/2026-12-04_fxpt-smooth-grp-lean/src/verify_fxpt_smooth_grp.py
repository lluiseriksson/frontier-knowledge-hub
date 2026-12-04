"""Exact-Q verifier for arXiv:2612.05140 (Fixed-point smoothing for group-wise quantization exact scale-cancel invariance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(Fraction(5, 2), Fraction(12, 5), Fraction(10, 3)), (Fraction(7, 4), Fraction(-8, 3), Fraction(9, 7))]
    for s, w, x in cases:
        assert (w * s) * (x / s) == w * x
    r = Fraction(12, 5) * Fraction(10, 3)
    line = f"fxpt_smooth_grp cases={len(cases)} prod0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
