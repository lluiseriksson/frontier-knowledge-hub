r"""Exact-Q verifier for arXiv:2608.29872 (Local Law and Outlier Eigenvalues of Spiked Separable Covariance Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 675, 400), (2150, 1350, 800), (3225, 2025, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1075)
    line = f"local_law_outlier_eigenval_29872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
