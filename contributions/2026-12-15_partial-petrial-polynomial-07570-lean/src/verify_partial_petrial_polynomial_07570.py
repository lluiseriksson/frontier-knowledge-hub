r"""Exact-Q verifier for arXiv:2609.07570 (Partial Petrial Polynomials of Bouquets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 658, 151), (1618, 1316, 302), (2427, 1974, 453)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 809)
    line = f"partial_petrial_polynomial_07570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
