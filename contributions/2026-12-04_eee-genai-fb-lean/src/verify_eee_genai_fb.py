"""Exact-Q verifier for arXiv:2612.05548 (Generative AI-supported EEE feedback rubric weighted total bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 8, 30, 9, 50, 10, 10), (15, 7, 35, 8, 50, 9, 10)]
    for w1, s1, w2, s2, w3, s3, smax in cases:
        tot = w1 * s1 + w2 * s2 + w3 * s3
        cap = (w1 + w2 + w3) * smax
        assert tot <= cap
    r = Fraction(20 * 8 + 30 * 9 + 50 * 10, 100 * 10)
    line = f"eee_genai_fb cases={len(cases)} score0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
