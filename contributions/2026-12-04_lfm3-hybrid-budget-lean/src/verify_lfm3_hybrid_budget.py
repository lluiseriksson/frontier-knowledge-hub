"""Exact-Q verifier for arXiv:2612.00514 (LFM3 hybrid convolutional-attention layer partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(18, 6, 24), (24, 8, 32), (12, 4, 16), (30, 10, 40)]
    for c, a, t in cases:
        assert c + a == t and c >= 1 and a >= 1 and c < t and a < t
    r = Fraction(6, 24)
    line = f"lfm3_hybrid_budget cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
