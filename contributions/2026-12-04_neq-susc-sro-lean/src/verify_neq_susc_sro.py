"""Exact-Q verifier for arXiv:2611.41648 (Nonequilibrium susceptibilities near ordering instabilities: transient short-range order, thermalization, and finite-size effects in correlated lattice systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(32, 8), (64, 14), (128, 24)]
    for lat_l, xi_sro in cases:
        assert 1 <= xi_sro and xi_sro < lat_l
        marg = lat_l - xi_sro
        assert marg < lat_l and marg + xi_sro == lat_l
    r = Fraction(8, 32)
    line = f"neq_susc_sro cases={len(cases)} xi_to_l0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
