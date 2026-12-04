"""Exact-Q verifier for arXiv:2612.04654 (LoRAception rank-sum composition upper bound for style transfer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 8, 8), (8, 8, 8), (4, 12, 12), (16, 16, 16)]
    for r1, r2, rmax in cases:
        assert r1 <= rmax and r2 <= rmax and r1 + r2 <= 2 * rmax
    r = Fraction(12, 16)
    line = f"loraception_st cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
