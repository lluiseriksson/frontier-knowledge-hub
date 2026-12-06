#!/usr/bin/env python3
"""
Exact zero-float certificate for Ajai Choudhry (arXiv:2611.29568):
"Quadruples of integers whose elementary symmetric functions are perfect squares".

Verifies:
1. Exact polynomial identities Eqs. (sym1)-(vals2):
   x1 = f*g^2, x2 = f*h^2, x3 = g*f^2, x4 = g*h^2, m = (f+g)*(f*g + h^2), a_i = m*x_i:
   s1 = (f+g)^2 (f*g+h^2)^2, s3 = f^2 g^2 h^2 (f+g)^4 (f*g+h^2)^4,
   s4 = f^4 g^4 h^4 (f+g)^4 (f*g+h^2)^4,
   and s2 = f*g*(f+g)^2*(f*g+h^2)^2*(h^4 + (f+g)^2*h^2 + f^2*g^2).
2. All 5 reduced numerical quadruples in Table 1 (`quadruplesa1234`):
   - (4, 5, 8)   -> {420, 525, 1344, 1680}
   - (5, 8, 15)  -> {27560, 44096, 155025, 248040}
   - (1, 40, 3)  -> {369, 1640, 14760, 65600}
   - (16, 36, 21)-> {287924, 376064, 647829, 846144}
   - (8, 13, 65) -> {49728, 80808, 2020200, 3282825}
   plus gcd squared-free verification for reduced form, and verification of the 2P quadruple
   derived from (f, g, h) = (801, 3025, 4840).
3. Exact Fraction birational transformation (eqs. biratfy-ecXY) between cubic
   y^2 = 445*f^3 + 3200*f^2 + 28480*f and Weierstrass curve Y^2 = X^3 - X^2 + 578767*X - 173493663,
   plus exact elliptic point doubling P = (712, 24475) -> 2P = (200517/484, -124731987/10648)
   and second generator G2 = (1909/4, 116261/8).
"""

from fractions import Fraction
import hashlib
import json
import math


