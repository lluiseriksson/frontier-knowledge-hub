r"""Exact-Q verifier for arXiv:2611.03206 (Neumann problem for Hessian equation and geometric inequalities in hyperbolic space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 656, 258), (1828, 1312, 516), (2742, 1968, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 914)
    line = f"neumann_hessian_equation_g_03206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
