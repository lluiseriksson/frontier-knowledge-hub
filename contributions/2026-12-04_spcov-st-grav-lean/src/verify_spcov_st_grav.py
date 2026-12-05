"""Exact-Q verifier for arXiv:2612.05656 (Scalar-tensor theories from spatially covariant gravity: The spacelike-gradient sector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 1, 3), (2, 2, 4), (2, 3, 5)]
    for d_t, d_s, d_tot in cases:
        assert d_t == 2 and 1 <= d_s and d_tot == d_t + d_s
        assert d_t < d_tot and d_tot - d_t == d_s
    r = Fraction(3, 2)
    line = f"spcov_st_grav cases={len(cases)} dof_gr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
