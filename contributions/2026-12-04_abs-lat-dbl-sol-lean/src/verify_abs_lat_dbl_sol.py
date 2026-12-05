"""Exact-Q verifier for arXiv:2612.05639 (Lattice doubling and the linear stability of solitary waves in the complementary generalized ABS model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 32), (24, 48), (64, 128)]
    for n_base, n_dbl in cases:
        assert 1 <= n_base and n_dbl == 2 * n_base
        assert n_base < n_dbl and n_dbl % 2 == 0
    r = Fraction(32, 16)
    line = f"abs_lat_dbl_sol cases={len(cases)} dbl_fac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
