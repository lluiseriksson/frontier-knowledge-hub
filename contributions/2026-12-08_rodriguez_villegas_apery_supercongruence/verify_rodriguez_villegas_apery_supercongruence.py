#!/usr/bin/env python3
"""Exact zero-float rational and p^3-modular verification of arXiv:2612.09118
(Explicit Rodriguez-Villegas Supercongruences via Deformations of Apery Sequences)."""

from fractions import Fraction
import hashlib
import math

CHECKS = 0


def chk(cond: bool, msg: str) -> None:
    global CHECKS
    if not cond:
        raise AssertionError(f"FAIL: {msg}")
    CHECKS += 1


def s_mul(a: list[Fraction], b: list[Fraction], N: int) -> list[Fraction]:
    out = [Fraction(0)] * N
    for i in range(min(N, len(a))):
        if a[i]:
            for j in range(min(N - i, len(b))):
                out[i + j] += a[i] * b[j]
    return out


def s_pow(a: list[Fraction], exp: int, N: int) -> list[Fraction]:
    """Integer power of q-series in Q[[q]] (positive or negative, assuming a[0] != 0)."""
    if exp == 0:
        out = [Fraction(0)] * N
        out[0] = Fraction(1)
        return out
    if exp < 0:
        inv_a = s_inv(a, N)
        return s_pow(inv_a, -exp, N)
    res = [Fraction(0)] * N
    res[0] = Fraction(1)
    base = a[:N]
    e = exp
    while e:
        if e & 1:
            res = s_mul(res, base, N)
        e >>= 1
        if e:
            base = s_mul(base, base, N)
    return res


def s_inv(a: list[Fraction], N: int) -> list[Fraction]:
    b = [Fraction(0)] * N
    b[0] = Fraction(1) / a[0]
    for n in range(1, N):
        s = sum((a[k] * b[n - k] for k in range(1, min(n + 1, len(a)))), Fraction(0))
        b[n] = -s / a[0]
    return b


def s_compose(f: list[Fraction], g: list[Fraction], N: int) -> list[Fraction]:
    """Compose f(g(q)) with g[0] == 0 modulo q^N."""
    assert g[0] == 0
    out = [Fraction(0)] * N
    gp = [Fraction(0)] * N
    gp[0] = Fraction(1)
    for c in f:
        if c:
            for k in range(N):
                out[k] += c * gp[k]
        gp = s_mul(gp, g, N)
    return out


def qdlog(f: list[Fraction], N: int) -> list[Fraction]:
    """Compute q * (df/dq) / f assuming f[0] != 0."""
    df = [k * f[k] for k in range(N)]
    return s_mul(df, s_inv(f, N), N)


def euler_phi(m: int, N: int) -> list[Fraction]:
    """Compute prod_{n>=1} (1 - q^{m*n}) mod q^N as list[Fraction]."""
    p = [Fraction(0)] * N
    p[0] = Fraction(1)
    for k in range(1, N):
        step = m * k
        if step >= N:
            break
        # multiply p by (1 - q^step) in descending order
        for j in range(N - 1, step - 1, -1):
            p[j] -= p[j - step]
    return p


def eta_quotient(spec: dict[int, int], N: int) -> tuple[int, list[Fraction]]:
    """Return (q_shift_times_24, f_series) where eta_prod = q^{shift/24} * f_series."""
    shift24 = sum(m * e for m, e in spec.items())
    ser = [Fraction(0)] * N
    ser[0] = Fraction(1)
    for m, e in spec.items():
        phi = euler_phi(m, N)
        ser = s_mul(ser, s_pow(phi, e, N), N)
    return shift24, ser


def eisenstein_E2(m: int, N: int) -> list[Fraction]:
    res = [Fraction(0)] * N
    res[0] = Fraction(1)
    for n in range(1, N):
        if m * n >= N:
            break
        sig1 = sum(d for d in range(1, n + 1) if n % d == 0)
        res[m * n] = Fraction(-24 * sig1)
    return res


