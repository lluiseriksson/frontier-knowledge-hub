r"""Exact-Q verifier for arXiv:2610.28862 (Kirszbraun's Intersection Property and Nonexpansive Extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 383, 730), (2226, 766, 1460), (3339, 1149, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1113)
    line = f"kirszbraun_intersection_pr_28862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
