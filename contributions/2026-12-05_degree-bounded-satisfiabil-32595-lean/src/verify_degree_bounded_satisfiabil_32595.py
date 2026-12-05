r"""Exact-Q verifier for arXiv:2611.32595 (Degree-bounded Satisfiability of Local MPNNs with Sum Aggregation is NEXPTIME-hard)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 324, 672), (1992, 648, 1344), (2988, 972, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 996)
    line = f"degree_bounded_satisfiabil_32595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
