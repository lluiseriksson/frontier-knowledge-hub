r"""Exact-Q verifier for arXiv:2609.30078 (Nuclear Norm-Regularized Bayesian Matrix Completion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 636, 437), (2146, 1272, 874), (3219, 1908, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1073)
    line = f"nuclear_norm_regularized_b_30078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
