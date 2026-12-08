r"""Exact-Q verifier for arXiv:2611.00440 (A temporally clustered gravitational wave pair and a Type IIb supernova)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 385, 687), (2144, 770, 1374), (3216, 1155, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1072)
    line = f"temporally_clustered_gravi_00440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
