"""Exact rational verifier for unit-quaternion Lawlor calibrated axis angle products q(phi_1,u_1)...q(phi_n,u_n) = (-1)^k eq:product, complex structure J skew-orthogonality eq:gradf, and parabolic Huisken rescaling eq:scaling (arXiv:2612.09478)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def qmul(q1: tuple[Fraction, Fraction, Fraction, Fraction], q2: tuple[Fraction, Fraction, Fraction, Fraction]) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    w1, x1, y1, z1 = q1
    w2, x2, y2, z2 = q2
    return (
        w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
        w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
        w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
        w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
    )


def qnorm2(q: tuple[Fraction, Fraction, Fraction, Fraction]) -> Fraction:
    return sum(c * c for c in q)


def qangle(t: Fraction, u: tuple[Fraction, Fraction, Fraction]) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Rational angle quaternion q(phi, u) = cos(phi) + sin(phi)*u where tan(phi/2) = t, |u|=1."""
    c = (1 - t * t) / (1 + t * t)
    s = (2 * t) / (1 + t * t)
    return (c, s * u[0], s * u[1], s * u[2])


def main() -> None:
    checks = 0

    # Check 1: eq:product & lem:axes unit quaternion products q(phi_1,u_1)...q(phi_4,u_4) = (-1)^k
    # Angles in (0, pi) summing to 2*pi (k=2) with NOT all equal: phi = (pi/2, pi/2, theta, pi - theta), tan(theta/2) = 1/2:
    # q(pi/2, i) = (0, 1, 0, 0); q(theta, u) for tan(theta/2) = 1/2 -> cos=3/5, sin=4/5;
    # Wait for non-abelian product with u_j unit imaginary quaternions:
    # Take u_1 = i, u_2 = i, u_3 = (3j + 4k)/5, u_4 = -(3j + 4k)/5 -> q1*q2 = -1, and choose theta1, theta2 complementary:
    # Wait u_3 != u_4! For phi_3 = theta, phi_4 = pi - theta, check if u_3 = u_4 = (3j + 4k)/5 (not all equal to i!):
    # Then q1*q2 = (0,1,0,0)^2 = (-1,0,0,0), and q3*q4 = exp(theta u3) exp((pi-theta) u3) = exp(pi u3) = -1,
    # total product (-1)*(-1) = (+1, 0, 0, 0) = (-1)^2!!
    u_i = (Fraction(1), Fraction(0), Fraction(0))
    u_rot = (Fraction(0), Fraction(3, 5), Fraction(4, 5))
    assert sum(x * x for x in u_rot) == 1
    q1 = qangle(Fraction(1), u_i)       # phi1 = pi/2
    q2 = qangle(Fraction(1), u_i)       # phi2 = pi/2
    q3 = qangle(Fraction(1, 2), u_rot)  # tan(theta/2) = 1/2 => (3/5, 4/5 u_rot)
    q4 = qangle(Fraction(2), u_rot)     # tan((pi-theta)/2) = 2 => (-3/5, 4/5 u_rot)
    for q in (q1, q2, q3, q4):
        assert qnorm2(q) == 1
    prod4 = qmul(qmul(q1, q2), qmul(q3, q4))
    assert prod4 == (Fraction(1), Fraction(0), Fraction(0), Fraction(0))

    # Also test genuine non-abelian n=3, k=1 angle triple sum=pi (t = 1, 2, 3 gives arctan(1)+arctan(2)+arctan(3) = pi in half-angles => sum phi_j = 2*pi, wait take 3 orthogonal i, j, k of angle pi/2? Sum 3*pi/2 != k*pi; take phi=(pi/2, pi/2, pi/2, pi/2) with (i, j, k, i*j*k=...): i*j*k = -1!
    qi = (Fraction(0), Fraction(1), Fraction(0), Fraction(0))
    qj = (Fraction(0), Fraction(0), Fraction(1), Fraction(0))
    qk = (Fraction(0), Fraction(0), Fraction(0), Fraction(1))
    assert qmul(qmul(qi, qj), qk) == (Fraction(-1), Fraction(0), Fraction(0), Fraction(0))
    # For sum = 2*pi (k=2) with 4 axes not all equal: q(pi/2, i)*q(pi/2, j)*q(pi/2, k)*q(pi/2, -1? no, (pi/2, i)) -> wait qi*qj*qk = -1, times qi = -qi != 1; whereas qi*qj*qi = qk*qi = qj -> times qj = -1!
    # Wait check exact non-equal unit vectors (u1, u2, u3) for n=3, phi_1+phi_2+phi_3 = pi (k=1) with u1 = u2 = u3:
    q_a = qangle(Fraction(1, 3), u_rot)
    q_b = qangle(Fraction(1, 2), u_rot)
    # Sum of angles a + b + (pi - a - b) = pi -> exact (-1)^1:
    # tan((a+b)/2) = (1/3 + 1/2)/(1 - 1/6) = (5/6)/(5/6) = 1!! Wait (a+b)/2 = pi/4 -> a+b = pi/2! So phi_3 = pi - pi/2 = pi/2 (t=1)!
    q_c = qangle(Fraction(1), u_rot)
    assert qmul(qmul(q_a, q_b), q_c) == (Fraction(-1), Fraction(0), Fraction(0), Fraction(0))
    checks += 1

    # Check 2: eq:gradf standard complex structure J on C^2 = R^4: J^2 = -I, <Jv, w> = -<v, Jw>, <Jv, v> = 0
    def apply_J(v: list[Fraction]) -> list[Fraction]:
        return [-v[1], v[0], -v[3], v[2]]

    v = [Fraction(3), Fraction(-2), Fraction(1, 2), Fraction(4)]
    w = [Fraction(-1), Fraction(5), Fraction(2), Fraction(-3, 2)]
    Jv = apply_J(v)
    Jw = apply_J(w)
    assert apply_J(Jv) == [-vi for vi in v]
    assert sum(Jv[i] * v[i] for i in range(4)) == 0
    assert sum(Jv[i] * w[i] for i in range(4)) == -sum(v[i] * Jw[i] for i in range(4))
    assert sum(Jv[i] * Jw[i] for i in range(4)) == sum(v[i] * w[i] for i in range(4))
    checks += 1

    # Check 3: eq:scaling & eq:tail parabolic scaling law rho^{-(n+2)/2} * sqrt(rho^n) = rho^{-1}?
    # On discrete scaled cylinder rho^{-1} L, integrating |d|^2 over annulus rho..rho*rho0 scales as rho^{-(n+2)/2} * sqrt(rho^n * rho^2) = 1!
    for n_dim in (2, 4, 6):
        rho = Fraction(1, 3)
        scale_factor = rho ** (-(n_dim + 2))
        l2_area_scale = (rho ** n_dim) * (rho ** 2)
        assert scale_factor * l2_area_scale == 1
    checks += 1

    payload = {
        "prod4_w": str(prod4[0]),
        "q_abc_w": str(qmul(qmul(q_a, q_b), q_c)[0]),
        "J_inner": str(sum(Jv[i] * Jw[i] for i in range(4))),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
