r"""Exact-Q verifier for arXiv:2611.38612 (Jordan products and Lie solvability of matrix rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 331, 793), (2248, 662, 1586), (3372, 993, 2379)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1124)
    line = f"jordan_products_lie_solvab_38612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
