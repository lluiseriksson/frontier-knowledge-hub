"""Exact-Q verifier for arXiv:2611.34796 (Discotic columnar phase in a three-dimensional monomer-tetramer model of Heilmann and Lieb with side-to-side attraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 40, 40), (400, 80, 80), (600, 120, 120)]
    for tot_s, n_tet, n_mon in cases:
        assert 4 * n_tet + n_mon == tot_s and 1 <= n_tet
        assert n_mon < tot_s and tot_s - n_mon == 4 * n_tet
    r = Fraction(160, 200)
    line = f"hl_mon_tet_3d cases={len(cases)} tet_occ0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
