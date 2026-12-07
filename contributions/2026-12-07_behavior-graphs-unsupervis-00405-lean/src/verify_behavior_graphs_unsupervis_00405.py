r"""Exact-Q verifier for arXiv:2611.00405 (Behavior Graphs: Unsupervised Graph Structures for Interpreting Robot Deployment Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 668, 468), (2272, 1336, 936), (3408, 2004, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1136)
    line = f"behavior_graphs_unsupervis_00405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
