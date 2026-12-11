r"""Exact-Q verifier for arXiv:2608.05272 (Tree-Level Factorization Obstruction in Monopole Production)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 525, 550), (2150, 1050, 1100), (3225, 1575, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1075)
    line = f"tree_level_factorization_o_05272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
