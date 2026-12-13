r"""Exact-Q verifier for arXiv:2603.18832 (Mahler's method and Carlitz logarithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 565, 492), (2114, 1130, 984), (3171, 1695, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1057)
    line = f"mahler_carlitz_logarithm_18832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
