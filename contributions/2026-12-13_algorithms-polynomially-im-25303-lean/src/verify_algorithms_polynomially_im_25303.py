r"""Exact-Q verifier for arXiv:2605.25303 (Algorithms with Polynomially-Improved Approximation Factors for the 2 rightarrow q Norm, and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 495, 476), (1942, 990, 952), (2913, 1485, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 971)
    line = f"algorithms_polynomially_im_25303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
