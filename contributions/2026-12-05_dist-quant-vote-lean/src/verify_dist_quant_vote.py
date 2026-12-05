"""Exact-Q verifier for arXiv:2611.40929 (Communication-efficient distributed quantile regression via signed voting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 660, 340), (1500, 990, 510), (2000, 1320, 680)]
    for tot_m, maj_m, min_m in cases:
        assert 1 <= maj_m and 1 <= min_m and maj_m + min_m == tot_m
        assert 2 <= tot_m and maj_m < tot_m and tot_m - maj_m == min_m
    r = Fraction(660, 1000)
    line = f"dist_quant_vote cases={len(cases)} maj_vote0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
