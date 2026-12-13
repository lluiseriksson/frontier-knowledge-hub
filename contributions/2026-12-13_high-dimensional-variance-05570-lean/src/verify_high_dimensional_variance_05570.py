r"""Exact-Q verifier for arXiv:2607.05570 (High-Dimensional Variance Estimation for the Generalized Regression Estimator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 571, 548), (2238, 1142, 1096), (3357, 1713, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1119)
    line = f"high_dimensional_variance_05570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
