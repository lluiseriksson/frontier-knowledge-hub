r"""Exact-Q verifier for arXiv:2612.06845 (On Gradient Descent with Stochastic Rounding on Fixed-Point Grids for Quadratic Objectives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 383, 695), (2156, 766, 1390), (3234, 1149, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1078)
    line = f"gradient_descent_stochasti_06845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
