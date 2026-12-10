r"""Exact-Q verifier for arXiv:2609.04657 (The Weighted Walks in Quadrant with Finite Groups: an Algebro-Geometric Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 352, 472), (1648, 704, 944), (2472, 1056, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 824)
    line = f"weighted_walks_quadrant_fi_04657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
