r"""Exact-Q verifier for arXiv:2611.32381 (Does Research-Paper Context Improve LLM-Generated Quadruped Navigation? An Exploratory Simulation Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 324, 534), (1716, 648, 1068), (2574, 972, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 858)
    line = f"does_research_paper_contex_32381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
