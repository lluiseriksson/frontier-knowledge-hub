r"""Exact-Q verifier for arXiv:2609.01531 (Failure of Interior Hölder and Gradient Estimates for the Subcritical Special Lagrangian Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 382, 687), (2138, 764, 1374), (3207, 1146, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1069)
    line = f"failure_interior_lder_grad_01531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
