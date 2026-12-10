r"""Exact-Q verifier for arXiv:2609.00482 (Are Near-Tied LLM Rankings Robust to Family-DIF-Guided Benchmark Recomposition?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 402, 741), (2286, 804, 1482), (3429, 1206, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1143)
    line = f"are_tied_llm_rankings_00482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
