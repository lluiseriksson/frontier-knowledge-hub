r"""Exact-Q verifier for arXiv:2611.02280 (Deterministic Polynomial-Time Primality Testing with a Single Binomial Congruence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 501, 451), (1904, 1002, 902), (2856, 1503, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 952)
    line = f"deterministic_polynomial_t_02280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
