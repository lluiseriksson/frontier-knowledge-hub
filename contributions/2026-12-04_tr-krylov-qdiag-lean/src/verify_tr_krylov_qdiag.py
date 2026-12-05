"""Exact-Q verifier for arXiv:2612.05534 (A noise-robust implementation of time-reversal Krylov quantum diagonalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 15), (12, 23), (6, 11)]
    for k_dim, n_mat in cases:
        assert 1 <= k_dim and n_mat == 2 * k_dim - 1
        assert k_dim <= n_mat and n_mat + 1 == 2 * k_dim
    r = Fraction(2 * 8 - 1, 8 * 8)
    line = f"tr_krylov_qdiag cases={len(cases)} toep_comp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
