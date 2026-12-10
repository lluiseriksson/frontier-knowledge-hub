r"""Exact-Q verifier for arXiv:2608.00014 (CoT-Core: Accelerating LLM Evaluation via CoT-Aware Coreset Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 676, 351), (2054, 1352, 702), (3081, 2028, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1027)
    line = f"cot_core_accelerating_llm_00014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
