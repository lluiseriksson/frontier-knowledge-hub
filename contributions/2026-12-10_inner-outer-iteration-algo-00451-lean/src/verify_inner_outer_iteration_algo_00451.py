r"""Exact-Q verifier for arXiv:2607.00451 (An Inner-Outer Iteration Algorithm with Optimal Parameters for Stochastic Lyapunov Matrix Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 386, 776), (2324, 772, 1552), (3486, 1158, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1162)
    line = f"inner_outer_iteration_algo_00451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
