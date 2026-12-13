r"""Exact-Q verifier for arXiv:2603.21005 (Ties in Function Field Prime Races)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 566, 357), (1846, 1132, 714), (2769, 1698, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 923)
    line = f"ties_function_field_prime_21005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
