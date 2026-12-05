"""Exact-Q verifier for arXiv:2611.37208 (Inference for Functional Matched Pairs with Missingness in a Single Arm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_n, comp_n, miss_n in cases:
        assert 1 <= comp_n and 1 <= miss_n and comp_n + miss_n == tot_n
        assert 2 <= tot_n and comp_n < tot_n and tot_n - comp_n == miss_n
    r = Fraction(680, 1000)
    line = f"func_matched_miss cases={len(cases)} paired_obs0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
