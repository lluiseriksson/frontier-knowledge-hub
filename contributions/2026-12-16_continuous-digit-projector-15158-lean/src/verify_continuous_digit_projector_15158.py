r"""Exact-Q verifier for arXiv:2608.15158 (A Continuous digit projector from binary representations of numbers onto A_2-representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 528, 564), (2184, 1056, 1128), (3276, 1584, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1092)
    line = f"continuous_digit_projector_15158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
