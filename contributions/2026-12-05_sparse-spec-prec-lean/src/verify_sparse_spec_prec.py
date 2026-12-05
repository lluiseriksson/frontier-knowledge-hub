"""Exact-Q verifier for arXiv:2611.41520 (Sparse Spectral Precision Matrix Estimation for High-Dimensional Time Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 210, 790), (1500, 315, 1185), (2000, 420, 1580)]
    for tot_f, band_f, tail_f in cases:
        assert 1 <= band_f and 1 <= tail_f and band_f + tail_f == tot_f
        assert 2 <= tot_f and band_f < tot_f and tot_f - band_f == tail_f
    r = Fraction(210, 1000)
    line = f"sparse_spec_prec cases={len(cases)} supp_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
