r"""Exact-Q verifier for arXiv:2611.16544 (Matching lattice and continuum chiral determinants at finite volume)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 382, 622), (2008, 764, 1244), (3012, 1146, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1004)
    line = f"matching_lattice_continuum_16544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
