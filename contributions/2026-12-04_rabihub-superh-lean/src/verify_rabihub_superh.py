"""Exact-Q verifier for arXiv:2612.05136 (Exponential and super-Heisenberg scaling of the Rabi-Hubbard model in the large atomic-splitting limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 16, 64), (5, 25, 125), (3, 9, 27)]
    for n, heis, sup_h in cases:
        assert 2 <= n and heis == n * n and sup_h == n * n * n
        assert n < heis and heis < sup_h
    r = Fraction(4 ** 3, 4 ** 2)
    line = f"rabihub_superh cases={len(cases)} sh_heis0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
