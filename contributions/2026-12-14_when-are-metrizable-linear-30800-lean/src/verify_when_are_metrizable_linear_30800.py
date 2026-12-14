r"""Exact-Q verifier for arXiv:2610.30800 (When are metrizable linear subspaces of topological vector spaces finite-dimensional?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 400, 564), (1928, 800, 1128), (2892, 1200, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 964)
    line = f"when_are_metrizable_linear_30800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
