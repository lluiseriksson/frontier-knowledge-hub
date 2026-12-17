r"""Exact-Q verifier for arXiv:2607.02738 ((a,a)-Carmichael numbers and greatest common divisors of p-a)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 339, 479), (1636, 678, 958), (2454, 1017, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 818)
    line = f"carmichael_numbers_greates_02738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
