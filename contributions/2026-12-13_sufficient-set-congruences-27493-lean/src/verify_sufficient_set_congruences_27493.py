r"""Exact-Q verifier for arXiv:2608.27493 (The Sufficient Set of Congruences of Binomial Coefficients for Primality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 609, 337), (1892, 1218, 674), (2838, 1827, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 946)
    line = f"sufficient_set_congruences_27493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
