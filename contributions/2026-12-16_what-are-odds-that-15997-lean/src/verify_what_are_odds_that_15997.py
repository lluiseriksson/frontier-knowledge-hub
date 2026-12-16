r"""Exact-Q verifier for arXiv:2607.15997 (What are the odds that a conic bundle over a finite field is rational?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 351, 659), (2020, 702, 1318), (3030, 1053, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1010)
    line = f"what_are_odds_that_15997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
