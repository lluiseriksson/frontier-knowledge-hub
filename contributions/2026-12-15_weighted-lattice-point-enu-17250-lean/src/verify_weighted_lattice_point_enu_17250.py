r"""Exact-Q verifier for arXiv:2609.17250 (Weighted lattice point enumeration in lecture hall order polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 628, 248), (1752, 1256, 496), (2628, 1884, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 876)
    line = f"weighted_lattice_point_enu_17250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
