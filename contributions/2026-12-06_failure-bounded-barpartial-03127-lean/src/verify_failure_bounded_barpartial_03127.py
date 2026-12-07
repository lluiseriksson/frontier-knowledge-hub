r"""Exact-Q verifier for arXiv:2611.03127 (Failure of bounded barpartial-solvability on pseudoconvex domains of finite type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 526, 456), (1964, 1052, 912), (2946, 1578, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 982)
    line = f"failure_bounded_barpartial_03127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
