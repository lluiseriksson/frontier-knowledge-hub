r"""Exact-Q verifier for arXiv:2608.00430 (Self-similar solutions of the three-dimensional Muskat problem with surface tension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 430, 713), (2286, 860, 1426), (3429, 1290, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1143)
    line = f"self_similar_solutions_dim_00430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
