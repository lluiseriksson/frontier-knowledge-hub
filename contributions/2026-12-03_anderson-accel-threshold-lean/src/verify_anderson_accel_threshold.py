"""Exact-Q audit for arXiv:2612.02735 (Thanin Quartz, Jun Liu, Hans De Sterck):
On the global convergence of Anderson acceleration:
exact algebraic certificate for the sharp AA(1) threshold q_c = (3 + 2*sqrt(5))/11
(root of 11*q^2 - 6*q - 1 = 0) and exact rational bracketing 679/1000 < q_c < 680/1000."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Sharp AA(1) threshold q_c = (3 + 2*sqrt(5))/11 ~ 0.679285...
    # Minimal polynomial P(q) = 11*q^2 - 6*q - 1: P(q) < 0 for 0 < q < q_c, P(q) > 0 for q > q_c
    q_lo = Fraction(679, 1000)
    q_hi = Fraction(680, 1000)
    P = lambda q: 11 * q * q - 6 * q - 1
    assert P(q_lo) < 0 < P(q_hi)
    # Also verify exact algebraic equivalence: 11*(11*q^2 - 6*q - 1) = (11*q - 3)^2 - 20
    for q in [Fraction(1, 2), q_lo, q_hi, Fraction(3, 4)]:
        assert 11 * P(q) == (11 * q - 3)**2 - 20
    checks.append(f"aa1_qc_bracket=[{q_lo},{q_hi}],P_lo={P(q_lo)}<0<P_hi={P(q_hi)}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ANDERSON_ACCEL_THRESHOLD:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
