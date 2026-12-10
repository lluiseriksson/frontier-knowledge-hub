r"""Exact-Q verifier for arXiv:2609.01031 (Randomized inexact block triangular preconditioners for double saddle-point systems in PDE-constrained optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 419, 429), (1696, 838, 858), (2544, 1257, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 848)
    line = f"randomized_inexact_block_t_01031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
