#!/usr/bin/env python3
"""Zero-float exact integer & finite-ring verifier for arXiv:2611.25002
(On Hilbert's tenth problem over quadratic fields, Zhi-Wei Sun).
"""
import hashlib
import math


def mul_z_sqrt3(u1: int, v1: int, u2: int, v2: int, mod: int | None = None) -> tuple[int, int]:
    """Multiply (u1 + v1*sqrt(3)) * (u2 + v2*sqrt(3))."""
    a = u1 * u2 + 3 * v1 * v2
    b = u1 * v2 + u2 * v1
    if mod is not None:
        return (a % mod, b % mod)
    return (a, b)


def pow_z_sqrt3(u: int, v: int, e: int, mod: int | None = None) -> tuple[int, int]:
    res = (1, 0)
    base = (u % mod, v % mod) if mod is not None else (u, v)
    for _ in range(e):
        res = mul_z_sqrt3(res[0], res[1], base[0], base[1], mod)
    return res


def verify_all() -> None:
    checks = 0
    lines = []

    # 1. Exact Z[sqrt(3)] identities from Sec. 2 (Lemma lem:P0, pi, eps, a, q_*)
    a = (4, 1)
    eps = (2, 1)
    pi = (1, 1)
    assert pow_z_sqrt3(pi[0], pi[1], 2) == (2 * eps[0], 2 * eps[1])  # pi^2 = 2*eps
    assert mul_z_sqrt3(eps[0], eps[1], a[0], a[1]) == (11, 6)  # eps*a = 11 + 6*sqrt(3)
    # (16*a)/eps = 16*(4 + sqrt(3))*(2 - sqrt(3)) = 16*(5 - 2*sqrt(3)) = 80 - 32*sqrt(3)
    eps_inv = (2, -1)
    assert mul_z_sqrt3(eps[0], eps[1], eps_inv[0], eps_inv[1]) == (1, 0)
    div16 = mul_z_sqrt3(16 * a[0], 16 * a[1], eps_inv[0], eps_inv[1])
    assert div16 == (80, -32)

    # Lemma lem:P0 point verification: P0 = (244 + 139*sqrt(3), 5334 + 3082*sqrt(3)) on y^2 = x^3 - a^2*x
    x0 = (244, 139)
    y0 = (5334, 3082)
    lhs = pow_z_sqrt3(y0[0], y0[1], 2)
    x3 = pow_z_sqrt3(x0[0], x0[1], 3)
    a2x = mul_z_sqrt3(pow_z_sqrt3(a[0], a[1], 2)[0], pow_z_sqrt3(a[0], a[1], 2)[1], x0[0], x0[1])
    rhs = (x3[0] - a2x[0], x3[1] - a2x[1])
    assert lhs == rhs
    assert math.gcd(80, 68) == 4
    checks += 6
    lines.append("Z_SQRT3_IDENTITY_CHECKS=6")

    # 2. Lemma lem:thirteen finite field F_13 checks:
    # Norm(a) = 4^2 - 3 = 13, sqrt(3) === -4 === 9 (mod 13), eps === 11 (mod 13)
    assert (4 * 4 - 3) == 13
    assert (-4) * (-4) % 13 == 3
    assert (2 + (-4)) % 13 == 11
    f13_sq = {(x * x) % 13 for x in range(1, 13)}
    f13_4th = {(x * x * x * x) % 13 for x in range(1, 13)}
    assert f13_sq == {1, 3, 4, 9, 10, 12}
    assert f13_4th == {1, 3, 9}
    assert 11 not in f13_sq and 7 not in f13_sq
    assert 10 not in f13_4th and 12 not in f13_4th
    checks += 7
    lines.append("F13_FOURTH_POWER_CHECKS=7")

    # 3. Lemma lem:dyadic EXHAUSTIVE verification in R = (Z/128Z)[X] / (X^2 - 3) (|R| = 128^2 = 16384):
    # Paper asserts |squares| = 1368, |4th_powers| = 275, |unit_4th_powers| = 256,
    # and (11 + 6X)*U^4 + (80 - 32X)*V^4 is NEVER a square on either chart!
    M = 128
    squares = set()
    fourth_powers = set()
    unit_fourth_powers = set()
    for u in range(M):
        for v in range(M):
            sq = ((u * u + 3 * v * v) % M, (2 * u * v) % M)
            squares.add(sq)
            # q = sq^2 = (u + v*X)^4
            q = ((sq[0] * sq[0] + 3 * sq[1] * sq[1]) % M, (2 * sq[0] * sq[1]) % M)
            fourth_powers.add(q)
            # Unit iff norm (u^2 - 3*v^2) is odd (since R/(2, 1+X) has norm ideal)
            if (u * u - 3 * v * v) % 2 == 1:
                unit_fourth_powers.add(q)

    assert len(squares) == 1368
    assert len(fourth_powers) == 275
    assert len(unit_fourth_powers) == 256

    c1 = (11, 6)
    c2 = (80, (-32) % M)
    chart1_checks = 0
    for u4 in unit_fourth_powers:
        t1 = mul_z_sqrt3(c1[0], c1[1], u4[0], u4[1], M)
        for v4 in fourth_powers:
            t2 = mul_z_sqrt3(c2[0], c2[1], v4[0], v4[1], M)
            assert ((t1[0] + t2[0]) % M, (t1[1] + t2[1]) % M) not in squares
            chart1_checks += 1
    chart2_checks = 0
    for v4 in unit_fourth_powers:
        t2 = mul_z_sqrt3(c2[0], c2[1], v4[0], v4[1], M)
        for u4 in fourth_powers:
            t1 = mul_z_sqrt3(c1[0], c1[1], u4[0], u4[1], M)
            assert ((t1[0] + t2[0]) % M, (t1[1] + t2[1]) % M) not in squares
            chart2_checks += 1

    assert chart1_checks == 256 * 275 and chart2_checks == 256 * 275
    checks += 3 + chart1_checks + chart2_checks
    lines.append(f"DYADIC_128_SQUARES={len(squares)}_F4={len(fourth_powers)}_UF4={len(unit_fourth_powers)}_CHARTS={chart1_checks + chart2_checks}")

    # 4. Seven-contact pullback parameters (Eq. ab): q_* = 367, D_* = q_*^2 + 3 = 134692
    q_star = 367
    D_star = q_star * q_star + 3
    assert D_star == 134692
    checks += 1
    lines.append("SEVEN_CONTACT_QSTAR=367")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
