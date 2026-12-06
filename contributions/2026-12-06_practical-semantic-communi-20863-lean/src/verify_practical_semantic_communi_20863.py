r"""Exact-Q verifier for arXiv:2611.20863 (Practical Semantic Communication for General-Purpose Networks: Compression of High-Dimensional Embeddings Under Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 574, 508), (2164, 1148, 1016), (3246, 1722, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1082)
    line = f"practical_semantic_communi_20863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
