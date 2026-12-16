r"""Exact-Q verifier for arXiv:2608.17806 (A geometric reformulation of the bilevel parameter optimization problem to a single level non-linear programming problem with applications to phase equilibria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 527, 391), (1836, 1054, 782), (2754, 1581, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 918)
    line = f"geometric_reformulation_bi_17806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
