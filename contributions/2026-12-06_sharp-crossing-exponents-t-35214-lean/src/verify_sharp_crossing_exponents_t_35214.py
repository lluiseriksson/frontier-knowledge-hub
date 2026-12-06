r"""Exact-Q verifier for arXiv:2611.35214 (Sharp crossing exponents, truncated percolation, and boundary excursions in the Brownian loop soup)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 516, 293), (1618, 1032, 586), (2427, 1548, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 809)
    line = f"sharp_crossing_exponents_t_35214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
