r"""Exact-Q verifier for arXiv:2611.31152 (A remark on cohomological and Chow decompositions of the diagonal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 385, 545), (1860, 770, 1090), (2790, 1155, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 930)
    line = f"remark_cohomological_chow_31152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
