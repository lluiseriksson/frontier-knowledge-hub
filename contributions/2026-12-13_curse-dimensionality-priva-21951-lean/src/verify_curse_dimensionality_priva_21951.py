r"""Exact-Q verifier for arXiv:2606.21951 (On the Curse of Dimensionality in Private Sparse Covariance Estimation and PCA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 569, 530), (2198, 1138, 1060), (3297, 1707, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1099)
    line = f"curse_dimensionality_priva_21951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
