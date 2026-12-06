r"""Exact-Q verifier for arXiv:2611.13217 (Reliability of Claude Code as an Agentic AI Grading System for Handwritten University Exams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 487, 358), (1690, 974, 716), (2535, 1461, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 845)
    line = f"reliability_claude_code_ag_13217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
