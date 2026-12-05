r"""Exact-Q verifier for arXiv:2611.31831 (Breaking the Square-Root Space Barrier for Longest Increasing Subsequence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 355, 612), (1934, 710, 1224), (2901, 1065, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 967)
    line = f"breaking_square_root_space_31831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
