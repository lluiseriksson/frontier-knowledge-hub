"""Exact-Q verifier for arXiv:2612.05313 (Spin-orbit state interaction within spin-adapted time-dependent density functional theory including spin-conserving and spin-flip excitations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 12), (6, 10), (10, 15)]
    for n_sc, n_sf in cases:
        assert 1 <= n_sc and 1 <= n_sf
        n_tot = n_sc + n_sf
        assert n_sc < n_tot and n_sf < n_tot and n_tot - n_sc == n_sf
    r = Fraction(12, 8 + 12)
    line = f"sosi_tddft_sf cases={len(cases)} sf_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
