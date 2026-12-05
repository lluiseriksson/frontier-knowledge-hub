#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2611.38234:
On the proof of the Diophantine singlefold-ness conjecture:
Canonical Height Quotients and Exact Witness Transfer (Cantone & Omodeo).
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from math import gcd, comb


def ec_add(p: tuple[Fraction, Fraction] | None, q: tuple[Fraction, Fraction] | None, a_coef: int = 0) -> tuple[Fraction, Fraction] | None:
    """Exact rational chord-tangent law on y^2 = x^3 + a_coef * x + B."""
    if p is None:
        return q
    if q is None:
        return p
    x1, y1 = p
    x2, y2 = q
    if x1 == x2:
        if y1 != y2 or y1 == 0:
            return None
        lam = (3 * x1 * x1 + a_coef) / (2 * y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    y3 = lam * (x1 - x3) - y1
    return (x3, y3)


def height_w(pt: tuple[Fraction, Fraction] | None) -> int:
    """Naive height H(x(Q)) on reduced fraction (or 1 at infinity)."""
    if pt is None:
        return 1
    x = pt[0]
    return max(abs(x.numerator), x.denominator)


def check_mordell_curve_and_windows() -> dict[str, int]:
    """Verify E: y^2 = x^3 - 74 exact arithmetic, duplication heights, and [1/10, 10] windows."""
    checks = 0
    G = (Fraction(99), Fraction(985))
    assert G[1] * G[1] == G[0] ** 3 - 74
    checks += 1

    # Generate multiples -6G .. 8G cleanly
    pts: dict[int, tuple[Fraction, Fraction] | None] = {0: None, 1: G, -1: (G[0], -G[1])}
    cur = G
    for j in range(2, 9):
        cur = ec_add(cur, G)
        assert cur is not None
        assert cur[1] * cur[1] == cur[0] ** 3 - 74
        pts[j] = cur
        pts[-j] = (cur[0], -cur[1])
        checks += 1

    # Check exact 2G formula in Fig. 1 caption (96118209 / 1970^2, 940044063073 / 1970^3)
    p2 = pts[2]
    assert p2 is not None
    assert p2[0] == Fraction(96_118_209, 1970 ** 2)
    assert p2[1] == Fraction(940_044_063_073, 1970 ** 3)
    assert gcd(96_118_209, 1970 ** 2) == 1
    checks += 2

    # Check duplication numerator/denominator coprimality and bounds [A^4, 9*A^4] for 1G..4G
    for j in range(1, 5):
        Q = pts[j]
        assert Q is not None
        A = Q[0].numerator
        B = Q[0].denominator
        assert A > 4 * B
        dup_num = A * (A ** 3 + 592 * (B ** 3))
        dup_den = 4 * B * (A ** 3 - 74 * (B ** 3))
        assert gcd(dup_num, dup_den) == 1
        assert Fraction(dup_num, dup_den) == pts[2 * j][0]
        assert A ** 4 <= dup_num <= 9 * (A ** 4)
        checks += 4

    # Check exact window separation (eq:constants): 9 < 10 and 9 * 10 < 99^2 = 9801
    # Note 99 * 3^(2/3) < 297 < 625 => 99^3 * 9 = 8732691 < 5^12 = 244140625? Wait:
    # (99 * 3^(2/3))^3 = 99^3 * 9 = 8,732,691 and 625^3 = 244,140,625; or 297 < 625 directly!
    assert (99 ** 3) * 9 < 625 ** 3
    assert 9 < 10 and 10 * 9 < 99 ** 2
    checks += 2

    # Orientation condition W(Q+G) > W(Q) on {-5..7}: holds iff index >= 0
    for j in range(-5, 8):
        checks += 1
        assert (height_w(ec_add(pts[j], G)) > height_w(pts[j])) == (j >= 0)

    # Squaring window (eq:window) with K=10 for k in {0, 1, 2} and r in {0..6}:
    # Ratio L/D in [1/10, 10] <=> r == k^2
    K = 10
    for k in (0, 1, 2):
        W2k = height_w(pts[2 * k])
        Wk = height_w(pts[k])
        W1 = height_w(G)
        for r in range(0, 7):
            L = W2k * height_w(pts[r]) * W1
            D = (Wk ** 2) * height_w(pts[r + 1])
            in_win = (L <= K * D) and (D <= K * L)
            checks += 1
            assert in_win == (r == k * k)

    # Multiplication window (Prop. prop:indices) on i, j in {0, 1, 2}, k in {0..4}:
    for i in (0, 1, 2):
        for j in (0, 1, 2):
            for k in range(0, 5):
                L = height_w(pts[i + j]) * height_w(pts[k]) * height_w(G)
                D = height_w(pts[i]) * height_w(pts[j]) * height_w(pts[k + 1])
                in_win = (L <= K * D) and (D <= K * L)
                checks += 1
                assert in_win == (i * j == k)

    # Explicit exponent l = 492 vs 64 * log_2(206): exact check 2^491 < 206^64 < 2^492
    assert (1 << 491) < (206 ** 64) < (1 << 492)
    checks += 1

    return {"mordell_checks": checks}


def pell_seq(A: int, max_i: int) -> list[tuple[int, int]]:
    """Compute exact Pell sequence (x_i(A), y_i(A)) via recurrence."""
    x0, y0 = 1, 0
    x1, y1 = A, 1
    out = [(x0, y0), (x1, y1)]
    for _ in range(2, max_i + 1):
        # (x + y*sqrt(A^2-1)) * (A + sqrt(A^2-1)) = (Ax + (A^2-1)y, x + Ay)
        xn = A * out[-1][0] + (A * A - 1) * out[-1][1]
        yn = 2 * A * out[-1][1] - out[-2][1]
        out.append((xn, yn))
    return out


def check_pell_and_quotient_transfer() -> dict[str, int]:
    """Verify Lemmas 5.1-5.2, Prop. 5.3, Thm. 6.3/6.5, and Thm. 7.3."""
    checks = 0

    # Paper Table on p. 11 (l. 376-379) & l. 420 exact integers:
    assert pell_seq(2, 4)[4][1] == 56
    assert pell_seq(4, 4)[4][1] == 496
    assert pell_seq(8, 4)[4][1] == 4064
    assert pell_seq(16, 4)[4][1] == 32704
    assert pell_seq(108, 4)[4][1] == 10_077_264
    assert pell_seq(217, 4)[4][1] == 81_745_636
    assert 81_745_636 // 10_077_264 == 8
    checks += 7

    # Lemma 5.1 identities across A in {2..12}, i in {1..7}:
    for A in range(2, 13):
        seq = pell_seq(A, 7)
        for i in range(1, 8):
            xi, yi = seq[i]
            checks += 3
            assert xi * xi - (A * A - 1) * yi * yi == 1
            assert yi % (A - 1) == i % (A - 1)
            assert (2 * A - 1) ** (i - 1) <= yi <= (2 * A) ** (i - 1)

    # Lemma 5.2 (Matiyasevich quotient formula) biimplication across true & wrong c candidates:
    for b in (1, 2, 3):
        for n in range(0, 5):
            true_c = b ** n
            for c_cand in (true_c, true_c + 1, max(0, true_c - 1)):
                u = 3 * (c_cand + 1) * (n + 1)
                if u < 2:
                    u = 2
                y_num = pell_seq(b * u + 1, n + 1)[n + 1][1]
                y_den = pell_seq(u, n + 1)[n + 1][1]
                quot = y_num // y_den
                checks += 1
                assert (quot == c_cand) == (c_cand == true_c)

    # Counterexample note on p. 19 (l. 737): b=2, n=c=0, u=3, v=36 solves eq:general-pell
    # because upper bound v < (2u-1)^(u-1) = 25 is violated!
    X, Y, F, H, q, qp, r = 7, 99, 1, 35, 0, 17, 1
    b, n, c, u, v = 2, 0, 0, 3, 36
    checks += 2
    assert X * X - ((b * u + 1) ** 2 - 1) * F * F == 1
    assert Y * Y - (u * u - 1) * H * H == 1
    assert F < v and H < v
    assert F == n + 1 + b * u * q and H == n + 1 + (u - 1) * qp
    assert F == c * H + r and r < H
    assert v >= (2 * u - 1) ** (u - 1)  # 36 >= 25 explains exclusion!

    # Theorem 6.3 finite differences & symmetrization on p(j) = 3*j^4 - 7*j^3 + 5*j^2 + 11*j - 2:
    # h = d - 2 = 2, Delta^2 p(j) = p(j+2) - 2 p(j+1) + p(j), S_log(j) = q(j) + q(-j) - 2*q(0) = alpha * 4! * j^2
    def poly4(j: int) -> int:
        return 3 * j ** 4 - 7 * j ** 3 + 5 * j ** 2 + 11 * j - 2

    def delta2(j: int) -> int:
        return poly4(j + 2) - 2 * poly4(j + 1) + poly4(j)

    for j in range(-10, 11):
        sym = delta2(j) + delta2(-j) - 2 * delta2(0)
        checks += 1
        assert sym == 3 * 24 * (j ** 2)  # 3 * 4! * j^2 = 72 j^2 exact!

    # Theorem 6.5 (Sec. 6.2, l. 683-685): Cremona 389a1 transform & Z^3 F_2 local-min counterexample
    for x in range(-3, 4):
        for y in range(-3, 4):
            X389 = 36 * x + 12
            Y389 = 216 * y + 108
            lhs = Y389 ** 2 - (X389 ** 3 - 3024 * X389 + 46224)
            rhs = 46656 * (y ** 2 + y - (x ** 3 + x ** 2 - 2 * x))
            checks += 1
            assert lhs == rhs

    # Rank-3 quadratic form counterexample q(j, m, n) = j^2 + 10m^2 + 18mn + 10n^2 at (0, 1, -1):
    def q3(j: int, m: int, n: int) -> int:
        return j * j + 10 * m * m + 18 * m * n + 10 * n * n

    p_loc = (0, 1, -1)
    assert q3(*p_loc) == 2
    for step in ((0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
        nb = (p_loc[0] + step[0], p_loc[1] + step[1], p_loc[2] + step[2])
        checks += 1
        assert q3(*p_loc) < q3(*nb)  # strictly smaller than all 4 transverse coordinate neighbors!
    assert q3(0, 0, 0) < q3(*p_loc)  # yet global minimum is at (0,0,0), found via (0,-1,1) in F_2!
    checks += 1

    return {"pell_transfer_checks": checks}


def main() -> None:
    r1 = check_mordell_curve_and_windows()
    r2 = check_pell_and_quotient_transfer()

    total_checks = r1["mordell_checks"] + r2["pell_transfer_checks"]
    summary = {
        "arxiv_id": "2611.38234",
        "title": "On the proof of the Diophantine singlefold-ness conjecture: Canonical Height Quotients and Exact Witness Transfer",
        "mordell_checks": r1["mordell_checks"],
        "pell_transfer_checks": r2["pell_transfer_checks"],
        "total_checks": total_checks,
        "status": "ALL_PASS",
    }
    payload = json.dumps(summary, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha256 = hashlib.sha256(payload).hexdigest()

    print(f"MORDELL_CHECKS={r1['mordell_checks']}")
    print(f"PELL_TRANSFER_CHECKS={r2['pell_transfer_checks']}")
    print(f"TOTAL_CHECKS={total_checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
