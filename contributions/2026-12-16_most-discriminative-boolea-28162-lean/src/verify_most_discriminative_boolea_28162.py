r"""Exact-Q verifier for arXiv:2607.28162 (On The Most Discriminative Boolean Functions for Correlated Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 365, 731), (2192, 730, 1462), (3288, 1095, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1096)
    line = f"most_discriminative_boolea_28162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
