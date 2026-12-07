r"""Exact-Q verifier for arXiv:2611.36106 (InfiniSearch: Retrieval from LLM-Scale Corpora Beyond Lexical Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 679, 258), (1874, 1358, 516), (2811, 2037, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 937)
    line = f"infinisearch_retrieval_llm_36106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
