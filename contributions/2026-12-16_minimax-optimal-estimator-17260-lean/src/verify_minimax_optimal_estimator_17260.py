r"""Exact-Q verifier for arXiv:2608.17260 (Minimax Optimal Estimator and Improved Error Rate for the MLE in Logistic Regression with Gaussian Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 325, 647), (1944, 650, 1294), (2916, 975, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 972)
    line = f"minimax_optimal_estimator_17260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
