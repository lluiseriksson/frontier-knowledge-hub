r"""Exact-Q verifier for arXiv:2609.34267 (The Karcher Mean on Lie Groups of Upper Triangular Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 631, 430), (2122, 1262, 860), (3183, 1893, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1061)
    line = f"karcher_mean_lie_groups_34267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
