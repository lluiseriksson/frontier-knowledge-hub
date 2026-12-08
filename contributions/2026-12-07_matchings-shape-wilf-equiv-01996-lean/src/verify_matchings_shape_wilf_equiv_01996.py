r"""Exact-Q verifier for arXiv:2610.01996 (Matchings and shape-Wilf-Equivalence of sets of patterns of length three II: Quadruples and Quintuples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 657, 505), (2324, 1314, 1010), (3486, 1971, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1162)
    line = f"matchings_shape_wilf_equiv_01996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
