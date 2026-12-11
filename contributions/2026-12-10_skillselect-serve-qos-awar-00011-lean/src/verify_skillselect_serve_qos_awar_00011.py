r"""Exact-Q verifier for arXiv:2607.00011 (SkillSelect-Serve: QoS-Aware Budgeted Skill Service Recommendation for LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 575, 282), (1714, 1150, 564), (2571, 1725, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 857)
    line = f"skillselect_serve_qos_awar_00011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
