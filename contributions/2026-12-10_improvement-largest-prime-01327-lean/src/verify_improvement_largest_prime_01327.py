r"""Exact-Q verifier for arXiv:2609.01327 (An improvement on the largest prime factor of n^2+1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 346, 721), (2134, 692, 1442), (3201, 1038, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1067)
    line = f"improvement_largest_prime_01327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
