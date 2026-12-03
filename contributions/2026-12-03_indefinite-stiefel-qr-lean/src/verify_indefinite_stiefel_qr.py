"""Exact-Q audit for arXiv:2612.03409 (Dinh Van Tiep, Nguyen Thanh Son):
Indefinite QR factorization based retraction on the indefinite Stiefel manifold:
exact J-orthogonality Q^T J Q = J for J = diag(1, -1) and rational hyperbolic
boosts Q = [[a, b], [b, a]] with a^2 - b^2 = 1."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Rational hyperbolic boost (a, b) = (5/3, 4/3) satisfies a^2 - b^2 = 25/9 - 16/9 = 1
    a, b = Fraction(5, 3), Fraction(4, 3)
    assert a * a - b * b == 1
    # Check Q^T J Q == J for J = diag(1, -1)
    q11 = a * a - b * b
    q12 = a * b - b * a
    q21 = b * a - a * b
    q22 = b * b - a * a
    assert (q11, q12, q21, q22) == (1, 0, 0, -1)
    # Check indefinite QR B = Q * R preserves B^T J B = R^T J R!
    r11, r12, r22 = Fraction(3, 2), Fraction(1, 4), Fraction(7, 3)
    # B = [[a*r11, a*r12 + b*r22], [b*r11, b*r12 + a*r22]]
    b00, b01 = a * r11, a * r12 + b * r22
    b10, b11 = b * r11, b * r12 + a * r22
    assert b00**2 - b10**2 == r11**2
    assert b00 * b01 - b10 * b11 == r11 * r12
    assert b01**2 - b11**2 == r12**2 - r22**2
    checks.append(f"indef_stiefel_J_orth=(1,0,0,-1),qr_gram_preserved=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("INDEFINITE_STIEFEL_QR:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
