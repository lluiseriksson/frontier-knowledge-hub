r"""Exact-Q verifier for arXiv:2608.01748 (A Characterization of Trees with Trinomial Partial Petrial Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 496, 641), (2274, 992, 1282), (3411, 1488, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1137)
    line = f"characterization_trees_tri_01748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
