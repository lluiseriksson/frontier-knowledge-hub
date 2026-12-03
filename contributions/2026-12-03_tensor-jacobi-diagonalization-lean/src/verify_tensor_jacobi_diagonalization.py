"""Exact-Q audit for arXiv:2612.02869 (Anna Konstorum, Anna Ma):
Greedy approximate tensor diagonalization via Jacobi rotations:
exact 2x2 symmetric Jacobi rotation Frobenius-norm invariance (a'^2 + 2*b'^2 + d'^2 =
a^2 + 2*b^2 + d^2) and exact trace invariance (a' + d' = a + d)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Symmetric 2x2 slice S = [[a, b], [b, d]] rotated by rational orthogonal (c, s) = (3/5, 4/5)
    a, b, d = Fraction(5, 2), Fraction(3, 2), Fraction(-1, 2)
    c, s = Fraction(3, 5), Fraction(4, 5)
    assert c * c + s * s == 1
    # S' = R^T S R:
    ap = c * c * a + 2 * c * s * b + s * s * d
    bp = -c * s * a + (c * c - s * s) * b + c * s * d
    dp = s * s * a - 2 * c * s * b + c * c * d
    assert ap + dp == a + d
    assert ap**2 + 2 * bp**2 + dp**2 == a**2 + 2 * b**2 + d**2
    checks.append(f"jacobi_tr_inv={ap+dp},frob_inv={ap**2+2*bp**2+dp**2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("TENSOR_JACOBI_DIAGONALIZATION:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
