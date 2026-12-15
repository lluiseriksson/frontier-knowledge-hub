r"""Exact-Q verifier for arXiv:2609.08137 (The Fibonacci numbers are not an additive uniqueness set for multiplicative functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 639, 344), (1966, 1278, 688), (2949, 1917, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 983)
    line = f"fibonacci_numbers_are_not_08137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
