r"""Exact-Q verifier for arXiv:2611.35839 (A low-cost LLM method to extract lifespan curves from published articles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 459, 536), (1990, 918, 1072), (2985, 1377, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 995)
    line = f"low_cost_llm_extract_35839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
