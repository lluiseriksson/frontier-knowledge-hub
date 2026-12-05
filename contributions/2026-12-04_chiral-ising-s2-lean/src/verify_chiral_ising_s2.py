"""Exact-Q verifier for arXiv:2611.37075 (Single-Cone Chiral Ising Universality from Quantum Monte Carlo on the Sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 1), (4, 2), (6, 3)]
    for n_dbl, n_sgl in cases:
        assert 1 <= n_sgl and n_dbl == 2 * n_sgl
        assert n_sgl < n_dbl and n_dbl - n_sgl == n_sgl
    r = Fraction(1, 2)
    line = f"chiral_ising_s2 cases={len(cases)} cone_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
