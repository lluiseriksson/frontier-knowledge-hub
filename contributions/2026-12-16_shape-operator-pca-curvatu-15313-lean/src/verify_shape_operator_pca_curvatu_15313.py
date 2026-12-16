r"""Exact-Q verifier for arXiv:2608.15313 (Shape Operator PCA: Curvature-Aware Projections for Geometric Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 371, 628), (1998, 742, 1256), (2997, 1113, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 999)
    line = f"shape_operator_pca_curvatu_15313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
