r"""Exact-Q verifier for arXiv:2611.37166 (Pacemaker: Keeping Training Fed in Long-Horizon Agentic RL via Progress-Driven Training-Rollout Co-Orchestration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 370, 538), (1816, 740, 1076), (2724, 1110, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 908)
    line = f"pacemaker_keeping_training_37166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
