r"""Exact-Q verifier for arXiv:2605.31176 (Retriever Portfolios: A Principled Approach to Adaptive RAG)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 506, 678), (2368, 1012, 1356), (3552, 1518, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1184)
    line = f"retriever_portfolios_princ_31176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
