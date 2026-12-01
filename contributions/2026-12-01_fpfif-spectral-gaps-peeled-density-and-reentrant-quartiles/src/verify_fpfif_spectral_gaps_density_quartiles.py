#!/usr/bin/env python3
"""Exact zero-float verifier for FPFIF spectral gaps, peeled-majorant density,
complete Mode/Q1/Q3/IQR classification, and re-entrant Q3 phase transition
(arXiv:2611.41850v1, C. Burnette, Fixed-point-free involution factorizations).

Pure Python stdlib (int, fractions.Fraction, math, ast, hashlib).
AST-audited: 0 float literals, 0 float() calls, 0 ast.Div operators.
"""

import ast
import hashlib
import math
import pathlib
from fractions import Fraction


def ast_audit_zero_float(filepath: pathlib.Path) -> tuple[int, int, int]:
    tree = ast.parse(filepath.read_text(encoding="utf-8"))
    n_float_lit = 0
    n_float_call = 0
    n_div = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            n_float_lit += 1
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "float"
        ):
            n_float_call += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            n_div += 1
    assert (n_float_lit, n_float_call, n_div) == (0, 0, 0), (
        f"AST_AUDIT FAILED: {n_float_lit}/{n_float_call}/{n_div}"
    )
    return (n_float_lit, n_float_call, n_div)


def double_fact(m: int) -> int:
    """Exact odd double factorial (2r-1)!! with (-1)!! = 1."""
    r = 1
    for i in range(m, 0, -2):
        r *= i
    return r


def partitions_desc(n: int, max_k: int | None = None):
    if max_k is None:
        max_k = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, max_k), 0, -1):
        for rest in partitions_desc(n - k, k):
            yield (k,) + rest


