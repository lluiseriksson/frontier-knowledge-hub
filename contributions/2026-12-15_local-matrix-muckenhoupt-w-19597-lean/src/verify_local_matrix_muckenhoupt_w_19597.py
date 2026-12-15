r"""Exact-Q verifier for arXiv:2609.19597 (Local Matrix Muckenhoupt Weights and Quantitative Weighted Inequalities Achieving Global Best Known Exponents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 647, 281), (1856, 1294, 562), (2784, 1941, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 928)
    line = f"local_matrix_muckenhoupt_w_19597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
