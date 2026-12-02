#!/usr/bin/env python3
"""
Zero-float exact-Q verifier for Wave M / Sweep #209 (arXiv:2611.40999, Han & Xiong):
  "Universal Plancherel Hook-Length Resolvent, Exact Finite-Sum Inverse-Square Bridge,
   Catalan-Free Half-Integer Resolvent, Alternating Hook-Parity Order-3 Recurrence &
   Exact O(n^{-1}) Oscillation"

Pure Python stdlib (int, fractions.Fraction, ast, hashlib). Zero floats, zero external deps.
"""

import ast
import hashlib
import math
import pathlib
from fractions import Fraction


def audit_zero_float(src_path: pathlib.Path) -> tuple[int, int, int]:
    tree = ast.parse(src_path.read_text(encoding="utf-8"))
    float_lits = 0
    float_calls = 0
    banned_imports = 0
    banned = {"numpy", "scipy", "mpmath", "sympy", "decimal", "cmath"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned:
                    banned_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned:
                banned_imports += 1
    assert (float_lits, float_calls, banned_imports) == (0, 0, 0), (
        float_lits,
        float_calls,
        banned_imports,
    )
    return float_lits, float_calls, banned_imports


def catalan(k: int) -> int:
    return math.comb(2 * k, k) // (k + 1)


def lambda_okada(r: int) -> Fraction:
    # Lambda_r = (2r)! (2r+1)! / (r! (r+1)!^2) for r >= 0 (with Lambda_0 = 1)
    return Fraction(
        math.factorial(2 * r) * math.factorial(2 * r + 1),
        math.factorial(r) * (math.factorial(r + 1) ** 2),
    )


def gen_partitions(n: int, max_p: int | None = None):
    if max_p is None:
        max_p = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, max_p), 0, -1):
        for rest in gen_partitions(n - p, p):
            yield (p,) + rest


def hook_lengths(lam: tuple[int, ...]) -> list[int]:
    if not lam:
        return []
    m = lam[0]
    conj = [sum(1 for r in lam if r >= c) for c in range(1, m + 1)]
    hs = []
    for i, r in enumerate(lam):
        for j in range(r):
            hs.append((r - j) + (conj[j] - i) - 1)
    return hs


def f_lambda(lam: tuple[int, ...]) -> int:
    n = sum(lam)
    prod = 1
    for h in hook_lengths(lam):
        prod *= h
    return math.factorial(n) // prod


def F_exact(n: int) -> Fraction:
    s = Fraction(0)
    for m in range(1, n + 1):
        s += Fraction(
            ((-1) ** (m - 1)) * math.comb(n, m) * catalan(m - 1) * catalan(m),
            math.factorial(m),
        )
    return s


def W_exact(n: int) -> Fraction:
    s = Fraction(0)
    for m in range(1, n + 1):
        s += Fraction(
            ((-1) ** (m - 1)) * math.comb(n, m) * (m + 1) * catalan(m - 1) * catalan(m),
            2 * m * math.factorial(m),
        )
    return s


def R_z_formula(n: int, z: Fraction) -> Fraction:
    s = Fraction(0)
    for m in range(1, n + 1):
        denom = Fraction(1)
        for j in range(1, m + 1):
            denom *= Fraction(j * j) - z
        s += ((-1) ** (m - 1)) * math.comb(n, m) * lambda_okada(m - 1) / denom
    return s


def R_quarter_exact(n: int) -> Fraction:
    s = Fraction(0)
    for m in range(1, n + 1):
        s += Fraction(
            ((-1) ** (m - 1)) * math.comb(n, m) * 4 * (16 ** (m - 1)),
            math.factorial(m) * m * (4 * m * m - 1),
        )
    return s


def Delta_exact(n: int) -> Fraction:
    s = Fraction(0)
    for m in range(1, n + 1):
        s += Fraction(
            ((-1) ** (m - 1)) * math.comb(n, m) * (4 ** (m - 1)) * catalan(m - 1),
            math.factorial(m),
        )
    return s


def complete_homog_inv_sq(m: int, r: int) -> Fraction:
    # h_r(1^{-2}, 2^{-2}, ..., m^{-2}) via exact DP
    dp = [Fraction(0)] * (r + 1)
    dp[0] = Fraction(1)
    for j in range(1, m + 1):
        inv_j2 = Fraction(1, j * j)
        for k in range(1, r + 1):
            dp[k] += dp[k - 1] * inv_j2
    return dp[r]


