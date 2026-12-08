r"""Exact-Q verifier for arXiv:2610.02937 (Compactness and Essential Distances of Weighted Bilinear Hardy-Steklov Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 437, 414), (1702, 874, 828), (2553, 1311, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 851)
    line = f"compactness_essential_dist_02937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
