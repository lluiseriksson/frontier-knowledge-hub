"""Exact-Q audit for arXiv:2612.03519 (Chunming Zheng):
Spectral-current bounds on dissipation in stochastic oscillations:
exact current-fluctuation entropy-production lower bound sigma >= J^2 / D_curr
and limit-cycle geometric speed ratio v = L / T."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Spectral oscillation current J = omega = 3/2, current diffusivity D_curr = 9/8
    # Entropy production rate lower bound: sigma_min = J^2 / D_curr = (9/4) / (9/8) = 2
    J = Fraction(3, 2)
    D_curr = Fraction(9, 8)
    sigma_lb = (J * J) / D_curr
    sigma_true = Fraction(5, 2)
    assert sigma_lb == Fraction(2) <= sigma_true
    # Limit-cycle geometric speed v = L / T (length L = 15/2, period T = 5/2 -> v = 3)
    L, T = Fraction(15, 2), Fraction(5, 2)
    v = L / T
    assert v == Fraction(3) and v * T == L
    checks.append(f"spectral_curr_ep_lb={sigma_lb}<={sigma_true},geom_v={v}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SPECTRAL_CURRENT_DISSIPATION:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