def elem_sym_4(a: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    a1, a2, a3, a4 = a
    s1 = a1 + a2 + a3 + a4
    s2 = a1 * a2 + a1 * a3 + a1 * a4 + a2 * a3 + a2 * a4 + a3 * a4
    s3 = a1 * a2 * a3 + a1 * a2 * a4 + a1 * a3 * a4 + a2 * a3 * a4
    s4 = a1 * a2 * a3 * a4
    return (s1, s2, s3, s4)


def reduce_quadruple(a: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    g = math.gcd(math.gcd(a[0], a[1]), math.gcd(a[2], a[3]))
    # Divide by largest square divisor of g
    sq = 1
    d = 2
    temp = g
    while d * d <= temp:
        while temp % (d * d) == 0:
            sq *= d * d
            temp //= d * d
        d += 1
    return tuple(sorted(x // sq for x in a))  # type: ignore[return-value]


def main() -> None:
    passed = 0
    total = 0

    def check(cond: bool, msg: str) -> None:
        nonlocal passed, total
        total += 1
        if not cond:
            raise AssertionError(f"FAILED: {msg}")
        passed += 1

    # 1. Exact parametric identities over grid of (f, g, h)
    for f in range(1, 6):
        for g in range(1, 6):
            for h in range(1, 6):
                x1, x2, x3, x4 = f * g * g, f * h * h, g * f * f, g * h * h
                m = (f + g) * (f * g + h * h)
                a = (m * x1, m * x2, m * x3, m * x4)
                s1, s2, s3, s4 = elem_sym_4(a)
                check(s1 == ((f + g) * (f * g + h * h)) ** 2, f"Exact s1 square at ({f},{g},{h})")
                check(s3 == (f * g * h * ((f + g) ** 2) * ((f * g + h * h) ** 2)) ** 2, f"Exact s3 square at ({f},{g},{h})")
                check(s4 == ((f * g * h * (f + g) * (f * g + h * h)) ** 2) ** 2, f"Exact s4 4th-power at ({f},{g},{h})")
                rhs_s2 = f * g * ((f + g) ** 2) * ((f * g + h * h) ** 2) * (h ** 4 + ((f + g) ** 2) * (h ** 2) + (f * g) ** 2)
                check(s2 == rhs_s2, f"Exact s2 factorization at ({f},{g},{h})")

    # 2. Table 1 numerical quadruples (eq. condy + reduced form)
    table1 = [
        ((4, 5, 8), (420, 525, 1344, 1680)),
        ((5, 8, 15), (27560, 44096, 155025, 248040)),
        ((1, 40, 3), (369, 1640, 14760, 65600)),
        ((16, 36, 21), (287924, 376064, 647829, 846144)),
        ((8, 13, 65), (49728, 80808, 2020200, 3282825)),
    ]
    for (f, g, h), expected_red in table1:
        y2 = f * g * (h ** 4) + f * g * ((f + g) ** 2) * (h ** 2) + (f ** 3) * (g ** 3)
        y_root = math.isqrt(y2)
        check(y_root * y_root == y2, f"Eq. condy has integer square y at ({f},{g},{h})")
        m = (f + g) * (f * g + h * h)
        raw = (m * f * g * g, m * f * h * h, m * g * f * f, m * g * h * h)
        red = reduce_quadruple(raw)
        check(red == expected_red, f"Reduced quadruple matches Table 1 for ({f},{g},{h})")
        s_vals = elem_sym_4(red)
        for idx, sv in enumerate(s_vals, start=1):
            r = math.isqrt(sv)
            check(r * r == sv, f"s_{idx} of Table 1 quadruple {expected_red} is an exact square ({r}^2)")
        check(s_vals[0] > 0, "Positive sum")

    # Smallest quadruple sum == 3969 == 63^2
    check(sum(table1[0][1]) == 63 ** 2, "Smallest quadruple sum is 3969 = 63^2")

    # 3. Birational elliptic curve Y^2 = X^3 - X^2 + 578767*X - 173493663 and 2P doubling
    def on_ecXY(X: Fraction, Y: Fraction) -> bool:
        return Y * Y == X ** 3 - X ** 2 + 578767 * X - 173493663

    def on_ecfy(f: Fraction, y: Fraction) -> bool:
        return y * y == 445 * (f ** 3) + 3200 * (f ** 2) + 28480 * f

    P = (Fraction(712), Fraction(24475))
    check(on_ecXY(*P), "Point P = (712, 24475) lies on Weierstrass curve eq. ecXY")
    G2 = (Fraction(1909, 4), Fraction(116261, 8))
    check(on_ecXY(*G2), "Second generator G2 = (1909/4, 116261/8) lies on eq. ecXY")

    # Exact tangent doubling 2P on Y^2 = X^3 + a2*X^2 + a4*X + a6 with a2 = -1, a4 = 578767
    xP, yP = P
    lam = (3 * xP * xP - 2 * xP + 578767) / (2 * yP)
    x2P = lam * lam + 1 - 2 * xP
    y2P = lam * (xP - x2P) - yP
    check((x2P, y2P) == (Fraction(200517, 484), Fraction(-124731987, 10648)),
          "2P matches Choudhry exact coordinates (200517/484, -124731987/10648)")
    check(on_ecXY(x2P, y2P), "2P lies on Weierstrass curve eq. ecXY")

    # Map back via eq. biratfy: f = (4X)/445 - 12/5, y = (8Y)/445
    f_P = (4 * xP) / 445 - Fraction(12, 5)
    y_P = (8 * yP) / 445
    check((f_P, y_P) == (Fraction(4), Fraction(440)) and on_ecfy(f_P, y_P), "P maps to (f, y) = (4, 440)")

    f_2P = (4 * x2P) / 445 - Fraction(12, 5)
    y_2P = (8 * y2P) / 445
    check((f_2P, y_2P) == (Fraction(801, 605), Fraction(-1401483, 6655)) and on_ecfy(f_2P, y_2P),
          "2P maps to (f, y) = (801/605, -1401483/6655)")

    # Verify the huge 2P reduced quadruple from (f, g, h) = (801, 3025, 4840)
    f0, g0, h0 = 801, 3025, 4840
    m0 = (f0 + g0) * (f0 * g0 + h0 * h0)
    red_2P = reduce_quadruple((m0 * f0 * g0 * g0, m0 * f0 * h0 * h0, m0 * g0 * f0 * f0, m0 * g0 * h0 * h0))
    expected_2P_red = (20975970565170, 79216368239250, 202793902692480, 765857123152000)
    check(red_2P == expected_2P_red, "2P reduced quadruple matches Choudhry eq. exactly")
    for idx, sv in enumerate(elem_sym_4(expected_2P_red), start=1):
        r = math.isqrt(sv)
        check(r * r == sv, f"2P quadruple s_{idx} is an exact integer square")

    payload = {
        "arxiv_id": "2611.29568",
        "author": "Ajai Choudhry",
        "smallest_quadruple": list(table1[0][1]),
        "point_2P_x": str(x2P),
        "checks_passed": passed,
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={passed}/{total}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
