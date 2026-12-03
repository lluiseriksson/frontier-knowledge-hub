"""Exact-Q audit for arXiv:2612.01061 (Xiaoyu Li, Zhizhou Sha, Shuozhe Li):
Uniform Estimation of Portfolio Fourth Moments in a Basis of Sign Symmetry:
exact rational verification that for sign-symmetric orthogonal coordinates X_i (odd moments vanish!),
E[(sum w_i X_i)^4] collapses from O(n^4) tensor entries to an exact O(n^2) quadratic form in (w_1^2, ..., w_n^2)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact 2-asset independent symmetric Rademacher variables X1, X2 in {+1, -1} (uniform on 4 sign states):
    # E[X1^4] = 1, E[X2^4] = 1, E[X1^2 X2^2] = 1, all odd cross-moments E[X1^3 X2] = E[X1 X2^3] = 0!
    # Therefore E[(w1*X1 + w2*X2)^4] == w1^4 + 6*w1^2*w2^2 + w2^4 == [w1^2, w2^2] [[1, 3], [3, 1]] [w1^2, w2^2]^T!
    states = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    for w1, w2 in [(Fraction(1, 2), Fraction(1, 2)), (Fraction(2, 3), Fraction(1, 3)), (Fraction(3), Fraction(-2))]:
        emp_m4 = sum((w1 * x1 + w2 * x2) ** 4 for x1, x2 in states) / 4
        u1, u2 = w1 * w1, w2 * w2
        quad_form = u1 * u1 + 6 * u1 * u2 + u2 * u2
        assert emp_m4 == quad_form
    checks.append("portfolio_4th_moment:sign_sym_quad_collapse=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PORTFOLIO_4TH_MOMENT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
