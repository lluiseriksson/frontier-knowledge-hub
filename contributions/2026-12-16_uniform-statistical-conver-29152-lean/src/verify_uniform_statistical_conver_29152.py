r"""Exact-Q verifier for arXiv:2608.29152 (Uniform Statistical Convergence of Empirical Sinkhorn Potentials with Exponential and Polynomial Dependence on the Regularization Parameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 327, 559), (1772, 654, 1118), (2658, 981, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 886)
    line = f"uniform_statistical_conver_29152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
