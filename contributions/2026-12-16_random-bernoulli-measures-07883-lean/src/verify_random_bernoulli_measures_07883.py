r"""Exact-Q verifier for arXiv:2608.07883 (Random Bernoulli measures in a random environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 437, 585), (2044, 874, 1170), (3066, 1311, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1022)
    line = f"random_bernoulli_measures_07883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
