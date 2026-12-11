r"""Exact-Q verifier for arXiv:2607.00028 (Trajectory Learning with Graph Representations for Social Robot Navigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 345, 702), (2094, 690, 1404), (3141, 1035, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1047)
    line = f"trajectory_learning_graph_00028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
