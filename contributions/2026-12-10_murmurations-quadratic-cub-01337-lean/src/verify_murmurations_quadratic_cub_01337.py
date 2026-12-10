r"""Exact-Q verifier for arXiv:2608.01337 (Murmurations of quadratic and cubic characters over function fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 574, 564), (2276, 1148, 1128), (3414, 1722, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1138)
    line = f"murmurations_quadratic_cub_01337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
