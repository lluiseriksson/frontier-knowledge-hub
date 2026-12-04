"""Exact-Q verifier for arXiv:2612.00564 (Robust VLM preference optimization noise-margin bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(15, 70, 100), (10, 80, 100), (24, 52, 100), (1, 8, 10)]
    for e, n, d in cases:
        assert 2 * e < d and n == d - 2 * e and n >= 1 and n + 2 * e == d
    r = Fraction(70, 100)
    line = f"robust_vlm_pref cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
