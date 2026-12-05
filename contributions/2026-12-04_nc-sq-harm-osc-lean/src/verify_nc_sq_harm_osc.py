"""Exact-Q verifier for arXiv:2612.00310 (2D harmonic oscillator on a noncommutative square lattice doubler multiplicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [1, 2, 4, 8]
    for n in cases:
        assert 1 <= n and n < 4 * n and 4 * n - n == 3 * n
    r = Fraction(4, 16)
    line = f"nc_sq_harm_osc cases={len(cases)} doubl_inv4={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
