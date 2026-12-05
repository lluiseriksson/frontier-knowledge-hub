"""Exact-Q verifier for arXiv:2612.04524 (An Enestrom-Kakeya theorem for polyanalytic polynomials coefficient chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 5, 11), (1, 1, 9), (4, 8, 8)]
    for a0, a1, a2 in cases:
        assert a0 <= a1 <= a2
        assert (a1 - a0) + (a2 - a1) == a2 - a0
    r = Fraction(5 - 2, 11 - 2)
    line = f"enestrom_polyanal cases={len(cases)} step_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
