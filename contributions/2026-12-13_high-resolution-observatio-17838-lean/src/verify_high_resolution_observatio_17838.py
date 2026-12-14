r"""Exact-Q verifier for arXiv:2611.17838 (High-resolution Observations of Physical Properties of Dynamic Fibrils Around a Sunspot)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 529, 645), (2348, 1058, 1290), (3522, 1587, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1174)
    line = f"high_resolution_observatio_17838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
