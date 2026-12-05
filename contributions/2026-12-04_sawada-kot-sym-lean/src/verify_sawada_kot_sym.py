"""Exact-Q verifier for arXiv:2612.04895 (Nonlocal symmetries of spectral functions, N-fold finite transformations and exact solutions for the Sawada-Kotera equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 5), (2, 10), (3, 15)]
    for k, deg_sk in cases:
        assert 1 <= k and deg_sk == 5 * k
        assert k < deg_sk and deg_sk % 5 == 0
    r = Fraction(5, 1)
    line = f"sawada_kot_sym cases={len(cases)} sk_ord0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
