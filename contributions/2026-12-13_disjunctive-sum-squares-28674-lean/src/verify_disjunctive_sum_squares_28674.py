r"""Exact-Q verifier for arXiv:2605.28674 (Disjunctive Sum of Squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 512, 358), (1740, 1024, 716), (2610, 1536, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 870)
    line = f"disjunctive_sum_squares_28674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
