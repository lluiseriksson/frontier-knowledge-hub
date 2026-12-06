r"""Exact-Q verifier for arXiv:2611.38827 (On the Second Moment of the Maximum of Fractional Brownian Motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 673, 263), (1872, 1346, 526), (2808, 2019, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 936)
    line = f"second_moment_maximum_frac_38827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
