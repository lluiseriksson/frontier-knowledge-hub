"""Exact-Q audit for arXiv:2612.01478 (Qiong Wu, Alexandra Daub, Hannah Klinkhammer, Andreas Mayr):
A General Closed-Form Asymptotic Adaptive Step-Length Scheme for Balanced Gradient Boosting in
Distributional Regression:
exact rational verification of exact quadratic descent optimization for parameter-specific step length:
for local risk improvement Delta(nu) = -nu * g^2 + (1/2) * L * nu^2 * g^2 (L > 0, g != 0),
the closed-form optimal step length nu* = 1 / L minimizes Delta(nu) to -g^2 / (2*L) < 0, and ANY
other step length nu incurs exact excess loss (L / 2) * g^2 * (nu - 1/L)^2 >= 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact closed-form optimal step length nu* = 1/L for quadratic boosting descent:
    for L, g in ((Fraction(2), Fraction(3)), (Fraction(4), Fraction(5)), (Fraction(5, 2), Fraction(2))):
        nu_opt = Fraction(1) / L
        d_opt = -nu_opt * g * g + Fraction(1, 2) * L * nu_opt * nu_opt * g * g
        assert d_opt == -(g * g) / (2 * L) < 0
        for nu in (Fraction(0), Fraction(1, 10), nu_opt, Fraction(1), Fraction(2) / L):
            d_nu = -nu * g * g + Fraction(1, 2) * L * nu * nu * g * g
            assert d_nu - d_opt == Fraction(1, 2) * L * g * g * ((nu - nu_opt) ** 2) >= 0
    checks.append("gamlss_boost_step:closed_form_opt=3/3,global_min_quad=15/15")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GAMLSS_BOOST_STEP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
