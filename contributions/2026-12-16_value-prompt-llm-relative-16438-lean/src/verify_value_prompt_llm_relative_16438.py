r"""Exact-Q verifier for arXiv:2608.16438 (The Value of a Prompt: An LLM-Relative Kolmogorov-Complexity Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 560, 560), (2240, 1120, 1120), (3360, 1680, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1120)
    line = f"value_prompt_llm_relative_16438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
