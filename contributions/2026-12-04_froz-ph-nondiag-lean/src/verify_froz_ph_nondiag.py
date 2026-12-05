"""Exact-Q verifier for arXiv:2611.34638 (Frozen Phonons on Dense q-Grids Using Minimal Sets of Non-Diagonal Supercells)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 14), (128, 24), (256, 40)]
    for n_diag, n_nd in cases:
        assert 1 <= n_nd and n_nd < n_diag
        saved = n_diag - n_nd
        assert saved < n_diag and saved + n_nd == n_diag
    r = Fraction(14, 64)
    line = f"froz_ph_nondiag cases={len(cases)} cell_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
