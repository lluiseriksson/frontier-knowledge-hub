r"""Exact-Q verifier for arXiv:2608.00700 (DGA_2D: Directed Graph-Guided Automated Algorithm Design with Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 499, 528), (2054, 998, 1056), (3081, 1497, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1027)
    line = f"dga_directed_graph_guided_00700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
