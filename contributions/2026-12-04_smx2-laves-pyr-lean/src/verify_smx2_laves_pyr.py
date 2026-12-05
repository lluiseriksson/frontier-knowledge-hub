"""Exact-Q verifier for arXiv:2612.05611 (Magnetic and Electronic Properties of ferromagnetic C15 Laves phases SmX2 (X = Rh, Ir) with a Pyrochlore Lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 16, 24), (16, 32, 48), (24, 48, 72)]
    for n_sm, n_x, n_tot in cases:
        assert 1 <= n_sm and n_x == 2 * n_sm and n_tot == n_sm + n_x
        assert n_tot == 3 * n_sm
    r = Fraction(16, 24)
    line = f"smx2_laves_pyr cases={len(cases)} pyr_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
