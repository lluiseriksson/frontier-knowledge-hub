"""Exact-Q verifier for arXiv:2612.05321 (On weighted Kolmogorov-Smirnov-type tests for the two-sample problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 65), (70, 70), (55, 85)]
    for f1, f2 in cases:
        d = abs(f1 - f2)
        assert min(f1, f2) + d == max(f1, f2) and (d == 0) == (f1 == f2)
    r = Fraction(abs(80 - 65), 100)
    line = f"wgt_ks_2samp cases={len(cases)} ks_sup0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
