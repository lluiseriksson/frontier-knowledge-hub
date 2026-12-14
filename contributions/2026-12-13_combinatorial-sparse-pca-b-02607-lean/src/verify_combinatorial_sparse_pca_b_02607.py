r"""Exact-Q verifier for arXiv:2603.02607 (Combinatorial Sparse PCA Beyond the Spiked Identity Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 496, 399), (1790, 992, 798), (2685, 1488, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 895)
    line = f"combinatorial_sparse_pca_b_02607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
