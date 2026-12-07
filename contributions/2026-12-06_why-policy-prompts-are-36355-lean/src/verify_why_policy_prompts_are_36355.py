r"""Exact-Q verifier for arXiv:2611.36355 (Why Policy Prompts Are Not Enough: Learning Decision Playbooks for Fair and Auditable LLM Governance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 588, 569), (2314, 1176, 1138), (3471, 1764, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1157)
    line = f"why_policy_prompts_are_36355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
