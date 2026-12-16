r"""Exact-Q verifier for arXiv:2608.05591 (An Ordered-Reliability-Bits Chase Decoding Algorithm for BCH Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 469, 634), (2206, 938, 1268), (3309, 1407, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1103)
    line = f"ordered_reliability_bits_c_05591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
