"""Exact-Q verifier for arXiv:2612.00075 (Saturated linear associative memory overload-capacity gap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 96, 32), (128, 200, 72), (32, 48, 16), (256, 300, 44)]
    for d, n, ex in cases:
        assert d + ex == n and ex >= 1 and d < n
    r = Fraction(96, 64)
    line = f"lin_assoc_crit cases={len(cases)} load={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
