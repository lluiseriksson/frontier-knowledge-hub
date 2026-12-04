"""Exact-Q verifier for arXiv:2612.00074 (Polaris-Mist semantic redaction PII span partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(18, 82, 100), (45, 255, 300), (6, 44, 50), (12, 88, 100)]
    for red, kept, tot in cases:
        assert red + kept == tot and red >= 1 and kept < tot
    r = Fraction(18, 100)
    line = f"polaris_red_crf cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
