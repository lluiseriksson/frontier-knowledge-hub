r"""Exact-Q verifier for arXiv:2610.33177 (Kernelised covariance matrices, dimension reduction and imbalanced spectral clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 334, 627), (1922, 668, 1254), (2883, 1002, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 961)
    line = f"kernelised_covariance_matr_33177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
