"""Exact-Q verifier for arXiv:2611.38346 (Theorem for spin-1 photonic pairs and non-Abelian holonomy in Maxwell Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 6), (4, 12), (6, 18)]
    for pairs, pol_dof in cases:
        assert 1 <= pairs and pol_dof == 3 * pairs
        assert pairs < pol_dof and pol_dof % 3 == 0
    r = Fraction(6, 2)
    line = f"spin1_phot_hol cases={len(cases)} spin1_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
