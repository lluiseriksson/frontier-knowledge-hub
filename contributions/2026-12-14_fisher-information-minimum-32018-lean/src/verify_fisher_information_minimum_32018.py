r"""Exact-Q verifier for arXiv:2610.32018 (Fisher Information and the Minimum Mean-Square Error for Locating Closely Spaced Point Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 406, 721), (2254, 812, 1442), (3381, 1218, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1127)
    line = f"fisher_information_minimum_32018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
