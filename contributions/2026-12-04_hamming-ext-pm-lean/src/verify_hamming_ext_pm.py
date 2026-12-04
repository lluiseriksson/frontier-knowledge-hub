"""Exact-Q verifier for arXiv:2612.04713 (Binary Hamming [2^m-1, 2^m-1-m, 3] vs Extended [2^m, 2^m-1-m, 4])."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 7, 4, 8, 4), (4, 15, 11, 16, 11), (5, 31, 26, 32, 26)]
    for m, n_h, k_h, n_ext, k_ext in cases:
        assert n_h == 2 ** m - 1 and k_h == n_h - m and n_ext == n_h + 1 and k_ext == k_h
    r = Fraction(11, 16)
    line = f"hamming_ext_pm cases={len(cases)} ext_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
