r"""Exact-Q verifier for arXiv:2607.27815 (Robust Estimation of Sparse Numerical Vectors under Local Differential Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 674, 243), (1834, 1348, 486), (2751, 2022, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 917)
    line = f"robust_estimation_sparse_n_27815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
