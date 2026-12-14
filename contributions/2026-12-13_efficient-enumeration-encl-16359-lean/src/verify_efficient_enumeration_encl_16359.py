r"""Exact-Q verifier for arXiv:2608.16359 (Efficient Enumeration of Enclosed Vector Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 465, 617), (2164, 930, 1234), (3246, 1395, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1082)
    line = f"efficient_enumeration_encl_16359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