def check_1_universal_resolvent_and_negative_even_powers() -> str:
    # Verify R_n(z) and E[sum h^{-2r-2}] against direct Plancherel partition averages for n = 1..9!
    z_samples = [Fraction(0), Fraction(1, 4), Fraction(-1), Fraction(1, 2), Fraction(3, 5)]
    for n in range(1, 10):
        parts = list(gen_partitions(n))
        nfact = math.factorial(n)
        weights = [(f_lambda(p) ** 2, hook_lengths(p)) for p in parts]
        assert sum(w for w, _ in weights) == nfact

        for z in z_samples:
            direct = Fraction(0)
            for w, hs in weights:
                direct += Fraction(w, nfact) * sum(Fraction(1, h * h - z) for h in hs)
            form = R_z_formula(n, z)
            assert direct == form, (n, z, direct, form)
            if z == Fraction(1, 4):
                assert form == R_quarter_exact(n), (n, form, R_quarter_exact(n))

        # Verify negative even hook powers r = 0, 1, 2, 3 (h^{-2}, h^{-4}, h^{-6}, h^{-8})
        for r in range(4):
            direct = Fraction(0)
            for w, hs in weights:
                direct += Fraction(w, nfact) * sum(Fraction(1, h ** (2 * r + 2)) for h in hs)
            form = Fraction(0)
            for m in range(1, n + 1):
                coeff = Fraction(
                    ((-1) ** (m - 1)) * math.comb(n, m) * (m + 1) * catalan(m - 1) * catalan(m),
                    2 * m * math.factorial(m),
                )
                form += coeff * complete_homog_inv_sq(m, r)
            assert direct == form, (n, r, direct, form)

        # Verify Delta_n against direct Plancherel average of sum (-1)^{h-1}
        direct_d = Fraction(0)
        for w, hs in weights:
            direct_d += Fraction(w, nfact) * sum((-1) ** (h - 1) for h in hs)
        assert direct_d == Delta_exact(n), (n, direct_d, Delta_exact(n))

    msg = (
        "CHECK 1 PASS: Universal resolvent R_n(z) (z in {0, 1/4, -1, 1/2, 3/5}), "
        "all negative even hook-power sums E[sum h^{-2r-2}] (r=0..3), Catalan-free R_n(1/4), "
        "and alternating parity Delta_n verified exactly against all partitions for n=1..9."
    )
    print(msg)
    return msg


def check_2_inverse_square_bridge_and_recurrences() -> str:
    # Verify W_n = (1/2)*F_n + (1/2)*sum_{k=1}^n F_k/k and 2n(W_n - W_{n-1}) = (n+1)F_n - n F_{n-1} for n=1..35
    F = [Fraction(0)] + [F_exact(n) for n in range(1, 36)]
    W = [Fraction(0)] + [W_exact(n) for n in range(1, 36)]
    for n in range(1, 36):
        rhs = Fraction(1, 2) * F[n] + Fraction(1, 2) * sum(F[k] / k for k in range(1, n + 1))
        assert W[n] == rhs, (n, W[n], rhs)
        assert 2 * n * (W[n] - W[n - 1]) == (n + 1) * F[n] - n * F[n - 1]

    # Verify exact 5th-order inhomogeneous recurrence for W_n (n = 0..30)
    # Coeffs: -(n+1)(n+2)(n+3)(n+4), +(5n^4+44n^3+121n^2+94n-24), -(10n^4+92n^3+255n^2+131n-228),
    # +(10n^4+112n^3+437n^2+668n+288), -(5n^4+74n^3+418n^2+1081n+1093), +(n+5)^4, RHS = 1
    for n in range(0, 31):
        w0 = -(n + 1) * (n + 2) * (n + 3) * (n + 4)
        w1 = 5 * n**4 + 44 * n**3 + 121 * n**2 + 94 * n - 24
        w2 = -(10 * n**4 + 92 * n**3 + 255 * n**2 + 131 * n - 228)
        w3 = 10 * n**4 + 112 * n**3 + 437 * n**2 + 668 * n + 288
        w4 = -(5 * n**4 + 74 * n**3 + 418 * n**2 + 1081 * n + 1093)
        w5 = (n + 5) ** 4
        assert w0 + w1 + w2 + w3 + w4 + w5 == 0
        lhs = (
            w0 * W[n]
            + w1 * W[n + 1]
            + w2 * W[n + 2]
            + w3 * W[n + 3]
            + w4 * W[n + 4]
            + w5 * W[n + 5]
        )
        assert lhs == Fraction(1), (n, lhs)

    # Verify exact 4th-order inhomogeneous recurrence for R_n(1/4) (n = 0..31)
    R = [Fraction(0)] + [R_quarter_exact(n) for n in range(1, 36)]
    for n in range(0, 32):
        s0 = 2 * (n + 1) * (n + 2) * (n + 3)
        s1 = -(8 * n**3 + 29 * n**2 - 7 * n - 66)
        s2 = 12 * n**3 + 47 * n**2 + 8 * n - 75
        s3 = -(8 * n**3 + 55 * n**2 + 141 * n + 147)
        s4 = ((n + 4) ** 2) * (2 * n + 9)
        assert s0 + s1 + s2 + s3 + s4 == 0
        lhs = s0 * R[n] + s1 * R[n + 1] + s2 * R[n + 2] + s3 * R[n + 3] + s4 * R[n + 4]
        assert lhs == Fraction(4), (n, lhs)

    # Verify exact partial-fraction identity 4/(m(4m^2-1)) = 4/(2m-1) + 4/(2m+1) - 4/m for m=1..50
    for m in range(1, 51):
        assert Fraction(4, m * (4 * m * m - 1)) == Fraction(4, 2 * m - 1) + Fraction(
            4, 2 * m + 1
        ) - Fraction(4, m)

    msg = (
        "CHECK 2 PASS: Exact bridge W_n=(F_n+sum F_k/k)/2 (n=1..35), 5th-order recurrence for W_n "
        "(RHS=1, coeff-sum=0), 4th-order recurrence for R_n(1/4) (RHS=4, coeff-sum=0), and "
        "exact partial-fraction decomposition verified over Q."
    )
    print(msg)
    return msg


