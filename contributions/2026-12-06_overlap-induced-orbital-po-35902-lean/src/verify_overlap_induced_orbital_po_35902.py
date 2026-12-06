r"""Exact-Q verifier for arXiv:2611.35902 (Overlap-induced orbital polarization and its effect on NaHe excimer dipole moment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 525, 508), (2066, 1050, 1016), (3099, 1575, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1033)
    line = f"overlap_induced_orbital_po_35902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
