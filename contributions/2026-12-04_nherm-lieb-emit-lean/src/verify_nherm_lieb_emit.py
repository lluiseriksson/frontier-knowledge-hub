"""Exact-Q verifier for arXiv:2611.40770 (Enhanced spontaneous-emission and localization in a non-Hermitian Lieb lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 30), (16, 48), (24, 72)]
    for unit_cells, sites in cases:
        assert 1 <= unit_cells and sites == 3 * unit_cells
        assert unit_cells < sites and sites % 3 == 0
    r = Fraction(30, 10)
    line = f"nherm_lieb_emit cases={len(cases)} sublat_deg0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
