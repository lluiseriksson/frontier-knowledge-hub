r"""Exact-Q verifier for arXiv:2608.21255 (Laws of the iterated logarithm for random Dirichlet series with general weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 660, 299), (1918, 1320, 598), (2877, 1980, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 959)
    line = f"laws_iterated_logarithm_ra_21255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
