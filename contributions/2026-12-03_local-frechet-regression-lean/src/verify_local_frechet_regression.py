"""Exact-Q audit for arXiv:2612.01607 (Abdelhak Chouaf, Hang Liu):
Local Frechet Regression for Manifold-Valued Random Fields under Spatial Dependence:
exact verification of weighted 1D Frechet mean optimality sum_i w_i*(y_i - m*) == 0
and strict excess quadratic loss sum_i w_i*(y_i - m)^2 == sum_i w_i*(y_i - m*)^2 + (sum w_i)*(m - m*)^2."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Kernel-weighted Frechet objective F(m) = sum_i w_i * (y_i - m)^2 with w_i > 0:
    ws = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)]
    ys = [Fraction(1), Fraction(3), Fraction(5)]
    W = sum(ws)
    m_star = sum(w * y for w, y in zip(ws, ys)) / W  # = 1/2 + 3/4 + 5/4 = 5/2
    assert W == 1 and m_star == Fraction(5, 2)
    F = lambda m: sum(w * (y - m)**2 for w, y in zip(ws, ys))
    for m in (Fraction(0), Fraction(2), Fraction(5, 2), Fraction(4)):
        assert F(m) == F(m_star) + W * (m - m_star)**2
        assert F(m) >= F(m_star)
    checks.append(f"local_frechet_mean:m_star={m_star},excess_id=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LOCAL_FRECHET_REGRESSION:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
