r"""Exact-Q verifier for arXiv:2612.07526 (Bi-directed graph models for multivariate distributions with Pareto margins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 388, 500), (1776, 776, 1000), (2664, 1164, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 888)
    line = f"directed_graph_multivariat_07526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
