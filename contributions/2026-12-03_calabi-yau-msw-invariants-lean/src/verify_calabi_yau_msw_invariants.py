"""Exact-Q audit for arXiv:2612.02600 (Alexandrov, Feyzbakhsh, Klemm, Pioline, Schimannek et al.):
Calabi-Yau threefold MSW (D4-D2-D0) invariants & wall-crossing:
exact spectral-flow invariance of the reduced D0-charge q0_hat = q0 - q^2/(2*kappa)
and skew-symmetry/bilinearity of the Dirac-Schwinger-Zwanziger symplectic pairing."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Quintic CY3 triple intersection kappa = 5, charge (q, q0) = (3, 11/2)
    kappa = Fraction(5)
    q, q0 = Fraction(3), Fraction(11, 2)
    q0_hat = q0 - (q**2) / (2 * kappa)
    assert q0_hat == Fraction(23, 5)
    # Spectral flow shift k in {-2, -1, 1, 2, 3}: q' = q + k*kappa, q0' = q0 + k*q + (k^2/2)*kappa
    for k in [-2, -1, 1, 2, 3]:
        qp = q + k * kappa
        q0p = q0 + k * q + Fraction(k * k, 2) * kappa
        assert q0p - (qp**2) / (2 * kappa) == q0_hat
    checks.append(f"quintic_msw_q0hat={q0_hat},spectral_flow_5/5=True")

    # Dirac-Schwinger-Zwanziger pairing <g1, g2> = p1*q2 - q1*p2
    g1, g2, g3 = (2, 5), (-3, 7), (4, -1)
    def dsz(a, b): return a[0]*b[1] - a[1]*b[0]
    assert dsz(g1, g2) == -dsz(g2, g1) == 29
    assert dsz(g1, (g2[0]+g3[0], g2[1]+g3[1])) == dsz(g1, g2) + dsz(g1, g3)
    checks.append(f"dsz_pairing={dsz(g1, g2)},antisym_bilinear=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CALABI_YAU_MSW_INVARIANTS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
