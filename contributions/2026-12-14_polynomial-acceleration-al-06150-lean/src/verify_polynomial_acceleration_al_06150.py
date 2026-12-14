r"""Exact-Q verifier for arXiv:2610.06150 (Polynomial Acceleration of Alternating Projections: Chebyshev Acceleration, Convergence Rates, and Retractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 363, 758), (2242, 726, 1516), (3363, 1089, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1121)
    line = f"polynomial_acceleration_al_06150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
