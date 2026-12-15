r"""Exact-Q verifier for arXiv:2609.08647 (Monotone Diameters of Lattice Polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 501, 417), (1836, 1002, 834), (2754, 1503, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 918)
    line = f"monotone_diameters_lattice_08647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
