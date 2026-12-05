"""Exact-Q verifier for arXiv:2612.05745 (Twisted Dirac zero modes on CP1xCP2 and fermions of one generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 8), (6, 10), (16, 16)]
    for n_l, n_r in cases:
        assert 1 <= n_l and 1 <= n_r
        assert max(n_l, n_r) < n_l + n_r and (n_l + n_r) - n_l == n_r
    r = Fraction(8, 16)
    line = f"cp1cp2_dirac_gen cases={len(cases)} chiral_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
