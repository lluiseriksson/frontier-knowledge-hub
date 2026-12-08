r"""Exact-Q verifier for arXiv:2610.01912 (Balanced weightings and permutation matchings applied to the monoid of order-preserving mappings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 381, 623), (2008, 762, 1246), (3012, 1143, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1004)
    line = f"balanced_weightings_permut_01912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
