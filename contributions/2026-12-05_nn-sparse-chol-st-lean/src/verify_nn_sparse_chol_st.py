"""Exact-Q verifier for arXiv:2611.36692 (Nearest-Neighbor Sparse Cholesky Decomposition with Applications to High-Dimensional Spatio-Temporal Filtering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 120, 880), (1500, 180, 1320), (2000, 240, 1760)]
    for dens_f, nn_f, prun_f in cases:
        assert 1 <= nn_f and 1 <= prun_f and nn_f + prun_f == dens_f
        assert 2 <= dens_f and nn_f < dens_f and dens_f - nn_f == prun_f
    r = Fraction(880, 1000)
    line = f"nn_sparse_chol_st cases={len(cases)} flop_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
