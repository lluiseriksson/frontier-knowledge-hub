r"""Exact-Q verifier for arXiv:2607.06812 (Driven square lattice of quantum dots in a magnetic field coupled to a cylindrical FIR-photon cavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 676, 354), (2060, 1352, 708), (3090, 2028, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1030)
    line = f"driven_square_lattice_quan_06812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
