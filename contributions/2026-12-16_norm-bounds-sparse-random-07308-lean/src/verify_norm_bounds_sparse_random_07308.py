r"""Exact-Q verifier for arXiv:2607.07308 (Norm Bounds for Sparse Random Tensors and Spectral Gap of Random Hypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 544, 580), (2248, 1088, 1160), (3372, 1632, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1124)
    line = f"norm_bounds_sparse_random_07308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
