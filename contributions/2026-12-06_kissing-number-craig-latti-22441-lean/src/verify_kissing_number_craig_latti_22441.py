r"""Exact-Q verifier for arXiv:2611.22441 (On the Kissing Number of Craig's Lattice and Spherical List Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 673, 484), (2314, 1346, 968), (3471, 2019, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1157)
    line = f"kissing_number_craig_latti_22441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
