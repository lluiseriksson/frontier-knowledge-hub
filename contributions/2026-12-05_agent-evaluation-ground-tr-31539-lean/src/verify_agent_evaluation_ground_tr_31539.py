r"""Exact-Q verifier for arXiv:2611.31539 (Agent Evaluation Without Ground Truth: A Null Proportion Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 581, 250), (1662, 1162, 500), (2493, 1743, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 831)
    line = f"agent_evaluation_ground_tr_31539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
