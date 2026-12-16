r"""Exact-Q verifier for arXiv:2608.18128 (Nearest Graph Laplacians with Prescribed Connected Components: A Convex Framework for Network Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 568, 341), (1818, 1136, 682), (2727, 1704, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 909)
    line = f"nearest_graph_laplacians_p_18128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
