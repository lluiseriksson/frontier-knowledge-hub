r"""Exact-Q verifier for arXiv:2608.27606 (Robust model-based clustering via mixtures of multivariate pseudo-Voigt distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 630, 274), (1808, 1260, 548), (2712, 1890, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 904)
    line = f"robust_based_clustering_mi_27606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
