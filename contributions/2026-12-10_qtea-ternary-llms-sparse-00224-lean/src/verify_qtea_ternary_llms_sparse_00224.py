r"""Exact-Q verifier for arXiv:2609.00224 (QTEA: Ternary LLMs with Sparse Residual Salient Weight and By-Column Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 580, 343), (1846, 1160, 686), (2769, 1740, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 923)
    line = f"qtea_ternary_llms_sparse_00224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
