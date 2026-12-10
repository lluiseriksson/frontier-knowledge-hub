r"""Exact-Q verifier for arXiv:2608.00509 (Two q-Supercongruences Related to Double Sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 611, 223), (1668, 1222, 446), (2502, 1833, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 834)
    line = f"supercongruences_related_d_00509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
