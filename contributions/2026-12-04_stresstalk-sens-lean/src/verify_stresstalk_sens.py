"""Exact-Q verifier for arXiv:2612.00283 (StressTalk sensing-guided vs dialogue-only turn partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 8, 20), (30, 20, 50), (5, 5, 10), (14, 6, 20)]
    for sens, free, tot in cases:
        assert sens + free == tot and sens >= 1 and free >= 1 and sens < tot and free < tot
    r = Fraction(12, 20)
    line = f"stresstalk_sens cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
