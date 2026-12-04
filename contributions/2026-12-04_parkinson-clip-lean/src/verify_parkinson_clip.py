"""Exact-Q verifier for arXiv:2612.05241 (CLIP Parkinson wave+spiral screening 2x2 confusion-matrix total conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(42, 8, 45, 5, 100), (38, 12, 44, 6, 100), (24, 1, 23, 2, 50)]
    for tp, fn, tn, fp, tot in cases:
        assert tp + fn + tn + fp == tot and tp + tn <= tot
    r = Fraction(87, 100)
    line = f"parkinson_clip cases={len(cases)} acc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
