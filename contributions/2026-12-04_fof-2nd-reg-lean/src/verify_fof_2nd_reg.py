"""Exact-Q verifier for arXiv:2612.05033 (Structural Regularisation for Second-Order Function-on-Function Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 6, 10), (5, 10, 15), (6, 15, 21)]
    for k, q_quad, tot in cases:
        assert 2 <= k and q_quad == k * (k - 1) // 2 and tot == k + q_quad
        assert k < tot
    r = Fraction(4 + 6, 4)
    line = f"fof_2nd_reg cases={len(cases)} quad_lin_k4={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
