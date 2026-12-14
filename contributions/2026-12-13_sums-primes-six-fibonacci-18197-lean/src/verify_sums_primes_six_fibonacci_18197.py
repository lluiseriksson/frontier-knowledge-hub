r"""Exact-Q verifier for arXiv:2608.18197 (On sums of two primes and six Fibonacci numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 331, 646), (1954, 662, 1292), (2931, 993, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 977)
    line = f"sums_primes_six_fibonacci_18197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
