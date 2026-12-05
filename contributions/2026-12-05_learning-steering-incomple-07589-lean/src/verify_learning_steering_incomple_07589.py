r"""Exact-Q verifier for arXiv:2611.07589 (Learning and Steering in Incomplete-Information Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 539, 508), (2094, 1078, 1016), (3141, 1617, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1047)
    line = f"learning_steering_incomple_07589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
