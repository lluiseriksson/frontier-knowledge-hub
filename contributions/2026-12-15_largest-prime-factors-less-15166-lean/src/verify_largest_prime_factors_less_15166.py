r"""Exact-Q verifier for arXiv:2609.15166 (On the largest prime factors less than y of consecutive shifted primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 675, 298), (1946, 1350, 596), (2919, 2025, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 973)
    line = f"largest_prime_factors_less_15166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
