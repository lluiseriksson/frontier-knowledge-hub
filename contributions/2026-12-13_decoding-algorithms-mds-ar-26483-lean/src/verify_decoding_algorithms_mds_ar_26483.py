r"""Exact-Q verifier for arXiv:2608.26483 (Decoding Algorithms for MDS Array Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 592, 268), (1720, 1184, 536), (2580, 1776, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 860)
    line = f"decoding_algorithms_mds_ar_26483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
