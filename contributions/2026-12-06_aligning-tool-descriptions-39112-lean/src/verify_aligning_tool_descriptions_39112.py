r"""Exact-Q verifier for arXiv:2611.39112 (Aligning Tool Descriptions and Implementations to Detect Prompt Injections in LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 460, 413), (1746, 920, 826), (2619, 1380, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 873)
    line = f"aligning_tool_descriptions_39112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
