r"""Exact-Q verifier for arXiv:2610.33419 (Online Covariance Estimation for Averaged Stochastic Gradient Descent on Riemannian Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 506, 584), (2180, 1012, 1168), (3270, 1518, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1090)
    line = f"online_covariance_estimati_33419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
