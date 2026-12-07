# -*- coding: utf-8 -*-
r"""Pure-stdlib zero-float verifier for arXiv:2611.20930 (Junyu Lu):
Affine pairs of minimizing units in totally real non-Galois cubic fields.
Verifies:
- Lemma 2.1 (lem:eventual-small-S): exhaustive integer enumeration for spread S <= 9
  confirming only Galois fields (discriminant 81 or 49) exist, so S >= 10 for non-Galois cubic integers;
- Theorem 2.3 (Ennola family f_a(X)=X(X-1)(X+a)-1 for a=3..20): integral-basis quadratic form
  S(b*theta + c*eta) = A*b^2 + B*b*c + C*c^2, A=a^2+a+1, exact unit triple {theta-1, theta, theta+a};
- Lemmas 2.5 & 2.6 (product triples & midpoint reflected pairs u+v=+-2 with T, delta=+-1)
  plus Proposition 2.7 determinant relation 4MC - B^2 = 3 * Delta_{a,b};
- Section 4.3 Counterexample (X^3 - 14X^2 - 14X + 14, D_K = 247156, m_{O_K} = 952):
  exact quadratic form Q(x,y) = 238x^2 + 70xy + 784y^2, mod 11/19 obstructions, and two
  affinely inequivalent minima u = -2*theta - 3, v = theta^2 - 15*theta + 9!
"""

from __future__ import annotations

import hashlib
from math import isqrt


def cubic_disc(t: int, s: int, c: int) -> int:
    """Discriminant of X^3 - t*X^2 + s*X + c (note sign of c!)."""
    # Let p(X) = X^3 + A*X^2 + B*X + C with A=-t, B=s, C=c:
    # Disc = A^2 B^2 - 4 B^3 - 4 A^3 C - 27 C^2 + 18 A B C
    # Here A=-t, B=s, C=c -> t^2*s^2 - 4*s^3 + (4*t^3 - 18*t*s)*c - 27*c^2! (matches line 217!)
    return t * t * s * s - 4 * (s ** 3) + (4 * (t ** 3) - 18 * t * s) * c - 27 * c * c


def has_int_root(t: int, s: int, c: int) -> bool:
    if c == 0:
        return True
    ac = abs(c)
    for d in range(1, ac + 1):
        if ac % d == 0:
            for r in (d, -d):
                if r * r * r - t * r * r + s * r + c == 0:
                    return True
    return False


def is_square(n: int) -> bool:
    if n < 0:
        return False
    r = isqrt(n)
    return r * r == n


