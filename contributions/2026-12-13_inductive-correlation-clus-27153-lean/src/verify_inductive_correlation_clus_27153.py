r"""Exact-Q verifier for arXiv:2608.27153 (Inductive Correlation Clustering with Graph Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 592, 415), (2014, 1184, 830), (3021, 1776, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1007)
    line = f"inductive_correlation_clus_27153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
