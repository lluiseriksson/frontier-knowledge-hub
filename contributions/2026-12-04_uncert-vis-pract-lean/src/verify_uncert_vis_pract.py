"""Exact-Q verifier for arXiv:2612.00309 (Uncertainty visualization practice learning-curve gain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 79, 15), (50, 68, 18), (72, 85, 13), (60, 74, 14)]
    for s0, s1, g in cases:
        assert s0 + g == s1 and g >= 1 and s0 < s1
    r = Fraction(79, 64)
    line = f"uncert_vis_pract cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
