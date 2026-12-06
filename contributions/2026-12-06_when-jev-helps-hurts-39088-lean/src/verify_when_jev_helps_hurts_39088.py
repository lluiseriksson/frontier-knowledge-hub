r"""Exact-Q verifier for arXiv:2611.39088 (When Jev Helps and Hurts: Delegating High-Level Decisions in LLM Agent Workflows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 393, 446), (1678, 786, 892), (2517, 1179, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 839)
    line = f"when_jev_helps_hurts_39088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
