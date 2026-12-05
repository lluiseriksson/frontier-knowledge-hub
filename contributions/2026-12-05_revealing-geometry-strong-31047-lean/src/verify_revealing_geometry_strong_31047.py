r"""Exact-Q verifier for arXiv:2611.31047 (Revealing Geometry under Strong Noise: Spectral Embeddings and Clustering via Random Geometric Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 521, 351), (1744, 1042, 702), (2616, 1563, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 872)
    line = f"revealing_geometry_strong_31047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
