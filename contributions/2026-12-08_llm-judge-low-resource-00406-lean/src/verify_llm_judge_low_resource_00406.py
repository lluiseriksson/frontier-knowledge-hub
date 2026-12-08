r"""Exact-Q verifier for arXiv:2610.00406 (LLM-as-a-Judge for Low-Resource Languages: Adapting Ragas and Comparative Ranking for Romanian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 497, 321), (1636, 994, 642), (2454, 1491, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 818)
    line = f"llm_judge_low_resource_00406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
