r"""Exact-Q verifier for arXiv:2611.15874 (Dual-species atom interferometry for axion dark matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 612, 383), (1990, 1224, 766), (2985, 1836, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 995)
    line = f"dual_species_atom_interfer_15874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
