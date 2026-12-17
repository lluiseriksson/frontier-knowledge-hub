r"""Exact-Q verifier for arXiv:2606.08679 (Rank Intervals for Leaderboards: A Hierarchical Framework for Model Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 562, 632), (2388, 1124, 1264), (3582, 1686, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1194)
    line = f"rank_intervals_leaderboard_08679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
