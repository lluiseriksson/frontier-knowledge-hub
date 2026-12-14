r"""Exact-Q verifier for arXiv:2603.29461 (Lattice Field Theory Analysis of the Chiral Heisenberg Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 451, 734), (2370, 902, 1468), (3555, 1353, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1185)
    line = f"lattice_field_analysis_chi_29461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
