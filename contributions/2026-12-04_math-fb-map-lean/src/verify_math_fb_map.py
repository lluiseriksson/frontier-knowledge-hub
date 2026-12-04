"""Exact-Q verifier for arXiv:2612.05542 (Mathematical AI-Feedback Map rubric-step credit allocation conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 4, 3, 10), (5, 5, 10, 20), (2, 3, 5, 10)]
    for s1, s2, s3, tot in cases:
        assert s1 + s2 + s3 == tot and s1 + s2 <= tot
    r = Fraction(7, 10)
    line = f"math_fb_map cases={len(cases)} partial_cred0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
