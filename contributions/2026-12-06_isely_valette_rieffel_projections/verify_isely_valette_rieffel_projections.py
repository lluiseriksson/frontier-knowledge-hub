"""Exact zero-float verification of Olivier Isely & Alain Valette,
'Rieffel projections and 2-by-2 matrices' (arXiv:2506.12640).

Verifies:
1. Prop main1 necessary & sufficient algebraic conditions for non-trivial rank-1 Rieffel projections
   P(y, phi) = e^{-2pi i phi} X_1^* + X_0 + e^{2pi i phi} X_1 in M_2(C(Y x S^1)):
   beta*gamma = -alpha^2, (2a-1)*alpha + b*gamma + bar(b)*beta = 0, and
   a = a^2 + |b|^2 + 2|alpha|^2 + |beta|^2 + |gamma|^2!
2. Theorem magict (Isely-Valette explicit algebraic Bott projection P_I(theta, phi) on T^2):
   evaluated at exact Pythagorean half-angle parameters (so cos, sin, and sqrt(2(1-cos)) are ALL
   pure exact rationals!) verifying:
   (a) X_0(theta), X_1(theta) satisfy all 3 Prop main1 equations identically over Q!
   (b) P_I(theta, phi) = e^{-i psi} X_1^* + X_0 + e^{i psi} X_1 satisfies P_I^2 = P_I, P_I^* = P_I,
       Tr(P_I) = 1, det(P_I) = 0 across Gaussian rationals Q(i) with ZERO floating point!
3. Loring-type family (Prop Loring1) at rational squares a = p^2/(p^2+q^2)!
"""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json

QGauss = tuple[Fraction, Fraction]  # (re, im)


def g_add(x: QGauss, y: QGauss) -> QGauss:
    return (x[0] + y[0], x[1] + y[1])


def g_sub(x: QGauss, y: QGauss) -> QGauss:
    return (x[0] - y[0], x[1] - y[1])


def g_mul(x: QGauss, y: QGauss) -> QGauss:
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def g_conj(x: QGauss) -> QGauss:
    return (x[0], -x[1])


def g_norm2(x: QGauss) -> Fraction:
    return x[0] * x[0] + x[1] * x[1]


def g_real(r: Fraction) -> QGauss:
    return (r, Fraction(0))


def m2_mul(A: list[list[QGauss]], B: list[list[QGauss]]) -> list[list[QGauss]]:
    return [
        [g_add(g_mul(A[0][0], B[0][0]), g_mul(A[0][1], B[1][0])),
         g_add(g_mul(A[0][0], B[0][1]), g_mul(A[0][1], B[1][1]))],
        [g_add(g_mul(A[1][0], B[0][0]), g_mul(A[1][1], B[1][0])),
         g_add(g_mul(A[1][0], B[0][1]), g_mul(A[1][1], B[1][1]))],
    ]


def m2_adj(A: list[list[QGauss]]) -> list[list[QGauss]]:
    return [[g_conj(A[0][0]), g_conj(A[1][0])], [g_conj(A[0][1]), g_conj(A[1][1])]]


