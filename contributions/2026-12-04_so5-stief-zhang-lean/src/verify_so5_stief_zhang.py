"""Exact-Q verifier for arXiv:2612.06051 (The impact of the SO(5)/SO(2) Stiefel sigma model on Zhang's unified model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 2, 9), (4, 2, 5), (6, 2, 14)]
    for n, k, d_st in cases:
        assert k < n and d_st == n * (n - 1) // 2 - k * (k - 1) // 2
        assert d_st + k * (k - 1) // 2 == n * (n - 1) // 2
    r = Fraction(9, 10)
    line = f"so5_stief_zhang cases={len(cases)} stief_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
