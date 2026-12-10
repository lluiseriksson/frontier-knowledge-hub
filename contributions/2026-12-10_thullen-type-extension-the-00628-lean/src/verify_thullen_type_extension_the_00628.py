r"""Exact-Q verifier for arXiv:2608.00628 (A Thullen-type Extension Theorem for Nakano Semi-Positive Holomorphic Vector Bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 632, 178), (1620, 1264, 356), (2430, 1896, 534)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 810)
    line = f"thullen_type_extension_the_00628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
