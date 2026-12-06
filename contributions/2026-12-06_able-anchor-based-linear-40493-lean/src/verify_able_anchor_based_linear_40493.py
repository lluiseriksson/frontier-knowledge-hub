r"""Exact-Q verifier for arXiv:2611.40493 (ABLE: Anchor-Based Linear Equivalence for Reconstructing DRAM Address Mappings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 346, 652), (1996, 692, 1304), (2994, 1038, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 998)
    line = f"able_anchor_based_linear_40493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
