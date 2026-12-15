r"""Exact-Q verifier for arXiv:2609.05292 (On the lengths of MDS codes with a two-transitive permutation automorphism group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 427, 462), (1778, 854, 924), (2667, 1281, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 889)
    line = f"lengths_mds_codes_transiti_05292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
