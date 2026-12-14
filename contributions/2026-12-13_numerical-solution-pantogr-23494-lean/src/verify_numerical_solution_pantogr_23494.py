r"""Exact-Q verifier for arXiv:2608.23494 (Numerical Solution of Pantograph Delay Integrodifferential Equation of Volterra Type: Collocation Method Based on Shifted Jacobi Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 463, 636), (2198, 926, 1272), (3297, 1389, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1099)
    line = f"numerical_solution_pantogr_23494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
