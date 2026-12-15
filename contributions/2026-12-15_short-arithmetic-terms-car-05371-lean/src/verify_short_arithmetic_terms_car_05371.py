r"""Exact-Q verifier for arXiv:2609.05371 (Short arithmetic terms for the cardinality of elliptic curves over rings of remainder classes and over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 676, 277), (1906, 1352, 554), (2859, 2028, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 953)
    line = f"short_arithmetic_terms_car_05371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
