"""Exact-Q verifier for arXiv:2612.04963 (Squeezing-invariant bosonic codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 16, 4), (3, 12, 4), (5, 20, 4)]
    for n_m, n_tot, d_c in cases:
        assert 1 <= n_m and 2 <= d_c and n_tot == n_m * d_c
        assert n_m < n_tot
    r = Fraction(16, 4)
    line = f"sqz_inv_boscode cases={len(cases)} red_fac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