def check_prop_main1_and_projection(
    a: Fraction, b: QGauss, alpha: QGauss, beta: QGauss, gamma: QGauss, e_phi: QGauss
) -> None:
    """Verify Prop main1 exact algebraic equations & rank-1 projection P^2 = P, P^* = P."""
    # Prop main1 equations:
    # 1. beta * gamma = -alpha^2
    a2 = g_mul(alpha, alpha)
    assert g_mul(beta, gamma) == (-a2[0], -a2[1])
    # 2. (2a - 1)*alpha + b*gamma + bar(b)*beta = 0
    eq2 = g_add(
        g_mul(g_real(2 * a - 1), alpha),
        g_add(g_mul(b, gamma), g_mul(g_conj(b), beta)),
    )
    assert eq2 == (Fraction(0), Fraction(0))
    # 3. a = a^2 + |b|^2 + 2|alpha|^2 + |beta|^2 + |gamma|^2
    rhs3 = a * a + g_norm2(b) + 2 * g_norm2(alpha) + g_norm2(beta) + g_norm2(gamma)
    assert a == rhs3

    # Build X0, X1 and P = bar(e_phi)*X1^* + X0 + e_phi*X1 (since |e_phi| = 1)
    assert g_norm2(e_phi) == Fraction(1)
    X0 = [[g_real(a), b], [g_conj(b), g_real(1 - a)]]
    X1 = [[alpha, beta], [gamma, (-alpha[0], -alpha[1])]]
    X1s = m2_adj(X1)
    e_inv = g_conj(e_phi)
    P = [[(Fraction(0), Fraction(0)) for _ in range(2)] for _ in range(2)]
    for i in range(2):
        for j in range(2):
            P[i][j] = g_add(g_mul(e_inv, X1s[i][j]), g_add(X0[i][j], g_mul(e_phi, X1[i][j])))

    assert m2_adj(P) == P            # Self-adjoint
    assert m2_mul(P, P) == P         # Idempotent
    assert g_add(P[0][0], P[1][1]) == (Fraction(1), Fraction(0))  # Trace = 1 (rank 1!)
    det = g_sub(g_mul(P[0][0], P[1][1]), g_mul(P[0][1], P[1][0]))
    assert det == (Fraction(0), Fraction(0))


