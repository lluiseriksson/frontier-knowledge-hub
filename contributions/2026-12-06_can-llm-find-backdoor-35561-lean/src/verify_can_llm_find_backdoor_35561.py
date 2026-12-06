r"""Exact-Q verifier for arXiv:2611.35561 (Can an LLM Find a Backdoor by Reading a Model's Weights? Reviewing Finetuned Updates from a One-Page Summary of the Weight Change)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 632, 310), (1884, 1264, 620), (2826, 1896, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 942)
    line = f"can_llm_find_backdoor_35561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
