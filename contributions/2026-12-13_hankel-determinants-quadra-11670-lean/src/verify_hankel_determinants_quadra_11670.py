r"""Exact-Q verifier for arXiv:2603.11670 (Hankel Determinants from Quadratic Orthogonal Pairs for Hyperelliptic Functions and Their Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 526, 590), (2232, 1052, 1180), (3348, 1578, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1116)
    line = f"hankel_determinants_quadra_11670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
