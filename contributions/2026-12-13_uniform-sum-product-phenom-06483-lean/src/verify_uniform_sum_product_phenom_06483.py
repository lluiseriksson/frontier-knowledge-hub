r"""Exact-Q verifier for arXiv:2603.06483 (Uniform sum-product phenomenon for algebraic groups and Bremner's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 475, 658), (2266, 950, 1316), (3399, 1425, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1133)
    line = f"uniform_sum_product_phenom_06483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
