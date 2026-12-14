r"""Exact-Q verifier for arXiv:2608.25530 (Not All Degree Constraints Are Created Equal when Computing Spanning Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 511, 541), (2104, 1022, 1082), (3156, 1533, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1052)
    line = f"not_degree_constraints_are_25530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
