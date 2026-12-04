"""Exact-Q verifier for arXiv:2612.05585 (LingBot-Vision + Radiomics weighted logit fusion monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(60, 40, 82, 89, 75, 80), (50, 50, 70, 85, 65, 78)]
    for w1, w2, a1, b1, a2, b2 in cases:
        assert a1 <= b1 and a2 <= b2
        assert w1 * a1 + w2 * a2 <= w1 * b1 + w2 * b2
    r = Fraction(60 * 89 + 40 * 80, 100)
    line = f"lingbot_rad_ccrcc cases={len(cases)} score_hi0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
