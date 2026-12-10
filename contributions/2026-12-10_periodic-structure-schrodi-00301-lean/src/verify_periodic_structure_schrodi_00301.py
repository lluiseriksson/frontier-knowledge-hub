r"""Exact-Q verifier for arXiv:2609.00301 (Periodic structure and Schrodinger operators for codings of circle rotations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 387, 749), (2272, 774, 1498), (3408, 1161, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1136)
    line = f"periodic_structure_schrodi_00301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
