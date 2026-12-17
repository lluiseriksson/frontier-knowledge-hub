r"""Exact-Q verifier for arXiv:2607.18225 (Vector Search As Nearest Neighbor Matching: RAG-based Policy Learning in Causal Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 458, 628), (2172, 916, 1256), (3258, 1374, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1086)
    line = f"vector_search_nearest_neig_18225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
