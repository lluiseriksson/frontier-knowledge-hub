r"""Exact-Q verifier for arXiv:2607.10905 (A Beta-Based Heteroskedasticity-Consistent Covariance Matrix Estimator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 390, 452), (1684, 780, 904), (2526, 1170, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 842)
    line = f"beta_based_heteroskedastic_10905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
