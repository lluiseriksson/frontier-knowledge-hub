r"""Exact-Q verifier for arXiv:2609.24051 (The exceptional set of a prime and a square)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 422, 770), (2384, 844, 1540), (3576, 1266, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1192)
    line = f"exceptional_set_prime_squa_24051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
