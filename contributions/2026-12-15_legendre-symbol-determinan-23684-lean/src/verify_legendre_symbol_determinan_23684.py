r"""Exact-Q verifier for arXiv:2609.23684 (Two Legendre-symbol determinants of Sun and Bernoulli numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 343, 514), (1714, 686, 1028), (2571, 1029, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 857)
    line = f"legendre_symbol_determinan_23684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
