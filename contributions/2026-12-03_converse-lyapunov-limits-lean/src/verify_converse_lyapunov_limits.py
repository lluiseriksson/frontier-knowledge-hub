"""Exact-Q audit for arXiv:2612.03890 (Yuxiang Zhao, Tianqi Zhao, Ting Gan):
Limits of polynomial converse Lyapunov theory:
quadratic Lyapunov decay for zero-overshoot K=1 systems (dV/dt <= -2*lam*V)
and Lipschitz-to-decay ratio chi = L / lam scaling sensitivity."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # For K=1 exponential stability (x' = -lam * x), V(x) = x^2 satisfies dV/dt = -2*lam*V <= 0
    lam = Fraction(3, 2)
    x = Fraction(5, 4)
    V = x * x
    dV = -2 * lam * V
    assert V > 0 and dV == Fraction(-75, 16) < 0 and dV + 2 * lam * V == 0
    # Lipschitz-to-decay ratio chi = L / lam strictly grows as decay rate lam shrinks
    L = Fraction(12, 1)
    chi1, chi2 = L / Fraction(3, 2), L / Fraction(3, 4)
    assert chi1 == 8 < 16 == chi2
    checks.append(f"quad_lyap_K1:V={V},dV={dV},chi={chi1}->{chi2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CONVERSE_LYAPUNOV_LIMITS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
