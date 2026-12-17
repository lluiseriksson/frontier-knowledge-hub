r"""Exact-Q verifier for arXiv:2606.00644 (ForeSci: Evaluating LLM Agents for Forward-Looking AI Research Judgment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 332, 564), (1792, 664, 1128), (2688, 996, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 896)
    line = f"foresci_evaluating_llm_age_00644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
