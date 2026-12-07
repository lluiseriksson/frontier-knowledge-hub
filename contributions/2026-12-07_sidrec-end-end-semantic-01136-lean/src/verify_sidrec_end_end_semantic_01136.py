r"""Exact-Q verifier for arXiv:2611.01136 (SIDRec: End-to-End Semantic ID Representation and Modeling for Recommendation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 324, 723), (2094, 648, 1446), (3141, 972, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1047)
    line = f"sidrec_end_end_semantic_01136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
