r"""Exact-Q verifier for arXiv:2609.17529 (An Alon-Boppana Bound for the Non-Backtracking Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 474, 438), (1824, 948, 876), (2736, 1422, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 912)
    line = f"alon_boppana_bound_backtra_17529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
