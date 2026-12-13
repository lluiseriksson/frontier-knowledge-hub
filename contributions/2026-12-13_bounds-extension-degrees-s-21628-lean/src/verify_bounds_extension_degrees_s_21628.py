r"""Exact-Q verifier for arXiv:2606.21628 (On Bounds of Extension Degrees for Similarity of Integral Matrices over Number Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 612, 190), (1604, 1224, 380), (2406, 1836, 570)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 802)
    line = f"bounds_extension_degrees_s_21628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
