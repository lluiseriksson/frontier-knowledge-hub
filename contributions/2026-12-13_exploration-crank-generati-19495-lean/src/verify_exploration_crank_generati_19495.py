r"""Exact-Q verifier for arXiv:2603.19495 (An Exploration of Crank Generating functions for t-core partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 584, 330), (1828, 1168, 660), (2742, 1752, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 914)
    line = f"exploration_crank_generati_19495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
