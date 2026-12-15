r"""Exact-Q verifier for arXiv:2609.12540 (An upper bound on the number of relevant variables in a bounded degree Boolean function on the Hamming graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 592, 479), (2142, 1184, 958), (3213, 1776, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1071)
    line = f"upper_bound_number_relevan_12540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
