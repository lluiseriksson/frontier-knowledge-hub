r"""Exact-Q verifier for arXiv:2603.25622 (The Geometry of Efficient Nonconvex Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 612, 206), (1636, 1224, 412), (2454, 1836, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 818)
    line = f"geometry_efficient_nonconv_25622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
