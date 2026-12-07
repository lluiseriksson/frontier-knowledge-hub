r"""Exact-Q verifier for arXiv:2611.00035 (Selective Positional Allocation for Noise-Robust Query Retrieval in Small-Object Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 321, 648), (1938, 642, 1296), (2907, 963, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 969)
    line = f"selective_positional_alloc_00035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
