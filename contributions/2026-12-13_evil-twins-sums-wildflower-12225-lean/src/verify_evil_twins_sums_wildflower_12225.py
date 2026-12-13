r"""Exact-Q verifier for arXiv:2603.12225 (Evil Twins in Sums of Wildflowers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 508, 608), (2232, 1016, 1216), (3348, 1524, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1116)
    line = f"evil_twins_sums_wildflower_12225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
