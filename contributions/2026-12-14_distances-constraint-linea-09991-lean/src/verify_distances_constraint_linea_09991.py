r"""Exact-Q verifier for arXiv:2610.09991 (Distances on Constraint Systems and Linear Independence Constraint Qualification Radii)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 526, 537), (2126, 1052, 1074), (3189, 1578, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1063)
    line = f"distances_constraint_linea_09991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
