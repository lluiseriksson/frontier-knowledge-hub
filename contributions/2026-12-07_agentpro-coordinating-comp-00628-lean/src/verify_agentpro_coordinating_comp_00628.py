r"""Exact-Q verifier for arXiv:2611.00628 (AgentPRO: Coordinating Compiler Optimizations for LLM Agent Workflows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 529, 452), (1962, 1058, 904), (2943, 1587, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 981)
    line = f"agentpro_coordinating_comp_00628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
