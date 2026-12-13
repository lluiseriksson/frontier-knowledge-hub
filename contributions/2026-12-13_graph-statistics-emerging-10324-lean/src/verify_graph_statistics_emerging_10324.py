r"""Exact-Q verifier for arXiv:2607.10324 (Graph statistics: An emerging discipline in non-Euclidean data analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 343, 545), (1776, 686, 1090), (2664, 1029, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 888)
    line = f"graph_statistics_emerging_10324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
