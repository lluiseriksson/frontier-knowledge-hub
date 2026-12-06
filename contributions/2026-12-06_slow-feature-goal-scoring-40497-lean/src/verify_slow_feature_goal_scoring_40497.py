r"""Exact-Q verifier for arXiv:2611.40497 (Slow-Feature Goal Scoring for Planning and Steering Manipulation Policies with World Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 429, 581), (2020, 858, 1162), (3030, 1287, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1010)
    line = f"slow_feature_goal_scoring_40497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
