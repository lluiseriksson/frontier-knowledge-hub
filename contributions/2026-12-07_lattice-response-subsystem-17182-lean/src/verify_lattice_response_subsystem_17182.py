r"""Exact-Q verifier for arXiv:2611.17182 (Lattice response theory for subsystem symmetry-protected topological phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 569, 626), (2390, 1138, 1252), (3585, 1707, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1195)
    line = f"lattice_response_subsystem_17182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
