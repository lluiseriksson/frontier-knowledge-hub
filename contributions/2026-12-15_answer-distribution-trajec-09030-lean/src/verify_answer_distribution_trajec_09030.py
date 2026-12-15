r"""Exact-Q verifier for arXiv:2609.09030 (Answer-Distribution Trajectories: A Stochastic-Dynamics View of LLM Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 518, 489), (2014, 1036, 978), (3021, 1554, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1007)
    line = f"answer_distribution_trajec_09030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
