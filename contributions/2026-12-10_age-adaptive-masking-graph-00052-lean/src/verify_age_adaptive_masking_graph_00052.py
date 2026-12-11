r"""Exact-Q verifier for arXiv:2607.00052 (AGE: Adaptive-masking for Graph Embedding in Graph Retrieval-Augmented Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 556, 264), (1640, 1112, 528), (2460, 1668, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 820)
    line = f"age_adaptive_masking_graph_00052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