def pochhammer(a: Fraction, k: int) -> Fraction:
    r = Fraction(1)
    for j in range(k):
        r *= a + j
    return r


def main() -> None:
    N = 16  # expansion depth in q and y

    # 1. Apery numbers alpha_n and 3-term recurrence
    alphas = [
        sum(Fraction((math.comb(n, k) * math.comb(n + k, k)) ** 2) for k in range(n + 1))
        for n in range(N)
    ]
    chk(alphas[:5] == [1, 5, 73, 1445, 33001], "Apery alpha_0..alpha_4")
    for n in range(N):
        hyp = sum((pochhammer(Fraction(-n), k) ** 2 * pochhammer(Fraction(n + 1), k) ** 2 / (math.factorial(k) ** 4) for k in range(n + 1)), Fraction(0))
        chk(hyp == alphas[n], f"lem:apery-hypergeom at n={n}")
    for n in range(1, N - 1):
        R_n = (2 * n + 1) * (17 * n * n + 17 * n + 5)
        lhs = ((n + 1) ** 3) * alphas[n + 1] - R_n * alphas[n] + (n ** 3) * alphas[n - 1]
        chk(lhs == 0, f"3-term Apery recurrence n={n}")

    # P_p(-1 - X) == P_p(X) and P_p(n) == alpha_n
    for p_prime in (5, 7, 11):
        def eval_Pp(X: Fraction) -> Fraction:
            return sum((pochhammer(-X, k) ** 2 * pochhammer(X + 1, k) ** 2 / (math.factorial(k) ** 4) for k in range(p_prime)), Fraction(0))
        for xval in (Fraction(0), Fraction(1), Fraction(2), Fraction(1, 3), Fraction(-1, 4)):
            chk(eval_Pp(-1 - xval) == eval_Pp(xval), f"prop:Hp-apery symmetry p={p_prime}, X={xval}")
        for n in range(p_prime):
            chk(eval_Pp(Fraction(n)) == alphas[n], f"P_{p_prime}({n}) == alpha_{n}")

    # 2. Modular parametrization x, y, Z, Chan-Zudilin Theorem & lem:dlog
    sh_x, x_ser = eta_quotient({3: 4, 6: 4, 1: -4, 2: -4}, N)
    sh_y, y_ser = eta_quotient({1: 12, 6: 12, 2: -12, 3: -12}, N)
    sh_Z, Z_ser = eta_quotient({1: 3, 2: 3, 3: -1, 6: -1}, N)
    chk(sh_x == 24 and sh_y == 24 and sh_Z == 0, "q-shifts x~q, y~q, Z~1")
    # Shift x_ser and y_ser to proper q^1-indexed series modulo q^N
    xq = [Fraction(0)] + x_ser[: N - 1]
    yq = [Fraction(0)] + y_ser[: N - 1]
    chk(xq[1] == 1 and xq[2] == 4, "x = q + 4q^2 + ...")
    chk(Z_ser[0] == 1 and Z_ser[1] == -3 and Z_ser[2] == -3, "Z = 1 - 3q - 3q^2 + ...")

    Ay_q = s_compose(alphas, yq, N)
    # Chan-Zudilin: A(y)^2 * y == Z^2 * x
    lhs_cz = s_mul(s_mul(Ay_q, Ay_q, N), yq, N)
    rhs_cz = s_mul(s_mul(Z_ser, Z_ser, N), xq, N)
    chk(lhs_cz == rhs_cz, "thm:CZ A(y)^2 * y == Z^2 * x mod q^16")

    # lem:dlog: q d/dq log y(q) == (1 - 9x) Z == 1/2 (E2(t) - 2 E2(2t) - 3 E2(3t) + 6 E2(6t))
    dlog_y = qdlog(y_ser, N)  # q d/dq (q * y_ser)/... = 1 + q * dlog(y_ser)
    dlog_y[0] += 1
    nine_x_Z = s_mul([(Fraction(1) if k == 0 else Fraction(0)) - 9 * xq[k] for k in range(N)], Z_ser, N)
    E2_combo = [
        Fraction(1, 2) * (eisenstein_E2(1, N)[k] - 2 * eisenstein_E2(2, N)[k] - 3 * eisenstein_E2(3, N)[k] + 6 * eisenstein_E2(6, N)[k])
        for k in range(N)
    ]
    chk(dlog_y[: N - 1] == nine_x_Z[: N - 1] == E2_combo[: N - 1], "lem:dlog triple equality")

    # 3. Apéry differential operator L(A(y)) == 0 and factorization L_E(W_E) == E^3 ...
    def theta_op(s: list[Fraction]) -> list[Fraction]:
        return [k * s[k] for k in range(len(s))]

    def apply_L(f: list[Fraction]) -> list[Fraction]:
        th1 = theta_op(f)
        th2 = theta_op(th1)
        th3 = theta_op(th2)
        term1 = th3
        # y * (2*theta + 1) * (17*theta^2 + 17*theta + 5) f
        # = y * (34*theta^3 + 51*theta^2 + 27*theta + 5) f
        mid = [34 * th3[k] + 51 * th2[k] + 27 * th1[k] + 5 * f[k] for k in range(N)]
        term2 = [Fraction(0)] + mid[: N - 1]
        # y^2 * (theta + 1)^3 f = y^2 * (th3 + 3*th2 + 3*th1 + f)
        top = [th3[k] + 3 * th2[k] + 3 * th1[k] + f[k] for k in range(N)]
        term3 = [Fraction(0), Fraction(0)] + top[: N - 2]
        return [term1[k] - term2[k] + term3[k] for k in range(N)]

    chk(apply_L(alphas) == [Fraction(0)] * N, "L * A(y) == 0")

    # Compositional inverse Q(y(q)) = q and canonical coordinate theta log Q = 1/(A*sqrt(Delta))
    Q_y = [Fraction(0)] * N
    Q_y[1] = Fraction(1)
    for k in range(2, N):
        # [q^k] Q_y(y(q)) = 0
        sub_q = s_compose(Q_y, yq, k + 1)
        Q_y[k] = -sub_q[k]
    chk(s_compose(Q_y, yq, N) == [Fraction(0), Fraction(1)] + [Fraction(0)] * (N - 2), "Q(y(q)) == q")
    U_y = Q_y[1:] + [Fraction(0)]
    chk(U_y[0] == 1, "U(y) = Q(y)/y in 1 + y Z[[y]]")

    # Verify theta log Q(y) = 1 + theta(U)/U satisfies (theta log Q)^2 * A(y)^2 * (1 - 34y + y^2) == 1
    Delta_y = [Fraction(1), Fraction(-34), Fraction(1)] + [Fraction(0)] * (N - 3)
    dlog_Q = qdlog(U_y, N - 1)
    dlog_Q[0] += 1
    lhs_can = s_mul(s_mul(s_pow(dlog_Q, 2, N - 1), s_pow(alphas, 2, N - 1), N - 1), Delta_y, N - 1)
    chk(lhs_can[: N - 2] == [Fraction(1)] + [Fraction(0)] * (N - 3), "lem:canonical-coordinate mod y^14")

    # 4. Exact weight-4 forms f_2, f_3, f_4, f_6 Fourier expansions & Sturm bound
    sh_f2, f2_ser = eta_quotient({2: 4, 4: 4}, N)
    chk(sh_f2 == 24, "f2 q-shift = 1")
    f2q = [Fraction(0)] + f2_ser[: N - 1]
    chk([f2q[i] for i in (1, 3, 5, 7, 9)] == [1, -4, -2, 24, -11], "f2 Fourier coefficients")

    _, f3_a = eta_quotient({1: 3, 3: 4, 9: 1}, N)
    _, f3_b = eta_quotient({3: 1, 9: 4, 27: 3}, N)
    # eta1^3 eta3^4 eta9 -> q^{(3+12+9)/24} = q^1; eta3 eta9^4 eta27^3 -> q^{(3+36+81)/24} = q^5!
    f3q = [Fraction(0)] * N
    for k in range(N - 1):
        f3q[k + 1] += f3_a[k]
    for k in range(N - 5):
        f3q[k + 5] -= 27 * f3_b[k]
    chk([f3q[i] for i in (1, 2, 4, 5, 7)] == [1, -3, 1, -15, -25], "f3 Fourier coefficients")

    sh4a, f4_a = eta_quotient({4: 10, 8: -2}, N)  # (40-16)/24 = 1
    sh4b, f4_b = eta_quotient({8: 10, 4: -2}, N)  # (80-8)/24 = 3
    chk(sh4a == 24 and sh4b == 72, "f4 q-shifts 1 and 3")
    f4q = [Fraction(0)] * N
    for k in range(N - 1):
        f4q[k + 1] += f4_a[k]
    for k in range(N - 3):
        f4q[k + 3] -= 8 * f4_b[k]
    chk([f4q[i] for i in (1, 3, 5, 7, 9)] == [1, -8, -10, -16, 37], "f4 Fourier coefficients")

    _, f6_1 = eta_quotient({12: 8, 18: 4, 36: -4}, N)  # (96+72-144)/24 = 1
    _, f6_2 = eta_quotient({12: 4, 18: 8, 6: -4}, N)   # (48+144-24)/24 = 7
    _, f6_3 = eta_quotient({6: 8, 36: 4, 18: -4}, N)   # (48+144-72)/24 = 5
    _, f6_4 = eta_quotient({6: 4, 36: 8, 12: -4}, N)   # (24+288-48)/24 = 11
    f6q = [Fraction(0)] * N
    for k in range(N - 1):
        f6q[k + 1] += f6_1[k]
    for k in range(N - 7):
        f6q[k + 7] -= 9 * f6_2[k]
    for k in range(N - 5):
        f6q[k + 5] += f6_3[k]
    for k in range(N - 11):
        f6q[k + 11] -= 9 * f6_4[k]
    chk([f6q[i] for i in (1, 5, 7, 11, 13)] == [1, 1, -9, -17, -44], "f6 Fourier coefficients")

    # 5. DIRECT Rodriguez-Villegas supercongruence H_p(1/d) == a_p(f_d) (mod p^3) for d in {2,3,4,6}!
    forms = {2: f2q, 3: f3q, 4: f4q, 6: f6q}
    for p_prime in (5, 7, 11, 13):
        mod3 = p_prime ** 3
        # Check Wolstenholme sum_{k=1}^{p-1} k^{-2} == 0 (mod p)
        wolst = sum((Fraction(1, k * k) for k in range(1, p_prime)), Fraction(0))
        chk(wolst.numerator % p_prime == 0 and wolst.denominator % p_prime != 0, f"Wolstenholme mod p={p_prime}")
        for d_param, fq in forms.items():
            a = Fraction(1, d_param)
            hp = sum((pochhammer(a, k) ** 2 * pochhammer(1 - a, k) ** 2 / (math.factorial(k) ** 4) for k in range(p_prime)), Fraction(0))
            ap = fq[p_prime]
            chk(ap.denominator == 1, "integer Fourier coeff")
            diff = hp - ap
            chk(diff.denominator % p_prime != 0 and diff.numerator % mod3 == 0, f"RV supercongruence d={d_param}, p={p_prime} mod {mod3}")

    # Sturm index B_2(6) == 2
    idx_6 = 6 * (1 + Fraction(1, 2)) * (1 + Fraction(1, 3))
    chk(idx_6 == 12 and (2 * idx_6) // 12 == 2, "Sturm bound B_2(6) = 2")

    digest_payload = f"f6_13={f6q[13]}|Q10={Q_y[10]}|checks={CHECKS}"
    cert_sha = hashlib.sha256(digest_payload.encode("ascii")).hexdigest()
    print(f"VERIFICATION: PASS | CHECKS: {CHECKS}/{CHECKS} | CERT_SHA256: {cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
