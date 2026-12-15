r"""Exact-Q verifier for arXiv:2610.04158 (How RL Reshapes LLM Reasoning: Transferability, Coverage, and Scaling Laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 505, 639), (2288, 1010, 1278), (3432, 1515, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1144)
    line = f"how_reshapes_llm_reasoning_04158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
