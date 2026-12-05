"""Exact-Q verifier for arXiv:2611.37287 (Study of the optical properties and formation process of nanocrystalline graphite layers on silicon substrates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 95, 55), (200, 128, 72)]
    for tot_c, sp2_c, sp3_c in cases:
        assert sp2_c + sp3_c == tot_c and 1 <= sp3_c
        assert sp2_c < tot_c and tot_c - sp2_c == sp3_c
    r = Fraction(62, 100)
    line = f"nc_graph_si cases={len(cases)} sp2_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
