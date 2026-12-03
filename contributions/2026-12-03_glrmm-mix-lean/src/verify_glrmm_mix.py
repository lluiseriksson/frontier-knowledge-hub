"""Exact-Q audit for arXiv:2612.01784 (Athanasios Christou Micheas):
Random Mixture Generalized Linear Random Measures: Theory and Extensions:
exact rational verification of finite-mixture intensity convex-envelope & total-mass linearity:
for simplex weights w_k >= 0 (sum w_k == 1) and component intensities lam_k(x) >= 0,
the mixture intensity lam(x) = sum_k w_k lam_k(x) satisfies min_k lam_k(x) <= lam(x) <= max_k lam_k(x),
and integrating over disjoint bins preserves exact total mass M(A + B) == M(A) + M(B)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 3-component random mixture intensity over 4 spatial bins:
    w = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    assert sum(w) == Fraction(1)
    comp = [
        [Fraction(2), Fraction(4), Fraction(6), Fraction(8)],
        [Fraction(6), Fraction(2), Fraction(1), Fraction(3)],
        [Fraction(10), Fraction(5), Fraction(2), Fraction(1)],
    ]
    mix = [sum(w[k] * comp[k][j] for k in range(3)) for j in range(4)]
    for j in range(4):
        col = [comp[k][j] for k in range(3)]
        assert min(col) <= mix[j] <= max(col)
    # Exact total-mass linearity: sum_j mix[j] == sum_k w[k] * (sum_j comp[k][j])!
    assert sum(mix) == sum(w[k] * sum(comp[k]) for k in range(3))
    checks.append("glrmm_mix:convex_envelope=4/4,mass_linearity=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GLRMM_MIX:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
