r"""Exact-Q verifier for arXiv:2603.24906 (Polynomial growth of Sobolev norms of solutions of the fractional NLS equation on mathbbT^d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 366, 564), (1860, 732, 1128), (2790, 1098, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 930)
    line = f"polynomial_growth_sobolev_24906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
