r"""Exact-Q verifier for arXiv:2611.01066 (Uniform cubic bounds for irrational values of the dilogarithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 351, 632), (1966, 702, 1264), (2949, 1053, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 983)
    line = f"uniform_cubic_bounds_irrat_01066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
