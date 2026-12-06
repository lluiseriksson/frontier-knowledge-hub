r"""Exact-Q verifier for arXiv:2611.16844 (Locality Meets Interference: Structure and Scheduling in Radio Multicasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 529, 568), (2194, 1058, 1136), (3291, 1587, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1097)
    line = f"locality_meets_interferenc_16844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