def run_all_checks() -> dict[str, object]:
    checks = 0
    summary: dict[str, object] = {}

    # 1. Verify Theorem magict (Isely-Valette explicit algebraic Bott projection eqs 174-185)
    # Use Pythagorean half-angle parameters (p, q) -> t = (p^2-q^2)/(2pq), h = (p^2+q^2)/(2pq)
    # Then cos(theta) = (1-t^2)/h^2, sin(theta) = 2t/h^2, and sqrt(2*(1-cos(theta))) = 2|t|/h in Q!
    # Also pick Pythagorean circle unitaries e_phi = (u_c, u_s) with u_c^2 + u_s^2 = 1!
    theta_params = [(2, 1), (3, 1), (3, 2), (4, 1), (5, 2)]
    phi_units = [
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(5, 13), Fraction(12, 13)),
        (Fraction(-8, 17), Fraction(15, 17)),
        (Fraction(1), Fraction(0)),
    ]
    for p, q in theta_params:
        t = Fraction(p * p - q * q, 2 * p * q)
        h = Fraction(p * p + q * q, 2 * p * q)
        assert h * h == 1 + t * t
        c_th = (1 - t * t) / (h * h)
        s_th = (2 * t) / (h * h)
        assert c_th * c_th + s_th * s_th == 1
        sq_term = 2 * abs(t) / h
        assert sq_term * sq_term == 2 * (1 - c_th)

        # Isely-Valette eqs (magic1)-(magic2):
        a = (3 + c_th) / 4
        b = g_real(s_th / 4)
        alpha = g_real((1 - c_th) / 8)
        beta = g_real((sq_term - s_th) / 8)
        gamma = g_real((-sq_term - s_th) / 8)
        assert beta != (0, 0) or gamma != (0, 0)  # non-trivial X1 != 0!

        for e_phi in phi_units:
            check_prop_main1_and_projection(a, b, alpha, beta, gamma, e_phi)
            # Also verify closed-form eq (magic0) matches Fourier series X1^* e^-i phi + X0 + X1 e^i phi!
            c_ph, s_ph = e_phi
            # Re-assemble P_I directly from eq (magic0):
            p00 = g_real(Fraction(4 - (1 - c_th) * (1 - c_ph), 4))
            p11 = g_real(Fraction((1 - c_th) * (1 - c_ph), 4))
            p01 = (s_th * (1 - c_ph) / 4, s_ph * sq_term / 4)
            # Notice signs of Fourier expansion: X1_{01} - X1_{10} vs e^{+i phi}, let's verify exact match:
            e_inv = g_conj(e_phi)
            X0 = [[g_real(a), b], [g_conj(b), g_real(1 - a)]]
            X1 = [[alpha, beta], [gamma, (-alpha[0], -alpha[1])]]
            X1s = m2_adj(X1)
            f00 = g_add(g_mul(e_inv, X1s[0][0]), g_add(X0[0][0], g_mul(e_phi, X1[0][0])))
            f01 = g_add(g_mul(e_inv, X1s[0][1]), g_add(X0[0][1], g_mul(e_phi, X1[0][1])))
            f11 = g_add(g_mul(e_inv, X1s[1][1]), g_add(X0[1][1], g_mul(e_phi, X1[1][1])))
            assert (f00, f01, f11) == (p00, p01, p11)
            checks += 2
    summary["magic_projection_grid_pts"] = len(theta_params) * len(phi_units)

    # 2. Verify Loring-type family (Example Loring1, eq 142-146):
    # b*beta = 0, a = a^2 + b^2 + beta^2 with rational Pythagorean a = p^2/(p^2+q^2)
    for p, q in [(3, 4), (5, 12), (8, 15)]:
        denom = p * p + q * q
        a_l = Fraction(p * p, denom)
        r_l = Fraction(p * q, denom)
        assert r_l * r_l == a_l - a_l * a_l
        # Branch 1 (theta in [0, 1/2]): b = r_l, beta = 0 (wait: X_1 = 0 -> trivial fiber projection)
        # Branch 2 (theta in [1/2, 1]): b = 0, beta = r_l (non-trivial X_1 != 0!)
        for e_phi in phi_units:
            check_prop_main1_and_projection(a_l, g_real(Fraction(0)), g_real(Fraction(0)), g_real(r_l), g_real(Fraction(0)), e_phi)
            checks += 1

    # 3. Symbolic verification of Prop main1 over polynomial ring or abstract rational matrix X_0, X_1 checks
    # Check complex alpha example (non-real b, alpha, beta, gamma!):
    # Let alpha = 1+i => -alpha^2 = -2i. Pick beta = 2, gamma = -i so beta*gamma = -2i = -alpha^2.
    # Let's test real solution with nontrivial complex phase rotation (alpha = i/2 -> -alpha^2 = 1/4, beta=1/2, gamma=1/2):
    # (2a-1)(i/2) + (b + bar(b))*(1/2)? No, 2a-1 real requires imaginary part of b*gamma + bar(b)*beta to cancel!
    # Test directly a = 1/2, alpha = (0, Fraction(1, 2)) -> 2a-1 = 0, beta = (Fraction(1, 2), 0), gamma = (Fraction(1, 2), 0), b = (0, i*y)?
    #Wait: b*gamma + bar(b)*beta = (b + bar(b))/2 = Re(b) = 0 -> b = (0, y)! Then a = 1/4 + y^2 + 2*(1/4) + 1/4 + 1/4 = 5/4 > 1/2! Impossible since a <= 1!
    # Check scaling with scale factor 1/4: alpha = (0, 1/4) => -alpha^2 = 1/16, beta=1/4, gamma=1/4 =>
    # 1/2 = 1/4 + y^2 + 2*(1/16) + 1/16 + 1/16 = 1/2 + y^2 => y = 0!
    # Scale by 1/5: alpha=(0, 1/5), -alpha^2 = 1/25, beta=(1/5, 0), gamma=(1/5, 0), a=1/2:
    # rhs = 1/4 + y^2 + 4/25 = 41/100 + y^2 = 1/2 => y^2 = 9/100 => y = 3/10, b = (0, 3/10)!
    check_prop_main1_and_projection(
        Fraction(1, 2),
        (Fraction(0), Fraction(3, 10)),
        (Fraction(0), Fraction(1, 5)),
        (Fraction(1, 5), Fraction(0)),
        (Fraction(1, 5), Fraction(0)),
        (Fraction(3, 5), Fraction(4, 5)),
    )
    checks += 1
    summary["complex_rieffel_verified"] = True

    payload = json.dumps(summary, sort_keys=True).encode("utf-8")
    cert_sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return summary


if __name__ == "__main__":
    run_all_checks()
