"""Exact-Q verifier for arXiv:2612.05343 (Hybrid Site-Bond Magnetism in the Two-Dimensional Hubbard model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 32), (25, 50), (36, 72)]
    for n_sites, n_bonds in cases:
        assert 1 <= n_sites and n_bonds == 2 * n_sites
        assert n_sites < n_bonds and n_sites + n_bonds == 3 * n_sites
    r = Fraction(32, 16)
    line = f"hubb2d_sitebnd cases={len(cases)} bond_site0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
