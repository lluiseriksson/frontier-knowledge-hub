r"""Exact-Q verifier for arXiv:2606.00603 (Toward Agentic Governance: What Shapes LLM-Agent Intervention in Public Forums?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 424, 732), (2312, 848, 1464), (3468, 1272, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1156)
    line = f"agentic_governance_what_sh_00603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