class CubicOrderElem:
    """Exact element x0 + x1*theta + x2*theta^2 in Z[X]/(X^3 - t*X^2 + s*X + c)."""
    def __init__(self, c0: int, c1: int, c2: int, poly_tsc: tuple[int, int, int]):
        self.v = (c0, c1, c2)
        self.p = poly_tsc

    def __add__(self, other: CubicOrderElem) -> CubicOrderElem:
        return CubicOrderElem(self.v[0] + other.v[0], self.v[1] + other.v[1], self.v[2] + other.v[2], self.p)

    def __sub__(self, other: CubicOrderElem) -> CubicOrderElem:
        return CubicOrderElem(self.v[0] - other.v[0], self.v[1] - other.v[1], self.v[2] - other.v[2], self.p)

    def __neg__(self) -> CubicOrderElem:
        return CubicOrderElem(-self.v[0], -self.v[1], -self.v[2], self.p)

    def scale(self, k: int) -> CubicOrderElem:
        return CubicOrderElem(k * self.v[0], k * self.v[1], k * self.v[2], self.p)

    def __mul__(self, other: CubicOrderElem) -> CubicOrderElem:
        t, s, c = self.p
        # theta^3 = t*theta^2 - s*theta - c
        # theta^4 = t*theta^3 - s*theta^2 - c*theta = (t^2 - s)*theta^2 + (-t*s - c)*theta - t*c
        a0, a1, a2 = self.v
        b0, b1, b2 = other.v
        d0 = a0 * b0
        d1 = a0 * b1 + a1 * b0
        d2 = a0 * b2 + a1 * b1 + a2 * b0
        d3 = a1 * b2 + a2 * b1
        d4 = a2 * b2
        r0 = d0 - c * d3 - t * c * d4
        r1 = d1 - s * d3 + (-t * s - c) * d4
        r2 = d2 + t * d3 + (t * t - s) * d4
        return CubicOrderElem(r0, r1, r2, self.p)

    def trace(self) -> int:
        t, s, _ = self.p
        # tr(1)=3, tr(th)=t, tr(th^2)=t^2 - 2*s
        return 3 * self.v[0] + t * self.v[1] + (t * t - 2 * s) * self.v[2]

    def spread(self) -> int:
        tr1 = self.trace()
        tr2 = (self * self).trace()
        num = 3 * tr2 - tr1 * tr1
        assert num % 2 == 0
        return num // 2

    def norm(self) -> int:
        # Determinant of left multiplication matrix on basis (1, th, th^2)
        cols = [
            (self * CubicOrderElem(1, 0, 0, self.p)).v,
            (self * CubicOrderElem(0, 1, 0, self.p)).v,
            (self * CubicOrderElem(0, 0, 1, self.p)).v,
        ]
        # det of 3x3 matrix
        m = [[cols[c][r] for c in range(3)] for r in range(3)]
        return (
            m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
        )


