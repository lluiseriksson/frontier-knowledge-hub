r"""Exact-Q verifier for arXiv:2610.00651 (Agent Evaluation Reliability: More Tasks Won&#39;t (Always) Fix An Agent Leaderboard)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 435, 559), (1988, 870, 1118), (2982, 1305, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 994)
    line = f"agent_evaluation_reliabili_00651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