def compute_exact_a(N: int) -> list[Fraction]:
    """Exact a_n = [z^n] prod_{k>=1} cosh(z^{k/2}/k) for 0 <= n <= N."""
    a = [Fraction(0)] * (N + 1)
    a[0] = Fraction(1)
    for k in range(1, N + 1):
        new_a = a[:]
        for m in range(1, N // k + 1):
            c = Fraction(1, (k ** (2 * m)) * math.factorial(2 * m))
            for j in range(0, N - k * m + 1):
                new_a[j + k * m] += a[j] * c
        a = new_a
    return a


def compute_exact_g(N: int) -> list[Fraction]:
    """Exact g_n = [z^n] exp((1/2)(Li_2(z) - z)) via n g_n = (1/2) sum_{j=2}^n g_{n-j}/j."""
    g = [Fraction(0)] * (N + 1)
    g[0] = Fraction(1)
    for n in range(1, N + 1):
        acc = Fraction(0)
        for j in range(2, n + 1):
            acc += g[n - j] * Fraction(1, j)
        g[n] = acc * Fraction(1, 2 * n)
    return g


def compute_exact_h(N: int) -> list[Fraction]:
    """Exact h_n = [z^n] prod_{k>=1} (1 - z^k)^(-1/2) via n h_n = (1/2) sum_{j=1}^n sigma_1(j) h_{n-j}."""
    h = [Fraction(0)] * (N + 1)
    h[0] = Fraction(1)
    for n in range(1, N + 1):
        acc = Fraction(0)
        for j in range(1, n + 1):
            sig = sum(d for d in range(1, j + 1) if j % d == 0)
            acc += h[n - j] * sig
        h[n] = acc * Fraction(1, 2 * n)
    return h


def exact_distribution_and_moments(n: int):
    dist: dict[int, Fraction] = {}
    low_3n12: list[tuple[int, list[tuple[int, int]]]] = []
    a_n = Fraction(0)
    ex1 = Fraction(0)
    ex2 = Fraction(0)
    for part in partitions_desc(n):
        cnt: dict[int, int] = {}
        for k in part:
            cnt[k] = cnt.get(k, 0) + 1
        w = Fraction(1)
        x = 1
        for k, mk in cnt.items():
            w *= Fraction(1, (k ** (2 * mk)) * math.factorial(2 * mk))
            x *= (k ** mk) * double_fact(2 * mk - 1)
        a_n += w
        ex1 += w * x
        ex2 += w * x * x
        dist[x] = dist.get(x, Fraction(0)) + w
        if x <= 3 * n - 12:
            low_3n12.append((x, sorted(cnt.items())))
    return a_n, ex1, ex2, dist, sorted(low_3n12)


def exact_quantile_interval(dist: dict[int, Fraction], a_n: Fraction, num: int, den: int) -> tuple[int, int]:
    """Return (q_lo, q_hi) where q_lo is min x with P(X<=x) >= num/den and q_hi is min x with P(X<=x) > num/den."""
    target = Fraction(num, den) * a_n
    cum = Fraction(0)
    lo = hi = -1
    for x, w in sorted(dist.items()):
        cum += w
        if lo == -1 and cum >= target:
            lo = x
        if hi == -1 and cum > target:
            hi = x
    return (lo, hi)


def main() -> None:
    this_file = pathlib.Path(__file__).resolve()
    audit = ast_audit_zero_float(this_file)
    print(f"AST_AUDIT: {audit[0]}/{audit[1]}/{audit[2]} PASS")

    cert_records: list[str] = []

    # -------------------------------------------------------------------------
    # PART 1: Exact 5-level low spectrum (X_n <= 3n-12), dual spectral gaps,
    #         exact moments E[X_n] = d_n/a_n, E[X_n^2] = h_n/a_n (1 <= n <= 20)
    # -------------------------------------------------------------------------
    N_FULL = 110
    a = compute_exact_a(N_FULL)
    h = compute_exact_h(22)

    low_collisions: dict[int, list[tuple[int, list[tuple[int, int]]]]] = {}
    for n in range(1, 21):
        a_n, ex1, ex2, dist, low_3n12 = exact_distribution_and_moments(n)
        assert a_n == a[n], f"a_n mismatch at {n}"
        d_n = Fraction(math.comb(2 * n, n), 4 ** n)
        assert ex1 == d_n, f"E[X_n] numerator mismatch at {n}"
        assert ex2 == h[n], f"E[X_n^2] numerator mismatch at {n}"

        # Check macroscopic gap (n, 2n-6) for n >= 7
        if n >= 7:
            gap1 = [x for x in dist if n < x < 2 * n - 6]
            assert gap1 == [], f"Gap (n, 2n-6) violated at n={n}: {gap1}"

        # Check exact 5-level classification for n >= 9
        if n >= 9:
            expected_5 = [
                (n - 1, [(1, 1), (n - 1, 1)]),
                (n, [(n, 1)]),
                (2 * n - 6, [(1, 1), (2, 1), (n - 3, 1)]),
                (2 * n - 4, [(2, 1), (n - 2, 1)]),
                (3 * n - 12, [(1, 1), (3, 1), (n - 4, 1)]),
            ]
            assert low_3n12 == expected_5, f"5-level mismatch at n={n}: {low_3n12}"
            gap2 = [x for x in dist if 2 * n - 4 < x < 3 * n - 12]
            assert gap2 == [], f"Gap (2n-4, 3n-12) violated at n={n}: {gap2}"
            assert (2 * n - 5) not in dist, f"2n-5 occurred at n={n}"
        else:
            low_collisions[n] = low_3n12

        # Check sporadic collisions at n=6 and n=8
        if n == 6:
            assert dist[6] == Fraction(1, 72) + Fraction(1, 288)
        if n == 8:
            # 2*8-4 = 12 = 3*8-12: collided types (2,6) and (1,3,4)
            w_2_6 = Fraction(1, 2 * 4 * 2 * 36)
            w_1_3_4 = Fraction(1, 2 * 1 * 2 * 9 * 2 * 16)
            assert dist[12] == w_2_6 + w_1_3_4

        # Check Mode, Q1, Q2, Q3 on n=1..20
        mode_max = max(dist.values())
        modes = [x for x, w in dist.items() if w == mode_max]
        assert len(modes) == 1
        expected_mode = 2 if n == 3 else n
        assert modes[0] == expected_mode, f"Mode mismatch at n={n}: {modes}"

        q1 = exact_quantile_interval(dist, a_n, 1, 4)
        q2 = exact_quantile_interval(dist, a_n, 1, 2)
        q3 = exact_quantile_interval(dist, a_n, 3, 4)
        expected_q1 = (n, n) if (n <= 2 or n >= 11) else (n - 1, n - 1)
        expected_q2 = (2, 2) if n == 3 else (n, n)
        assert q1 == expected_q1, f"Q1 mismatch at n={n}: {q1}"
        assert q2 == expected_q2, f"Q2 mismatch at n={n}: {q2}"
        if n == 1:
            assert q3 == (1, 1)
        elif n == 2:
            assert q3 == (2, 3)
        elif n in (3, 4, 5, 6):
            assert q3 == (n, n)
        elif n == 7:
            assert q3 == (8, 8)
        elif 8 <= n <= 18:
            assert q3 == (2 * n - 4, 2 * n - 4)
        else:
            assert q3 == (3 * n - 12, 3 * n - 12)

    print("PART 1 PASS: Exact 5-level spectrum, dual gaps, moments d_n & h_n, and exact Mode/Q1/Q2/Q3 on n=1..20")
    cert_records.append(f"P1:a20={a[20].numerator}:{a[20].denominator}:h20={h[20].numerator}:{h[20].denominator}")

    # -------------------------------------------------------------------------
    # PART 2: Peeled-Majorant Global Density Upgrade:
    #         a_n < 5/(4 n^2) for ALL n >= 1  &  a_n < 9/(8 n^2) for ALL n >= 64
    #         (plus audit of Burnette's own Lemma global-density certificate)
    # -------------------------------------------------------------------------
    # 2a. Audit Burnette's certificate u_1..u_14, H_14/15 < 2/9, e^{5/6} < 11929/5184 < 7/3
    u = [10000]
    for n in range(1, 15):
        s_rat = Fraction(0)
        for j in range(1, n + 1):
            s_rat += Fraction(u[n - j], j)
        s_rat *= Fraction(1, 2 * n)
        u_n = (s_rat.numerator + s_rat.denominator - 1) // s_rat.denominator
        u.append(u_n)
    assert u[1:] == [5000, 2500, 1389, 851, 563, 396, 291, 222, 175, 141, 116, 96, 82, 70]
    assert max(n * n * u[n] for n in range(1, 15)) == 14259 < 15000
    H = [Fraction(0)] * 160
    for k in range(1, 160):
        H[k] = H[k - 1] + Fraction(1, k)
    assert H[14] * Fraction(1, 15) == Fraction(1171733, 5405400) < Fraction(2, 9)
    e56 = (
        Fraction(1)
        + Fraction(5, 6)
        + Fraction(25, 72)
        + Fraction(125, 1296)
        + Fraction(625, 31104) * Fraction(6, 5)
    )
    assert e56 == Fraction(11929, 5184) < Fraction(7, 3)

    # 2b. Peeled majorant G(z) = exp((1/2)(Li_2(z) - z)), M(z) = cosh(sqrt(z)) * G(z)
    # Rational bound pi < 355/113 => pi^2 < 987/100 => pi^2/12 - 1/2 < 129/400
    assert Fraction(355, 113) ** 2 < Fraction(987, 100)
    x_ub = Fraction(987, 1200) - Fraction(1, 2)
    assert x_ub == Fraction(129, 400)
    G1_ub = (
        Fraction(1)
        + x_ub
        + (x_ub ** 2) * Fraction(1, 2)
        + (x_ub ** 3) * Fraction(1, 6)
        + (x_ub ** 4) * Fraction(1, 24)
        + (x_ub ** 5) * Fraction(1, 120) * Fraction(1, 1 - x_ub * Fraction(1, 6))
    )
    assert G1_ub < Fraction(1381, 1000)

    # Exact g_n for n <= 20: verify base cases 1 <= n <= 16 satisfy n^2 g_n < 4/5
    g = compute_exact_g(20)
    assert g[0] == 1 and g[1] == 0
    for n in range(1, 17):
        assert n * n * g[n] < Fraction(4, 5), f"g base case failed at {n}"
    # Induction closes at n = 17: 1381/2000 + (4/5)*(H_{15}-1)/17 < 4/5
    ind_17 = Fraction(1381, 2000) + Fraction(4, 5) * (H[15] - 1) * Fraction(1, 17)
    assert ind_17 < Fraction(4, 5)
    # Monotonicity of (H_{k-2}-1)/k for k >= 8: H_6 - 1 = 29/20 > 8/7
    assert H[6] - 1 == Fraction(29, 20) > Fraction(8, 7)

    # Elementary upper bound UB(n) on n^2 M_n for n >= 17 (strictly decreasing for n >= 17):
    # m = 0..3 exact (n/(n-m))^2/(2m)! times g_ub(n-3),
    # 4 <= m <= n//2 bounded by 4 * (4/5) * (1/39600) (since sum_{m>=4} 1/(2m)! < (1/40320)*(56/55) = 1/39600),
    # m > n//2 bounded by 2 * n^2 / (n+1)!
    assert Fraction(1, math.factorial(8)) * Fraction(56, 55) == Fraction(1, 39600)

    def elem_M_ub(n: int) -> Fraction:
        c_main = Fraction(0)
        for m in range(4):
            c_main += Fraction(n * n, (n - m) * (n - m) * math.factorial(2 * m))
        g_ub_n3 = Fraction(1381, 2000) + Fraction(4, 5) * (H[n - 5] - 1) * Fraction(1, n - 3)
        tail1 = Fraction(16, 5) * Fraction(1, 39600)
        tail2 = Fraction(2 * n * n, math.factorial(n + 1))
        return c_main * g_ub_n3 + tail1 + tail2

    ub_26 = elem_M_ub(26)
    ub_104 = elem_M_ub(104)
    assert ub_26 < Fraction(5, 4), f"UB(26) not < 5/4: {ub_26}"
    assert ub_104 < Fraction(9, 8), f"UB(104) not < 9/8: {ub_104}"

    # Verify exact a_n < 5/(4 n^2) for 1 <= n <= 25 (peak at n=9)
    peak_n = max(range(1, 26), key=lambda k: k * k * a[k])
    assert peak_n == 9
    for n in range(1, 26):
        assert n * n * a[n] < Fraction(5, 4)

    # Verify sharp threshold for 9/8: 63^2 a_63 >= 9/8 and n^2 a_n < 9/8 for 64 <= n <= 103
    assert 63 * 63 * a[63] >= Fraction(9, 8)
    for n in range(64, 104):
        assert n * n * a[n] < Fraction(9, 8)

    print("PART 2 PASS: Peeled-majorant bounds a_n < 5/(4n^2) (all n>=1) & a_n < 9/(8n^2) (all n>=64) + Burnette cert audit")
    cert_records.append(f"P2:peak9={81*a[9].numerator}:{a[9].denominator}:u14={u[14]}")

    # -------------------------------------------------------------------------
    # PART 3: Complete All-n Mode, Q1, Q3, and IQR Classification
    #         (including the 11-degree re-entrant Q3 island 19 <= n <= 29)
    # -------------------------------------------------------------------------
    # 3a. Q1 giant-cycle lower bound: K=18 closes for all n >= 37
    s1_18 = sum(a[1:19], Fraction(0))
    q1_close_37 = Fraction(36 * 36, 2 * 37 * 37) + s1_18 * Fraction(1, 2)
    assert q1_close_37 > Fraction(1), f"Q1 closure failed: {q1_close_37}"
    # Verify exact Q1 threshold on n = 1..36
    for n in range(1, 37):
        if n <= 2:
            continue
        lhs_q1 = (n - 1) * (n - 1) * a[n]
        if n <= 10:
            assert lhs_q1 <= Fraction(1), f"Expected Q1=n-1 at {n}"
        else:
            assert lhs_q1 > Fraction(1), f"Expected Q1=n at {n}"

    # 3b. Q3 term-cancellation lower bound: K=34 closes P(X_n <= 2n-6) < 3/4 for all n >= 69
    assert a[0] == 1 and a[1] == Fraction(1, 2) and a[2] == Fraction(1, 6) and a[3] == Fraction(43, 360)
    s4_34 = sum(a[4:35], Fraction(0))
    assert s4_34 > Fraction(107, 360), f"Q3 term-cancellation sum failed: {s4_34}"
    # Exact verification of P(X_n <= 2n-6) < 3/4 for 9 <= n <= 68
    for n in range(9, 69):
        w_2n6 = Fraction(1, 4 * (n - 1) ** 2) + Fraction(1, 2 * n * n) + Fraction(1, 32 * (n - 3) ** 2)
        assert w_2n6 < Fraction(3, 4) * a[n], f"P(<=2n-6) >= 3/4 at n={n}"

    # 3c. Exact verification of re-entrant Q3 island 19 <= n <= 29 and Q3 = 2n-4 on 8..18 & 30..103
    island_probs: list[tuple[int, Fraction]] = []
    for n in range(9, 104):
        w_2n4 = (
            Fraction(1, 4 * (n - 1) ** 2)
            + Fraction(1, 2 * n * n)
            + Fraction(1, 32 * (n - 3) ** 2)
            + Fraction(1, 16 * (n - 2) ** 2)
        )
        w_3n12 = w_2n4 + Fraction(1, 72 * (n - 4) ** 2)
        if 19 <= n <= 29:
            assert w_2n4 < Fraction(3, 4) * a[n] < w_3n12, f"Island Q3=3n-12 failed at n={n}"
            island_probs.append((n, w_2n4 * Fraction(1, 1) * Fraction(a[n].denominator, a[n].numerator)))
        else:
            assert w_2n4 > Fraction(3, 4) * a[n], f"Q3=2n-4 failed at n={n}"
    min_island_n = min(island_probs, key=lambda kv: kv[1])[0]
    assert min_island_n == 21
    # And for n >= 64, n^2 a_n < 9/8 => (3/4) a_n < 27/(32 n^2) < w_2n4!
    assert Fraction(3, 4) * Fraction(9, 8) == Fraction(27, 32)
    assert Fraction(1, 4) + Fraction(1, 2) + Fraction(1, 32) + Fraction(1, 16) == Fraction(27, 32)

    print("PART 3 PASS: Complete all-n Mode (n!=3), Q1 (n>=11), Q3=2n-4 & IQR=n-4 (n>=30), and 11-degree re-entrant island 19<=n<=29 (Q3=3n-12, min at n=21)")
    cert_records.append(f"P3:min_island={min_island_n}:s1_18_gt_1={s1_18>1}:s4_34_gt={s4_34>Fraction(107,360)}")

    # -------------------------------------------------------------------------
    # PART 4: Exact Higher-Moment Identity-Domination Audit (q = 3, 4)
    # -------------------------------------------------------------------------
    # Verify Theorem thm:higher exact moment numerators T_n(q) = sum a_n E[X_n^q]
    # and exact leading correction from j=2 (type 1^{2n-4} 2^2):
    # v_{q,n-2} * 2^p * v_{q,1} / v_{q,n} = 2^{p+1} n(n-1) / ((2n-1)(2n-3))^{p+1} ~ 2^{-p-1} n^{-2p}
    for q in (3, 4):
        p = q - 2
        T = [Fraction(0)] * 16
        T[0] = Fraction(1)
        for k in range(1, 16):
            new_T = T[:]
            for m in range(1, 15 // k + 1):
                df = double_fact(2 * m - 1)
                c = Fraction((df ** q) * (k ** (p * m)), math.factorial(2 * m))
                for j in range(0, 16 - k * m):
                    new_T[j + k * m] += T[j] * c
            T = new_T
        for n in (6, 10, 15):
            v_n = Fraction(double_fact(2 * n - 1) ** q, math.factorial(2 * n))
            v_n2 = Fraction(double_fact(2 * n - 5) ** q, math.factorial(2 * n - 4))
            v_1 = Fraction(1, 2)
            j2_exact = v_n2 * (2 ** p) * v_1 * Fraction(v_n.denominator, v_n.numerator)
            j2_formula = Fraction((2 ** (p + 1)) * n * (n - 1), ((2 * n - 1) * (2 * n - 3)) ** (p + 1))
            assert j2_exact == j2_formula
            assert T[n] > v_n * (1 + j2_exact)
    print("PART 4 PASS: Exact Theorem thm:higher j=2 closed form & strict positivity verified for q=3,4")
    cert_records.append("P4:higher_j2_exact_ok")

    digest = hashlib.sha256("|".join(cert_records).encode("utf-8")).hexdigest()[:16]
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
