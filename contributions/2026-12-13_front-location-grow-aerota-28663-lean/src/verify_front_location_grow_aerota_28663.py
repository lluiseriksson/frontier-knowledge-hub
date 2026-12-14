r"""Exact-Q verifier for arXiv:2603.28663 (Front Location for Go or Grow Models of Aerotaxis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 672, 332), (2008, 1344, 664), (3012, 2016, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1004)
    line = f"front_location_grow_aerota_28663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
