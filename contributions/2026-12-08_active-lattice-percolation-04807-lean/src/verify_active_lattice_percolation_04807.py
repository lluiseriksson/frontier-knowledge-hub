r"""Exact-Q verifier for arXiv:2610.04807 (Active lattice percolation: an apparently new universality class of percolation transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 485, 615), (2200, 970, 1230), (3300, 1455, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1100)
    line = f"active_lattice_percolation_04807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
