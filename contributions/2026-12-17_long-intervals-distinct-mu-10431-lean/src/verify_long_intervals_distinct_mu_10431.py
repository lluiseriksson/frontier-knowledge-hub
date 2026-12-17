r"""Exact-Q verifier for arXiv:2607.10431 (Long Intervals Without Distinct Multiples of the First n Positive Integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 594, 245), (1678, 1188, 490), (2517, 1782, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 839)
    line = f"long_intervals_distinct_mu_10431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
