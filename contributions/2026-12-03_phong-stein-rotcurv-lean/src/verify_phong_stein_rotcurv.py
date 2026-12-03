"""Exact-Q audit for arXiv:2612.00843 (Alex Rose):
A multilinear version of Phong-Stein rotational curvature:
exact rational verification of the Phong-Stein Monge-Ampere rotational-curvature determinant
det([[0, grad_x Phi], [grad_y Phi^T, D^2_{xy} Phi]]) != 0 for bilinear/paraboloid incidence Phi = x.y - t."""
from fractions import Fraction
import hashlib

def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2] - A[1][2]*A[2][1])
            - A[0][1]*(A[1][0]*A[2][2] - A[1][2]*A[2][0])
            + A[0][2]*(A[1][0]*A[2][1] - A[1][1]*A[2][0]))

def main():
    checks = []
    # Exact 2D incidence manifold Phi(x, y) = x1*y1 + x2*y2 - 1 -> Phong-Stein Monge-Ampere matrix:
    # [[0, y1, y2], [x1, 1, 0], [x2, 0, 1]] has determinant -(x1*y1 + x2*y2) = -1 != 0 everywhere on {Phi = 0}!
    pts = [((Fraction(1), Fraction(0)), (Fraction(1), Fraction(3))),
           ((Fraction(1, 2), Fraction(1, 2)), (Fraction(1), Fraction(1))),
           ((Fraction(2, 3), Fraction(1, 3)), (Fraction(1), Fraction(1)))]
    for (x1, x2), (y1, y2) in pts:
        assert x1 * y1 + x2 * y2 == 1
        M = [[0, y1, y2], [x1, 1, 0], [x2, 0, 1]]
        assert det3(M) == -(x1 * y1 + x2 * y2) == -1
    checks.append(f"phong_stein_rotcurv:ma_det_nonzero=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PHONG_STEIN_ROTCURV:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
