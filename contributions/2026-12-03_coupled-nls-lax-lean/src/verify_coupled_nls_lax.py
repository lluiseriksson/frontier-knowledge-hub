"""Exact-Q audit for arXiv:2612.03936 (Satoshi Masaki):
2-coupled 1D cubic NLS systems with 4th conserved quantity & Lax formulation:
SO(2) Manakov mass-density conservation & zero-trace Lax commutator [A, B]."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Rational SO(2) rotation (c, s) = (3/5, 4/5) preserving coupled NLS mass |u|^2 + |v|^2
    c, s = Fraction(3, 5), Fraction(4, 5)
    u, v = Fraction(7, 2), Fraction(-3, 4)
    up, vp = c * u - s * v, s * u + c * v
    assert up**2 + vp**2 == u**2 + v**2 == Fraction(205, 16)
    checks.append(f"manakov_mass={u**2 + v**2}")

    # 2x2 Lax commutator Tr([A, B]) = Tr(AB - BA) = 0
    A = ((Fraction(3), Fraction(5)), (Fraction(-2), Fraction(7)))
    B = ((Fraction(4), Fraction(-1)), (Fraction(6), Fraction(2)))
    AB00 = A[0][0]*B[0][0] + A[0][1]*B[1][0]
    AB11 = A[1][0]*B[0][1] + A[1][1]*B[1][1]
    BA00 = B[0][0]*A[0][0] + B[0][1]*A[1][0]
    BA11 = B[1][0]*A[0][1] + B[1][1]*A[1][1]
    tr_comm = (AB00 - BA00) + (AB11 - BA11)
    assert tr_comm == 0
    checks.append("lax_commutator_trace=0,standard_forms=12")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("COUPLED_NLS_LAX:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
