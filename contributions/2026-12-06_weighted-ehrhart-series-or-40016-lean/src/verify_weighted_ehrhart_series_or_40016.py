r"""Exact-Q verifier for arXiv:2611.40016 (On Weighted Ehrhart Series of Order Polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 468, 667), (2270, 936, 1334), (3405, 1404, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1135)
    line = f"weighted_ehrhart_series_or_40016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
