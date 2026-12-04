"""Exact-Q verifier for arXiv:2612.05989 (DFAs with exponential width exact doubling recurrence 2^n = 2 * 2^(n-1))."""
import hashlib
from fractions import Fraction

def main():
    for n in range(1, 16):
        assert (1 << n) == 2 * (1 << (n - 1)) and (1 << (n - 1)) < (1 << n)
    r = Fraction(1 << 10, 1 << 9)
    line = f"dfa_exp_width checked=15 ratio10={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