def check_3_delta_monomial_zeilberger_and_algebraic_series() -> str:
    # Verify exact 1-term monomial Zeilberger telescoping certificate for Delta_n:
    # sum_{i=0}^3 q_i(n) T_Delta(n+i, m) = G_Delta(n, m+1) - G_Delta(n, m),
    # with G_Delta(n, m) = -(m^3 / (n+3)) * T_Delta(n+3, m)!
    def T_D(n: int, m: int) -> Fraction:
        if m < 1 or m > n:
            return Fraction(0)
        return Fraction(
            ((-1) ** (m - 1)) * math.comb(n, m) * (4 ** (m - 1)) * catalan(m - 1),
            math.factorial(m),
        )

    def G_D(n: int, m: int) -> Fraction:
        if m < 1 or m > n + 3:
            return Fraction(0)
        return -Fraction(m**3, n + 3) * T_D(n + 3, m)

    for n in range(0, 26):
        q0 = -(n + 1) * (n + 2)
        q1 = 3 * n * n - 4 * n - 20
        q2 = -(3 * n * n - n - 5)
        q3 = (n + 3) * (n + 3)
        assert q0 + q1 + q2 + q3 == -8
        for m in range(1, n + 4):
            lhs = q0 * T_D(n, m) + q1 * T_D(n + 1, m) + q2 * T_D(n + 2, m) + q3 * T_D(n + 3, m)
            rhs = G_D(n, m + 1) - G_D(n, m)
            assert lhs == rhs, (n, m, lhs, rhs)
        # Boundary telescoping check: G_D(n, n+4) - G_D(n, 1) = 0 - (-1) = +1!
        assert G_D(n, 1) == Fraction(-1)
        assert G_D(n, n + 4) == Fraction(0)

    # Verify exact recurrence on Delta_n for n = 0..32
    D = [Fraction(0)] + [Delta_exact(n) for n in range(1, 36)]
    for n in range(0, 33):
        q0 = -(n + 1) * (n + 2)
        q1 = 3 * n * n - 4 * n - 20
        q2 = -(3 * n * n - n - 5)
        q3 = (n + 3) * (n + 3)
        assert q0 * D[n] + q1 * D[n + 1] + q2 * D[n + 2] + q3 * D[n + 3] == Fraction(1)

    # Verify exact zero-log algebraic formal solution S_Delta(n) = n^{1/2} + (17/128) n^{-1/2}
    # + (159/32768) n^{-3/2} - (13831/4194304) n^{-5/2} + ...
    def gen_binom(theta: Fraction, j: int) -> Fraction:
        res = Fraction(1)
        for r in range(j):
            res *= (theta - r) / (r + 1)
        return res

    qs_poly = [(-1, -3, -2), (3, -4, -20), (-3, 1, 5), (1, 6, 9)]

    def L_on_power(theta: Fraction, max_k: int) -> dict[int, Fraction]:
        out: dict[int, Fraction] = {}
        for m in range(0, max_k + 3):
            s = Fraction(0)
            for i, (A, B, C) in enumerate(qs_poly):
                s += A * gen_binom(theta, m) * (i**m)
                if m >= 1:
                    s += B * gen_binom(theta, m - 1) * (i ** (m - 1))
                if m >= 2:
                    s += C * gen_binom(theta, m - 2) * (i ** (m - 2))
            out[2 - m] = s
        return out

    # Indicial polynomial: c_0(theta) = 16*theta - 8 = 0 => unique root theta = 1/2!
    p0 = L_on_power(Fraction(1, 2), 4)
    assert p0[2] == 0 and p0[1] == 0 and p0[0] == 0
    assert p0[-1] == Fraction(17, 8)
    p1 = L_on_power(Fraction(-1, 2), 3)
    p2 = L_on_power(Fraction(-3, 2), 2)
    p3 = L_on_power(Fraction(-5, 2), 1)
    assert p1[0] == Fraction(-16) and p2[0] == Fraction(-32) and p3[0] == Fraction(-48)
    a1 = -p0[-1] / p1[0]
    a2 = -(p0[-2] + a1 * p1[-1]) / p2[0]
    a3 = -(p0[-3] + a1 * p1[-2] + a2 * p2[-1]) / p3[0]
    assert a1 == Fraction(17, 128)
    assert a2 == Fraction(159, 32768)
    assert a3 == Fraction(-13831, 4194304)

    # Verify exact binomial identity sum_{h=1}^m 2 h^2 C(2m, m-h) = m * 2^{2m-1} for m = 1..30
    for m in range(1, 31):
        lhs = sum(2 * h * h * math.comb(2 * m, m - h) for h in range(1, m + 1))
        assert lhs == m * (2 ** (2 * m - 1))

    msg = (
        "CHECK 3 PASS: Monomial Zeilberger certificate G_Delta(n,m)=-m^3/(n+3)*T_Delta(n+3,m) "
        "verified for n=0..25, exact order-3 recurrence (n=0..32), zero-log algebraic series "
        "(a1=17/128, a2=159/32768, a3=-13831/4194304), and binomial parity identity (m=1..30)."
    )
    print(msg)
    return msg


