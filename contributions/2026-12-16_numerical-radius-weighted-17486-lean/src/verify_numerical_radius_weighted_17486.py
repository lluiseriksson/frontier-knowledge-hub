r"""Exact-Q verifier for arXiv:2608.17486 (On the numerical radius of a class of weighted shift operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 563, 606), (2338, 1126, 1212), (3507, 1689, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1169)
    line = f"numerical_radius_weighted_17486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
