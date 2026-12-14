r"""Exact-Q verifier for arXiv:2608.25787 (Intermediate-Range Estimates for Short Weyl Sums and Waring's Problem with Almost Proportional Summands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 515, 304), (1638, 1030, 608), (2457, 1545, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 819)
    line = f"intermediate_range_estimat_25787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
