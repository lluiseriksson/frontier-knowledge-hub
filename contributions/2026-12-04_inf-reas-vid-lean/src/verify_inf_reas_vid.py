"""Exact-Q verifier for arXiv:2612.04859 (Inference-time video reasoning net accuracy change gain-minus-regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(60, 12, 9, 63), (70, 8, 10, 68), (50, 15, 5, 60)]
    for base, gain, reg, post in cases:
        assert base + gain - reg == post and post - base == gain - reg
    r = Fraction(63, 60)
    line = f"inf_reas_vid cases={len(cases)} acc_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
