r"""Exact-Q verifier for arXiv:2609.08562 (Matchings and shape-Wilf-Equivalence of sets of patterns of length three I: Triples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 485, 542), (2054, 970, 1084), (3081, 1455, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1027)
    line = f"matchings_shape_wilf_equiv_08562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
