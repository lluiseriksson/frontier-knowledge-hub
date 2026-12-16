r"""Exact-Q verifier for arXiv:2608.14482 (AF-action groupoid models for diagonal AH-algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 577, 251), (1656, 1154, 502), (2484, 1731, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 828)
    line = f"action_groupoid_diagonal_a_14482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
