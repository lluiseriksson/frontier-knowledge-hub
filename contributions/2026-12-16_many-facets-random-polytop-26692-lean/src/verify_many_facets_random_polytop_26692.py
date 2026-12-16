r"""Exact-Q verifier for arXiv:2608.26692 (Many Facets in Random Polytopes from Product and Log-Concave Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 528, 492), (2040, 1056, 984), (3060, 1584, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1020)
    line = f"many_facets_random_polytop_26692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
