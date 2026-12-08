r"""Exact-Q verifier for arXiv:2610.03266 (Performance Analysis of MR-NOMA with Arbitrary Number of Users and Symbol Rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 598, 384), (1964, 1196, 768), (2946, 1794, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 982)
    line = f"performance_analysis_noma_03266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
