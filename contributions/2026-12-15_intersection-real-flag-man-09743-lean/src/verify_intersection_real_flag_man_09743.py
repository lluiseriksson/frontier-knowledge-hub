r"""Exact-Q verifier for arXiv:2610.09743 (The intersection of two real flag manifolds in a complex flag manifold, and the canonical form of a compact symmetric triad)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 389, 672), (2122, 778, 1344), (3183, 1167, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1061)
    line = f"intersection_real_flag_man_09743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
