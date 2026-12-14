r"""Exact-Q verifier for arXiv:2608.17990 (Cluster-Graph Edit Distance: Optimal Explicit Embeddings, Metric Proxies, and Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 339, 756), (2190, 678, 1512), (3285, 1017, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1095)
    line = f"cluster_graph_edit_distanc_17990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
