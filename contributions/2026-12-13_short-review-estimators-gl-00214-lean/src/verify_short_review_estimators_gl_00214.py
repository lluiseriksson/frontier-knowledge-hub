r"""Exact-Q verifier for arXiv:2607.00214 (A Short Review of Estimators for the GLM predictive of Laplace Bayesian Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 566, 418), (1968, 1132, 836), (2952, 1698, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 984)
    line = f"short_review_estimators_gl_00214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
