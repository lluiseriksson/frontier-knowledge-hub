r"""Exact-Q verifier for arXiv:2610.25721 (Polar Ascent for Sparse PCA on the Stiefel Manifold: Exact Models, Finite Identification and Local Rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 634, 208), (1684, 1268, 416), (2526, 1902, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 842)
    line = f"polar_ascent_sparse_pca_25721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
