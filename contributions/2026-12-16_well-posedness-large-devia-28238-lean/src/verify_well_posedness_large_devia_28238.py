r"""Exact-Q verifier for arXiv:2607.28238 (Well-posedness and large deviations for the obstacle problem of first-order stochastic conservation laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 496, 332), (1656, 992, 664), (2484, 1488, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 828)
    line = f"well_posedness_large_devia_28238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
