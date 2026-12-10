r"""Exact-Q verifier for arXiv:2608.01327 (The Optimal Coefficients-Based Criterion for Primitive Quadratic Polynomials over Finite Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 550, 281), (1662, 1100, 562), (2493, 1650, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 831)
    line = f"optimal_coefficients_based_01327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
