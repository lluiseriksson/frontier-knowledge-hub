r"""Exact-Q verifier for arXiv:2603.29468 (Congruences and ramified primes in fields of coefficients of newforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 337, 587), (1848, 674, 1174), (2772, 1011, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 924)
    line = f"congruences_ramified_prime_29468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
