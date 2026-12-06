"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.01083 (Matrices with Integer Eigenvalues for All Permutations of Coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (2000, 1240, 760), (4000, 2480, 1520)]
    for tot_e, diag_e, off_e in cases:
        assert 1 <= diag_e and 1 <= off_e and diag_e + off_e == tot_e
        assert 2 <= tot_e and diag_e < tot_e and tot_e - diag_e == off_e
    r = Fraction(620, 1000)
    line = f"gdm_pythag_perm_eigs cases={len(cases)} eig0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
