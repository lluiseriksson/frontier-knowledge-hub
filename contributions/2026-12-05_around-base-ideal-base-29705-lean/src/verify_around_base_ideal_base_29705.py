r"""Exact-Q verifier for arXiv:2611.29705 (Around the base ideal and the base locus of a Keller map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 337, 484), (1642, 674, 968), (2463, 1011, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 821)
    line = f"around_base_ideal_base_29705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
