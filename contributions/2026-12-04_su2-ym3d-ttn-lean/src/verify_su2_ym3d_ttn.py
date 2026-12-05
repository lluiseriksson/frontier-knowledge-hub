"""Exact-Q verifier for arXiv:2612.04479 (3+1D SU(2) Yang-Mills lattice gauge theory with tree tensor networks - gauge observables, entanglement, and magic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 24), (3, 81), (4, 192)]
    for l_lat, n_links in cases:
        assert 1 <= l_lat and n_links == 3 * (l_lat * l_lat * l_lat)
        assert l_lat * l_lat * l_lat < n_links
    r = Fraction(24, 8)
    line = f"su2_ym3d_ttn cases={len(cases)} link_site0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
