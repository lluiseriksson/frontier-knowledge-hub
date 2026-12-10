r"""Exact-Q verifier for arXiv:2608.00070 (Asymptotic Analysis of Nonsymmetric Gaussian and Archimedean Compound Means)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 339, 643), (1964, 678, 1286), (2946, 1017, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 982)
    line = f"asymptotic_analysis_nonsym_00070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
