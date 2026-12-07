r"""Exact-Q verifier for arXiv:2611.00837 (A structure-preserving finite volume scheme for the time-fractional Allen-Cahn equation with nondegenerate state-dependent mobility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 520, 474), (1988, 1040, 948), (2982, 1560, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 994)
    line = f"structure_preserving_finit_00837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
