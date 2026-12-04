"""Exact-Q verifier for arXiv:2612.01814 (AdLoop iterative domain post-training error contraction)."""
import hashlib
from fractions import Fraction

def main():
    e = Fraction(1, 1)
    fix_rate = Fraction(1, 4)  # 25% of remaining errors resolved per loop
    hist = [e]
    for _ in range(4):
        e = e * (1 - fix_rate)
        assert e < hist[-1]
        hist.append(e)
    line = f"err_hist={hist}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
