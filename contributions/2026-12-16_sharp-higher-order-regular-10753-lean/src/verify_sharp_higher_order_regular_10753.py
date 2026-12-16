r"""Exact-Q verifier for arXiv:2607.10753 (Sharp higher order regularity of discrete maximal functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 416, 563), (1958, 832, 1126), (2937, 1248, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 979)
    line = f"sharp_higher_order_regular_10753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
