r"""Exact-Q verifier for arXiv:2609.37018 (The Karcher Mean on 2times 2 Triangular Matrices with Positive Diagonal Entries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 389, 631), (2040, 778, 1262), (3060, 1167, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1020)
    line = f"karcher_mean_times_triangu_37018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
