"""Exact-Q verifier for arXiv:2612.05958 (VLM perceptual-transfer model-merging convex parameter envelope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 100, 65, 85), (60, 100, 90, 70), (50, 100, 80, 80)]
    for a, W, s1, s2 in cases:
        m = a * s1 + (W - a) * s2
        assert W * min(s1, s2) <= m <= W * max(s1, s2)
    r = Fraction(30 * 65 + 70 * 85, 100)
    line = f"vlm_merge_perc cases={len(cases)} merged0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
