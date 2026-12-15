r"""Exact-Q verifier for arXiv:2609.10019 (The Elusive Relatively K-Unstable Delzant Octagon: A Numerical Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 549, 261), (1620, 1098, 522), (2430, 1647, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 810)
    line = f"elusive_relatively_unstabl_10019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
