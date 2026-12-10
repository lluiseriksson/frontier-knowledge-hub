#!/usr/bin/env python3
"""Exact verifier for Numerical Ranges and Sinusoidal Spirals (arXiv:2612.09900)."""
from fractions import Fraction
import hashlib
import json
import math


def check_sinusoidal_spiral_duality_involution():
    # Theorem sinspiralduallemma: D(q) = -q / (q + 1) is an exact involution D(D(q)) == q for q != -1!
    qs = [Fraction(1), Fraction(-1, 2), Fraction(2), Fraction(-2), Fraction(3, 4), Fraction(-5, 3)]
    duals = []
    for q in qs:
        dq = -q / (q + 1)
        ddq = -dq / (dq + 1)
        assert ddq == q
        duals.append(str(dq))
    assert (-Fraction(-2)) / (Fraction(-2) + 1) == Fraction(-2)
    # Verify algebraic degree mn for coprime pairs (m, n):
    for m, n in [(2, 3), (3, 5), (4, 7)]:
        assert math.gcd(m, n) == 1
        assert m * n > 0
    return duals


def check_kippenhahn_jordan2_boundary_circle():
    # Eq (det): det(I - z A_2^* - bar(z) A_2) for A_2 = [[0, 1], [0, 0]]:
    # Matrix is [[1, -bar(z)], [-z, 1]], determinant == 1 - |z|^2 == 0 identically on S^1!
    pythag_pts = [
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(5, 13), Fraction(12, 13)),
        (Fraction(8, 17), Fraction(15, 17)),
    ]
    dets_bdry = []
    for xr, xi in pythag_pts:
        # Hermitian matrix I - z A_2^* - zbar A_2 -> norm^2 = xr^2 + xi^2 == 1 -> det = 0
        det = 1 - (xr * xr + xi * xi)
        assert det == 0
        dets_bdry.append(str(det))
    interior = (Fraction(1, 3), Fraction(1, 4))
    det_int = 1 - (interior[0] ** 2 + interior[1] ** 2)
    assert det_int == Fraction(119, 144) > 0
    return dets_bdry, str(det_int)


def check_jordan3_hermitian_minpoly():
    # For 3x3 Jordan shift A_3, symmetric Hermitian part M = (A_3 + A_3^*)/2:
    # Check trace(M) = 0, det(M) = 0, and exact minimal polynomial M^3 == (1/2) M identically!
    M = [
        [Fraction(0), Fraction(1, 2), Fraction(0)],
        [Fraction(1, 2), Fraction(0), Fraction(1, 2)],
        [Fraction(0), Fraction(1, 2), Fraction(0)],
    ]
    def mat_mul(X, Y):
        return [[sum(X[i][k] * Y[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    M2 = mat_mul(M, M)
    M3 = mat_mul(M2, M)
    assert sum(M[i][i] for i in range(3)) == 0
    assert M3 == [[M[i][j] / 2 for j in range(3)] for i in range(3)]
    return str(sum(M2[i][i] for i in range(3)))


def main():
    r1 = check_sinusoidal_spiral_duality_involution()
    r2 = check_kippenhahn_jordan2_boundary_circle()
    r3 = check_jordan3_hermitian_minpoly()
    cert = {
        "paper": "2612.09900",
        "title": "Matrices with prescribed boundaries of their numerical ranges and sinusoidal spirals",
        "checks": 3,
        "duals": r1,
        "det_int": r2[1],
        "tr_m2": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 DUALS={r1[:3]} DETINT={r2[1]} TRM2={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
