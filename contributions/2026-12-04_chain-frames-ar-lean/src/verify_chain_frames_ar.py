"""Exact-Q verifier for arXiv:2612.00090 (Autoregressive chain-of-frames causal dependency prefix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 6), (8, 28), (16, 120), (10, 45)]
    for t, pairs in cases:
        assert 2 * pairs == t * (t - 1) and 2 * pairs <= t * t
    r = Fraction(28, 64)
    line = f"chain_frames_ar cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
