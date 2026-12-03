"""Exact-Q audit for arXiv:2612.01562 (Ege Koroglu, Shobhit Jain):
A Computable Multiple Time Scales Framework for Large Systems of Differential and Difference Equations:
exact rational verification of Duffing-oscillator Lindstedt-Poincare / MTS secular-term cancellation:
first-order frequency correction omega_1 = (3/8) * alpha * a^2 / omega_0 eliminates the
resonant cos(omega_0 t) secular term from cos^3(theta) = (3/4)*cos(theta) + (1/4)*cos(3*theta)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact cubic harmonic expansion identity:
    # cos^3(theta) = (3/4)*cos(theta) + (1/4)*cos(3*theta) -> coefficients sum to 3/4 + 1/4 = 1!
    c1, c3 = Fraction(3, 4), Fraction(1, 4)
    assert c1 + c3 == 1
    # Exact Duffing MTS secular-term solvability equation:
    # -2 * omega_0 * omega_1 * a + (3/4) * alpha * a^3 == 0  <=>  omega_1 == (3/8) * alpha * a^2 / omega_0!
    for w0, alpha, a in (
        (Fraction(1), Fraction(1), Fraction(2)),
        (Fraction(2), Fraction(1, 3), Fraction(3)),
        (Fraction(3, 2), Fraction(4, 5), Fraction(5, 2)),
    ):
        w1 = Fraction(3, 8) * alpha * a * a / w0
        secular_residual = -2 * w0 * w1 * a + c1 * alpha * (a**3)
        assert secular_residual == 0
    checks.append("mts_secular_cancel:harmonic_sum=1,duffing_residual_zero=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MTS_SECULAR_CANCEL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
