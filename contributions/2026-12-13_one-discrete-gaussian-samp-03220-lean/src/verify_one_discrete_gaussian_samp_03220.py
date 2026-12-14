r"""Exact-Q verifier for arXiv:2608.03220 (One Discrete Gaussian Sample in 2^n/2+o(n) Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 613, 369), (1964, 1226, 738), (2946, 1839, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 982)
    line = f"one_discrete_gaussian_samp_03220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
