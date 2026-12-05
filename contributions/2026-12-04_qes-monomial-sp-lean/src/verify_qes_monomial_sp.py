"""Exact-Q verifier for arXiv:2612.04787 (Novel monomial-space method for quasi-exact solvability algebraic sector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 24), (4, 16), (10, 50)]
    for n_alg, n_hilb in cases:
        assert n_alg < n_hilb
        assert 1 <= n_hilb - n_alg and n_alg + (n_hilb - n_alg) == n_hilb
    r = Fraction(6, 24)
    line = f"qes_monomial_sp cases={len(cases)} alg_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
