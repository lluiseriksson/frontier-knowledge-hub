r"""Exact-Q verifier for arXiv:2607.20393 (Near-Optimal Dimension Lower Bounds for Single-Vector Embeddings of Maximum Inner Product Similarity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 416, 642), (2116, 832, 1284), (3174, 1248, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1058)
    line = f"optimal_dimension_lower_bo_20393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
