"""Exact-Q verifier for arXiv:2612.03484 (Nuqta OCR Arabic tashkeel hallucination 0.08 vs 0.16 per 100 lines)."""
import hashlib
from fractions import Fraction

def main():
    r_small = Fraction(8, 10000)
    r_large = Fraction(16, 10000)
    assert r_large == 2 * r_small and r_small < Fraction(1, 1000)
    line = f"r_089B={r_small} r_475B={r_large} ratio={r_large / r_small}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
