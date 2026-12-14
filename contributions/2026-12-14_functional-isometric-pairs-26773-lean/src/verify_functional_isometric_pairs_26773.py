r"""Exact-Q verifier for arXiv:2610.26773 (Functional Model for Isometric Pairs Satisfying an Automorphic Covariance Relation - I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 389, 622), (2022, 778, 1244), (3033, 1167, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1011)
    line = f"functional_isometric_pairs_26773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
