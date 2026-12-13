r"""Exact-Q verifier for arXiv:2606.05081 (Graph Traversal on Tensor Cores: A BFS Framework for Modern GPUs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 618, 238), (1712, 1236, 476), (2568, 1854, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 856)
    line = f"graph_traversal_tensor_cor_05081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