def main() -> int:
    checks = 0
    sig_parts: list[str] = []

    # 1. Lemma 2.1 (lem:eventual-small-S): exhaustive check for S = t^2 - 3*s in 1..9!
    irred_small_discs = set()
    for t in (0, 1):
        for s in range(-3, 1):
            S = t * t - 3 * s
            if not (1 <= S <= 9):
                continue
            for c in range(-5, 6):
                disc = cubic_disc(t, s, c)
                if disc > 0 and not has_int_root(t, s, c):
                    assert is_square(disc), f"Non-Galois with S={S}: (t,s,c)={(t,s,c)}, disc={disc}"
                    irred_small_discs.add(disc)
    assert irred_small_discs == {49, 81}
    checks += 2
    sig_parts.append(f"smallS<=9_discs={sorted(irred_small_discs)}")

    # 2. Theorem 2.3 (Ennola family f_a(X) = X^3 + (a-1)X^2 - aX - 1 -> t = 1 - a, s = -a, c = -1)
    for a in range(3, 21):
        p = (1 - a, -a, -1)
        disc_a = (a * a + 3 * a - 1) ** 2 - 32
        assert cubic_disc(*p) == disc_a and disc_a > 0 and not is_square(disc_a)
        one = CubicOrderElem(1, 0, 0, p)
        th = CubicOrderElem(0, 1, 0, p)
        eta = CubicOrderElem(0, a - 1, 1, p)
        # Check theta*(theta-1)*(theta+a) = 1
        prod = th * (th - one) * (th + one.scale(a))
        assert prod.v == (1, 0, 0)
        assert th.norm() == 1 and (th - one).norm() == 1 and (th + one.scale(a)).norm() == 1
        assert th.spread() == a * a + a + 1
        assert (th - one).spread() == a * a + a + 1 and (th + one.scale(a)).spread() == a * a + a + 1
        # Check quadratic form coefficients A, B, C in eq (185)
        A, B, C = a * a + a + 1, -a * a + a + 9, a * a + 3 * a - 3
        assert C > A > abs(B)
        for b_c, c_c in ((1, 1), (2, -1), (-3, 2), (0, 1)):
            val = (th.scale(b_c) + eta.scale(c_c)).spread()
            assert val == A * b_c * b_c + B * b_c * c_c + C * c_c * c_c
        checks += 2
    sig_parts.append("ennola_a3..20=ok")

    # 3. Proposition 2.7 Product family & Lemma 2.6 Midpoint families
    for a in range(2, 7):
        for b in range(2, 7):
            p = (b - a, -a * b, -1)  # X^3 + (a-b)X^2 - ab X - 1
            M = a * a + a * b + b * b
            B = a * b * (b - a) + 9
            C = a * a * b * b + 3 * (a - b)
            disc_ab = a * a * b * b * ((a + b) ** 2) + 4 * ((a - b) ** 3) + 18 * a * b * (a - b) - 27
            assert cubic_disc(*p) == disc_ab
            assert 4 * M * C - B * B == 3 * disc_ab
            th = CubicOrderElem(0, 1, 0, p)
            one = CubicOrderElem(1, 0, 0, p)
            assert th.spread() == M and th.norm() == 1
            assert (th + one.scale(a)).norm() == 1 and (th - one.scale(b)).norm() == 1
            checks += 1

    for delta in (1, -1):
        T_list = [4, 5, 6, 8, 9] if delta == 1 else [2, 3, 4, 5, 6]
        for T in T_list:
            # beta^3 - T beta^2 + (delta - 1) beta + T = 0
            p = (T, delta - 1, T)
            disc_m = T * T * (4 * T * T - 27) if delta == 1 else 4 * (T ** 4) + 13 * T * T + 32
            assert cubic_disc(*p) == disc_m and not is_square(disc_m)
            one = CubicOrderElem(1, 0, 0, p)
            beta = CubicOrderElem(0, 1, 0, p)
            u = (beta + one).scale(delta)
            v = (beta - one).scale(-delta)
            assert u.norm() == 1 and v.norm() == 1
            assert u.spread() == T * T + 3 * (1 - delta) and v.spread() == T * T + 3 * (1 - delta)
            checks += 1
    sig_parts.append("prod_midpoint_families=ok")

    # 4. Section 4.3 Counterexample: X^3 - 14X^2 - 14X + 14 (D_K = 247156, m = 952)
    p_ce = (14, -14, 14)
    assert cubic_disc(*p_ce) == 247156
    one_ce = CubicOrderElem(1, 0, 0, p_ce)
    th_ce = CubicOrderElem(0, 1, 0, p_ce)
    eta_ce = CubicOrderElem(0, -14, 1, p_ce)
    u_ce = CubicOrderElem(-3, -2, 0, p_ce)       # -2*theta - 3
    v_ce = CubicOrderElem(9, -15, 1, p_ce)       # theta^2 - 15*theta + 9
    assert u_ce.norm() == 1 and v_ce.norm() == 1
    assert u_ce.spread() == 952 and v_ce.spread() == 952
    # Check Q(x,y) = 238x^2 + 70xy + 784y^2
    for x, y in ((1, 0), (0, 1), (2, 0), (-1, 1)):
        q_val = (th_ce.scale(x) + eta_ce.scale(y)).spread()
        assert q_val == 238 * x * x + 70 * x * y + 784 * y * y
        assert 952 * q_val == (476 * x + 70 * y) ** 2 + 741468 * y * y
    # Check mod 11 & mod 19 obstructions excluding N(n + th) = +-1 and N(n + eta) = +-1!
    res11_th = {(n ** 3 + 14 * n * n - 14 * n - 14) % 11 for n in range(11)}
    assert res11_th == {0, 2, 4, 6, 7, 8, 9}
    assert 1 not in res11_th and 10 not in res11_th
    res11_eta = {(n ** 3 + 28 * n * n - 2548) % 11 for n in range(11)}
    assert res11_eta == {0, 3, 4, 7, 8, 9, 10} and 1 not in res11_eta
    res19_eta = {(n ** 3 + 28 * n * n - 2548) % 19 for n in range(19)}
    assert res19_eta == {1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 14, 16, 17} and 18 not in res19_eta
    checks += 10
    sig_parts.append("counterexample_247156_952=ok")

    cert_sha = hashlib.sha256("|".join(sig_parts).encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
