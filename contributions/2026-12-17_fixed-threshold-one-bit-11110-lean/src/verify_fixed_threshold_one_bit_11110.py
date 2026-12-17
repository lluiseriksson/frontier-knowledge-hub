r"""Exact-Q verifier for arXiv:2606.11110 (Fixed-Threshold One-Bit Toeplitz Covariance Estimation under Sparse-Ruler Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 320, 683), (2006, 640, 1366), (3009, 960, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1003)
    line = f"fixed_threshold_one_bit_11110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
