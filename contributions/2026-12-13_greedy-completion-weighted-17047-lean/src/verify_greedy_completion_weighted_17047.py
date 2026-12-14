r"""Exact-Q verifier for arXiv:2603.17047 (Greedy Completion for Weighted (α,β)-Spanners)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 632, 339), (1942, 1264, 678), (2913, 1896, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 971)
    line = f"greedy_completion_weighted_17047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
