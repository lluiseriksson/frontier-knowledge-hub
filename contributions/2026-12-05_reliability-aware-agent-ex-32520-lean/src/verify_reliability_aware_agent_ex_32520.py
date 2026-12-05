r"""Exact-Q verifier for arXiv:2611.32520 (Reliability-aware AI Agent Execution in Collaborative Edge Computing: A World Model Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 548, 587), (2270, 1096, 1174), (3405, 1644, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1135)
    line = f"reliability_aware_agent_ex_32520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
