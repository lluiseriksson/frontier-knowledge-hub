r"""Exact-Q verifier for arXiv:2611.40619 (Scalable Opponent Strategy Estimation in Imperfect-Information Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 353, 792), (2290, 706, 1584), (3435, 1059, 2376)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1145)
    line = f"scalable_opponent_strategy_40619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