def check_4_beta_plancherel_exact_monotonicity_and_durfee() -> str:
    # Exact rational verification of finite-n strict monotonicity of E[d(lambda^(beta))]
    # across beta in {0, 1, 2, 3, 4, 6, 8, 12} for n = 3..11 (and exact Durfee bound d(lam) <= 2 D(lam))!
    betas = [0, 1, 2, 3, 4, 6, 8, 12]
    for n in range(3, 12):
        parts = list(gen_partitions(n))
        data = [(f_lambda(p), len(set(p)), p) for p in parts]
        # Verify exact Durfee bound d(lam) <= 2 D(lam) for every partition
        for _, d, p in data:
            D_sq = sum(1 for i, r in enumerate(p) if r >= i + 1)
            assert d <= 2 * D_sq
        vals = []
        for b in betas:
            num = sum((f**b) * d for f, d, _ in data)
            den = sum(f**b for f, _, _ in data)
            vals.append(Fraction(num, den))
        # Strict monotonicity across all tested integer betas for n >= 3!
        for i in range(len(vals) - 1):
            assert vals[i] < vals[i + 1], (n, betas[i], betas[i + 1], vals[i], vals[i + 1])
        # Also verify exact beta=1 Gelfand identity E[d(lambda^(1))] = n * a_{n-1} / a_n!
        # Involution counts a_n: a_0 = 1, a_1 = 1, a_k = a_{k-1} + (k-1)*a_{k-2}
        inv = [1, 1]
        for k in range(2, n + 1):
            inv.append(inv[-1] + (k - 1) * inv[-2])
        assert vals[1] == Fraction(n * inv[n - 1], inv[n]), (n, vals[1])
        # Also verify exact beta=2 Plancherel value equals F_exact(n)!
        assert vals[2] == F_exact(n), (n, vals[2], F_exact(n))

    msg = (
        "CHECK 4 PASS: Exact rational beta-Plancherel monotonicity E[d(lambda^(beta))] strictly "
        "increasing across beta in {0,1,2,3,4,6,8,12} for all n=3..11, Gelfand involution identity, "
        "Plancherel F_n match, and exact Durfee bound d(lam)<=2D(lam) verified on all partitions."
    )
    print(msg)
    return msg


def main() -> None:
    src = pathlib.Path(__file__).resolve()
    audit = audit_zero_float(src)
    print(f"AST ZERO-FLOAT AUDIT: {audit[0]}/{audit[1]}/{audit[2]} (CLEAN)")
    lines = [
        check_1_universal_resolvent_and_negative_even_powers(),
        check_2_inverse_square_bridge_and_recurrences(),
        check_3_delta_monomial_zeilberger_and_algebraic_series(),
        check_4_beta_plancherel_exact_monotonicity_and_durfee(),
    ]
    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()[:16]
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
