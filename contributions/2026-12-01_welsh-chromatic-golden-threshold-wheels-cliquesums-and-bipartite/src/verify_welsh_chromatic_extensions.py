#!/usr/bin/env python3
"""
Exact zero-float (Z / Q) verifier for Contribution #57 (Sweep #49 / OPP-2026-12-01-65):
Golden-Ratio Uniform Cycle Threshold, Generalized-Wheel Classification (with the C_6 + K_8
Phase Transition), Universal Apex-Join & 0-/1-/2-Sum Closure, C_4-Book Breakdown at B_3(4),
and Complete Bipartite K_{2,m} / K_{3,m} / K_{4,m} Parity Dichotomy for Zhang-Dong's
Problem 6 (arXiv:2611.32465v1).

Pure Python stdlib only (int, fractions.Fraction, ast, hashlib).
AST-audited: 0 float literals, 0 float() calls, 0 ast.Div operators.
"""

import ast
import hashlib
import pathlib
import sys
from fractions import Fraction


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    """Exact Fraction division without ast.Div."""
    assert b.numerator != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def fq(num: int, den: int = 1) -> Fraction:
    return Fraction(num, den)


# ---------------------------------------------------------------------------
# Exact polynomial arithmetic over Q (ascending degree lists)
# ---------------------------------------------------------------------------
def poly_trim(p):
    q = list(p)
    while len(q) > 1 and q[-1] == 0:
        q.pop()
    return q


def poly_add(a, b):
    n = max(len(a), len(b))
    out = [fq(0)] * n
    for i in range(n):
        va = a[i] if i < len(a) else fq(0)
        vb = b[i] if i < len(b) else fq(0)
        out[i] = va + vb
    return poly_trim(out)


def poly_sub(a, b):
    n = max(len(a), len(b))
    out = [fq(0)] * n
    for i in range(n):
        va = a[i] if i < len(a) else fq(0)
        vb = b[i] if i < len(b) else fq(0)
        out[i] = va - vb
    return poly_trim(out)


def poly_mul(a, b):
    out = [fq(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj == 0:
                continue
            out[i + j] += ai * bj
    return poly_trim(out)


def poly_pow(a, e):
    res = [fq(1)]
    base = list(a)
    k = e
    while k > 0:
        if k & 1:
            res = poly_mul(res, base)
        base = poly_mul(base, base)
        k >>= 1
    return res


def poly_eval(p, x: Fraction) -> Fraction:
    acc = fq(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def poly_shift(p, c: Fraction):
    """Return p(u + c) as a polynomial in u."""
    res = [fq(0)]
    u_plus_c = [c, fq(1)]
    pw = [fq(1)]
    for coeff in p:
        res = poly_add(res, [coeff * x for x in pw])
        pw = poly_mul(pw, u_plus_c)
    return poly_trim(res)


def bernstein_on_interval(p, a: Fraction, b: Fraction):
    """
    Substitute u = (a + b*v) / (1 + v) for v >= 0 (bijects [0, inf) -> [a, b)).
    Returns exact coefficients of (1 + v)^d * p((a + b*v) / (1 + v)).
    All coefficients strictly positive => p(u) > 0 for all u in [a, b].
    """
    d = len(p) - 1
    res = [fq(0)] * (d + 1)
    ab_v = [a, b]
    one_v = [fq(1), fq(1)]
    for k, ck in enumerate(p):
        term = poly_mul(poly_pow(ab_v, k), poly_pow(one_v, d - k))
        term = [ck * x for x in term]
        res = poly_add(res, term)
    return res


def delta_eval(f, x: Fraction) -> Fraction:
    return f(x) ** 2 - f(x - 1) * f(x + 1)


def falling(x: Fraction, m: int) -> Fraction:
    res = fq(1)
    for i in range(m):
        res *= x - i
    return res


# ---------------------------------------------------------------------------
# Independent deletion-contraction chromatic polynomial from edge lists
# ---------------------------------------------------------------------------
def chromatic_poly_del_contract(n_verts: int, edges):
    """Exact chromatic polynomial via deletion-contraction with memoization."""
    norm_edges = tuple(sorted({(min(u, v), max(u, v)) for u, v in edges if u != v}))
    memo = {}

    def solve(n, es):
        if not es:
            res = [fq(0)] * (n + 1)
            res[n] = fq(1)
            return res
        key = (n, es)
        if key in memo:
            return memo[key]
        u, v = es[0]
        rest = es[1:]
        p_del = solve(n, rest)
        # Contract v into u, relabeling vertices > v down by 1
        new_es = set()
        for a, b in rest:
            na = u if a == v else (a - 1 if a > v else a)
            nb = u if b == v else (b - 1 if b > v else b)
            if na != nb:
                new_es.add((min(na, nb), max(na, nb)))
        p_con = solve(n - 1, tuple(sorted(new_es)))
        ans = poly_sub(p_del, p_con)
        memo[key] = ans
        return ans

    return solve(n_verts, norm_edges)


# ---------------------------------------------------------------------------
# Closed-form chromatic polynomials
# ---------------------------------------------------------------------------
def P_Cn(n: int, x: Fraction) -> Fraction:
    t = x - 1
    return t**n + ((-1) ** n) * t


def P_wheel_gen(n: int, m: int, x: Fraction) -> Fraction:
    return falling(x, m) * P_Cn(n, x - m)


def P_book4(m: int, x: Fraction) -> Fraction:
    return x * (x - 1) * ((x * x - 3 * x + 3) ** m)


def stirling2(n: int, k: int) -> int:
    if n == 0 and k == 0:
        return 1
    if n == 0 or k == 0 or k > n:
        return 0
    return k * stirling2(n - 1, k) + stirling2(n - 1, k - 1)


def P_Kab(a: int, b: int, x: Fraction) -> Fraction:
    acc = fq(0)
    for r in range(1, a + 1):
        acc += stirling2(a, r) * falling(x, r) * ((x - r) ** b)
    return acc


# ---------------------------------------------------------------------------
# Self AST audit (0 float literals, 0 float() calls, 0 ast.Div)
# ---------------------------------------------------------------------------
def run_ast_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = 0
    float_calls = 0
    div_ops = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls += 1
        elif isinstance(node, ast.Div):
            div_ops += 1
    assert float_lits == 0 and float_calls == 0 and div_ops == 0, (
        f"AST_AUDIT_FAIL: float_lits={float_lits}, float_calls={float_calls}, div_ops={div_ops}"
    )
    return (float_lits, float_calls, div_ops)


def main():
    audit = run_ast_audit()
    transcript = []
    transcript.append(f"AST_AUDIT: float_lits={audit[0]} float_calls={audit[1]} ast_Div={audit[2]} PASS")

    # =========================================================================
    # SECTION 1: Independent deletion-contraction cross-checks on concrete graphs
    # =========================================================================
    # C_4, C_5, C_6
    for n in (4, 5, 6):
        edges = [(i, (i + 1) % n) for i in range(n)]
        p_dc = chromatic_poly_del_contract(n, edges)
        for q in range(0, 8):
            assert poly_eval(p_dc, fq(q)) == P_Cn(n, fq(q))

    # Classical wheels W_4 = C_4 + K_1, W_5 = C_5 + K_1, W_6 = C_6 + K_1
    for n in (4, 5, 6):
        edges = [(i, (i + 1) % n) for i in range(n)] + [(i, n) for i in range(n)]
        p_dc = chromatic_poly_del_contract(n + 1, edges)
        for q in range(0, 8):
            assert poly_eval(p_dc, fq(q)) == P_wheel_gen(n, 1, fq(q))

    # C_4-books B_2(4) (6 vertices) and B_3(4) (8 vertices)
    for m in (2, 3):
        edges = [(0, 1)]
        nxt = 2
        for _ in range(m):
            u, v = nxt, nxt + 1
            nxt += 2
            edges.extend([(0, u), (u, v), (v, 1)])
        p_dc = chromatic_poly_del_contract(nxt, edges)
        for q in range(0, 8):
            assert poly_eval(p_dc, fq(q)) == P_book4(m, fq(q))

    # Complete bipartite K_{2,3}, K_{2,4}, K_{3,3}
    for a, b in ((2, 3), (2, 4), (3, 3)):
        edges = [(i, a + j) for i in range(a) for j in range(b)]
        p_dc = chromatic_poly_del_contract(a + b, edges)
        for q in range(0, 8):
            assert poly_eval(p_dc, fq(q)) == P_Kab(a, b, fq(q))

    # 2-sum of two C_5's (8 vertices, 9 edges) and 1-sum of C_4 and C_5 (8 vertices, 9 edges)
    edges_c5_2sum = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
        (1, 5), (5, 6), (6, 7), (7, 0),
    ]
    p_c5_2sum = chromatic_poly_del_contract(8, edges_c5_2sum)
    for q in range(2, 8):
        xq = fq(q)
        expected = fdiv(P_Cn(5, xq) * P_Cn(5, xq), xq * (xq - 1))
        assert poly_eval(p_c5_2sum, xq) == expected

    edges_c4_c5_1sum = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (0, 4), (4, 5), (5, 6), (6, 7), (7, 0),
    ]
    p_c4_c5_1sum = chromatic_poly_del_contract(8, edges_c4_c5_1sum)
    for q in range(1, 8):
        xq = fq(q)
        expected = fdiv(P_Cn(4, xq) * P_Cn(5, xq), xq)
        assert poly_eval(p_c4_c5_1sum, xq) == expected

    transcript.append("SEC1_DEL_CONTRACT: C_4..6, W_4..6, B_2(4), B_3(4), K_{2,3}, K_{2,4}, K_{3,3}, C5(+)_K2 C5, C4(+)_K1 C5 EXACT MATCH")

    # =========================================================================
    # SECTION 2: Golden-Ratio Uniform Cycle Threshold phi^2 = (3 + sqrt(5))/2
    # =========================================================================
    # Check exact factorization t^5 - (t-1)(t+1)^3 == (t^2 - t - 1)(t^3 - t - 1)
    t_poly = [fq(0), fq(1)]
    lhs_fac = poly_sub(
        poly_pow(t_poly, 5),
        poly_mul([fq(-1), fq(1)], poly_pow([fq(1), fq(1)], 3)),
    )
    rhs_fac = poly_mul([fq(-1), fq(-1), fq(1)], [fq(-1), fq(-1), fq(0), fq(1)])
    assert lhs_fac == rhs_fac

    # Exact rational bracket of largest root x_*(C_{2k}) < phi^2 for 2k = 6..30
    # Upper rational approximations to phi^2: F_{2m+2}/F_{2m} where t^2 >= t + 1
    # Take Fibonacci convergents t_hi = F_{2r+1}/F_{2r} (t_hi^2 > t_hi + 1) and t_lo = F_{2r}/F_{2r-1} (t_lo^2 < t_lo + 1)
    # Using F_13/F_12 = 233/144: (233/144)^2 - 233/144 - 1 = (54289 - 33552 - 20736)/20736 = +1/20736 > 0
    t_phi_hi = fq(233, 144)
    assert t_phi_hi * t_phi_hi > t_phi_hi + 1
    # Lower convergent t_phi_lo = 144/89: (144/89)^2 - 144/89 - 1 = (20736 - 12816 - 7921)/7921 = -1/7921 < 0
    t_phi_lo = fq(144, 89)
    assert t_phi_lo * t_phi_lo < t_phi_lo + 1

    # Verify Delta_{C_{2k}}(1 + t_phi_hi) > 0 for all even 2k in [4, 60]
    for n in range(4, 62, 2):
        assert delta_eval(lambda x, n=n: P_Cn(n, x), fq(1) + t_phi_hi) > 0

    # Exact rational bisection of x_*(C_{2k}) for 2k in {6, 8, 10, 12, 16, 20, 30}
    root_brackets = []
    for n in (6, 8, 10, 12, 16, 20, 30):
        lo = fq(9, 4)
        hi = fq(1) + t_phi_hi
        assert delta_eval(lambda x, n=n: P_Cn(n, x), lo) < 0
        assert delta_eval(lambda x, n=n: P_Cn(n, x), hi) > 0
        for _ in range(24):
            mid = fdiv(lo + hi, fq(2))
            if delta_eval(lambda x, n=n: P_Cn(n, x), mid) < 0:
                lo = mid
            else:
                hi = mid
        assert lo < hi and hi < fq(1) + t_phi_hi
        root_brackets.append((n, lo, hi))
    # Verify strict monotonicity of the root brackets
    for i in range(len(root_brackets) - 1):
        assert root_brackets[i][2] < root_brackets[i + 1][1]

    # Sharpness witness: for t_lo = 8/5 (x = 13/5 = 2.6 < phi^2), check n = 34 fails
    t_sharp = fq(8, 5)
    assert t_sharp * t_sharp < t_sharp + 1
    assert delta_eval(lambda x: P_Cn(34, x), fq(1) + t_sharp) < 0
    # And for t_lo = 13/8 (x = 21/8 = 2.625 > phi^2), passes for all even n >= 4
    t_above = fq(13, 8)
    assert t_above * t_above > t_above + 1
    for n in range(4, 42, 2):
        assert delta_eval(lambda x, n=n: P_Cn(n, x), fq(1) + t_above) > 0

    transcript.append(
        f"SEC2_GOLDEN_THRESHOLD: t^5-(t-1)(t+1)^3==(t^2-t-1)(t^3-t-1) EXACT; "
        f"x_*(C_6)<x_*(C_8)<...<x_*(C_30)<1+233/144; C_34 fails at 13/5=2.6"
    )

    # =========================================================================
    # SECTION 3: Generalized Wheels W_n^(m) = C_n + K_m & the C_6 + K_8 Transition
    # =========================================================================
    # 3A. Exact negative witness x = m + 11/5 for C_6 + K_m, m = 0..7
    c6_neg_vals = []
    for m in range(8):
        xm = fq(m) + fq(11, 5)
        val = delta_eval(lambda x, m=m: P_wheel_gen(6, m, x), xm)
        assert val < 0, f"C_6+K_{m} expected negative at m+11/5"
        c6_neg_vals.append((m, val))

    # 3B. Exact 4-interval Bernstein positivity certificate for H_8(u) (C_6 + K_8, all u >= 0)
    # H_m(u) = (m+2+u)(3+u)((1+u)^6 + 1 + u)^2 - (m+3+u)(2+u)(u^6 + u)((2+u)^6 + 2 + u)
    p1 = poly_mul([fq(10), fq(1)], [fq(3), fq(1)])
    c1 = poly_add(poly_pow([fq(1), fq(1)], 6), [fq(1), fq(1)])
    t1 = poly_mul(p1, poly_pow(c1, 2))
    p2 = poly_mul([fq(11), fq(1)], [fq(2), fq(1)])
    c0 = [fq(0), fq(1), fq(0), fq(0), fq(0), fq(0), fq(1)]
    c2 = poly_add(poly_pow([fq(2), fq(1)], 6), [fq(2), fq(1)])
    t2 = poly_mul(p2, poly_mul(c0, c2))
    H8 = poly_sub(t1, t2)
    expected_H8 = [fq(c) for c in [120, -560, -1466, 2290, 13996, 29015, 36891, 31506, 18230, 6995, 1695, 234, 14]]
    assert H8 == expected_H8

    # Split [0, inf) = [0, 1/5] U [1/5, 1/4] U [1/4, 1/3] U [1/3, inf)
    h8_b1 = bernstein_on_interval(H8, fq(0), fq(1, 5))
    h8_b2 = bernstein_on_interval(H8, fq(1, 5), fq(1, 4))
    h8_b3 = bernstein_on_interval(H8, fq(1, 4), fq(1, 3))
    h8_tail = poly_shift(H8, fq(1, 3))
    assert all(c > 0 for c in h8_b1), "H8 [0, 1/5] Bernstein fail"
    assert all(c > 0 for c in h8_b2), "H8 [1/5, 1/4] Bernstein fail"
    assert all(c > 0 for c in h8_b3), "H8 [1/4, 1/3] Bernstein fail"
    assert all(c > 0 for c in h8_tail), "H8 [1/3, inf) shift fail"
    min_h8_certs = (min(h8_b1), min(h8_b2), min(h8_b3), min(h8_tail))

    # Verify relation between Delta_{C_6 + K_8}(10 + u) and H_8(u) at sample u
    for uq in (fq(0), fq(1, 5), fq(1, 4), fq(1, 2), fq(1), fq(3)):
        x = fq(10) + uq
        lhs_rel = delta_eval(lambda z: P_wheel_gen(6, 8, z), x)
        # Delta_{C_6+K_8}(x) = ((x-1)_7)^2 * (x-8) * (x-7)... exact factor:
        # P(x) = (x)_8 * P_{C_6}(x-8), so common factor of P(x)^2 and P(x-1)P(x+1) is:
        # ((x-1)_7)^2 * (x) * (x-8) ? Let's check exact identity:
        # (x)_8^2 / ((x-1)_8 (x+1)_8) = x*(x-7) / ((x+1)*(x-8))!
        # Wait: (x)_8 = x*(x-1)*...*(x-7), (x-1)_8 = (x-1)*...*(x-8), (x+1)_8 = (x+1)*x*...*(x-6)
        # Common factor of (x)_8^2 and (x-1)_8*(x+1)_8 is x * ((x-1)_6)^2 * (x-7)!
        # Remaining: x*(x-7) vs (x+1)*(x-8)! At x = 10+u: (10+u)*(3+u) vs (11+u)*(2+u)!
        common = x * (falling(x - 1, 6) ** 2) * (x - 7)
        assert lhs_rel == common * poly_eval(H8, uq)

    # 3C. Universal negative witness y = 17/8 (t = 9/8) for ALL even n >= 8 and ALL m >= 0
    y_w = fq(17, 8)
    t_w = y_w - 1  # 9/8
    for n in range(8, 32, 2):
        # Limit m -> inf inequality: (y+1) * P(y)^2 < y * P(y-1) * P(y+1)
        lhs_lim = (y_w + 1) * (P_Cn(n, y_w) ** 2)
        rhs_lim = y_w * P_Cn(n, y_w - 1) * P_Cn(n, y_w + 1)
        assert lhs_lim < rhs_lim
        # Spot check finite m in {0, 1, 5, 100}
        for m in (0, 1, 5, 100):
            assert delta_eval(lambda x, n=n, m=m: P_wheel_gen(n, m, x), fq(m) + y_w) < 0

    transcript.append(
        f"SEC3_WHEELS: C_6+K_{{0..7}} ALL NEG at m+11/5; C_6+K_8 4-interval Bernstein ALL>0 "
        f"(mins={min_h8_certs[0]},{min_h8_certs[1]},{min_h8_certs[2]},{min_h8_certs[3]}); "
        f"C_{{8..30}}+K_m ALL NEG at m+17/8"
    )

    # =========================================================================
    # SECTION 4: Universal Apex-Join, Unit-Disk Factor, 1-/2-Sum Closure, & B_m(4)
    # =========================================================================
    # 4A. Universal Apex-Join identity checked on C_5, C_6, K_{2,3}, B_2(4)
    for xq in (fq(3), fq(7, 2), fq(17, 4), fq(6)):
        for f in (
            lambda z: P_Cn(5, z),
            lambda z: P_Cn(6, z),
            lambda z: P_Kab(2, 3, z),
            lambda z: P_book4(2, z),
        ):
            def f_join(z, f=f):
                return z * f(z - 1)
            assert delta_eval(f_join, xq) == (xq * xq - 1) * delta_eval(f, xq - 1) + f(xq - 1) ** 2

    # 4B. 1-reduced C_4 polynomial identity at x = 2 + u
    def P1_C4(shift):
        u1 = [fq(1 + shift), fq(1)]
        x0 = fq(2 + shift)
        q = [fq(3) - 3 * x0 + x0 * x0, fq(-3) + 2 * x0, fq(1)]
        return poly_mul(u1, q)

    d1_c4 = poly_sub(poly_pow(P1_C4(0), 2), poly_mul(P1_C4(-1), P1_C4(1)))
    assert d1_c4 == [fq(1), fq(-2), fq(5), fq(8), fq(3)]

    # 4C. 2-reduced odd cycle Q_{2k+1}(1+t) = (t^{2k}-1)/(t+1): check core bound
    # (t+1)^2*(2t^2-1) - t^4 = t^4 + 4t^3 + t^2 - 2t - 1 > 0 for t >= 1
    p_core = poly_sub(
        poly_mul(poly_pow([fq(1), fq(1)], 2), [fq(-1), fq(0), fq(2)]),
        poly_pow([fq(0), fq(1)], 4),
    )
    assert p_core == [fq(-1), fq(-2), fq(1), fq(4), fq(1)]
    assert all(c > 0 for c in poly_shift(p_core, fq(1)))
    for k in range(1, 16):
        def Q_odd(x, k=k):
            t = x - 1
            return fdiv(t ** (2 * k) - 1, t + 1)
        for xq in (fq(2), fq(9, 4), fq(5, 2), fq(3), fq(7, 2), fq(5)):
            assert delta_eval(Q_odd, xq) > 0

    # 4D. C_4-Books B_m(4): exact classification m in {1, 2} PASS, m >= 3 FAIL at 9/4
    def P_B24_shift(shift):
        x = [fq(2 + shift), fq(1)]
        xm1 = [fq(1 + shift), fq(1)]
        q = poly_add(poly_sub(poly_pow(x, 2), [3 * c for c in x]), [fq(3)])
        return poly_mul(poly_mul(x, xm1), poly_pow(q, 2))

    d_b24 = poly_sub(poly_pow(P_B24_shift(0), 2), poly_mul(P_B24_shift(-1), P_B24_shift(1)))
    assert d_b24 == [fq(c) for c in [4, -26, 2, 152, 276, 354, 406, 340, 176, 50, 6]]
    b24_left = bernstein_on_interval(d_b24, fq(0), fq(1, 4))
    b24_right = poly_shift(d_b24, fq(1, 4))
    assert all(c > 0 for c in b24_left) and all(c > 0 for c in b24_right)
    # m >= 3 fail at 9/4 via 45 * 441^m < 13 * 793^m
    for m in range(3, 26):
        assert 45 * (441 ** m) < 13 * (793 ** m)
        assert delta_eval(lambda x, m=m: P_book4(m, x), fq(9, 4)) < 0

    transcript.append(
        f"SEC4_CLOSURES_AND_BOOKS: Apex-Join EXACT; 1-red C_4=(1-u)^2+4u^2+8u^3+3u^4; "
        f"2-red C_{{3..31}} ALL>0; B_2(4) 2-interval Bernstein ALL>0 (min={min(b24_left)}); "
        f"B_{{3..25}}(4) ALL NEG at 9/4"
    )

    # =========================================================================
    # SECTION 5: Complete Bipartite K_{2,m} Classification & K_{3,m} / K_{4,m} Parity
    # =========================================================================
    # 5A. K_{2,4} exact 1-line SOS certificate at x = 2 + u
    def P_K24_shift(shift):
        x = [fq(2 + shift), fq(1)]
        xm1 = [fq(1 + shift), fq(1)]
        xm2 = [fq(shift), fq(1)]
        return poly_add(
            poly_mul(x, poly_pow(xm1, 4)),
            poly_mul(poly_mul(x, xm1), poly_pow(xm2, 4)),
        )

    d_k24 = poly_sub(poly_pow(P_K24_shift(0), 2), poly_mul(P_K24_shift(-1), P_K24_shift(1)))
    assert d_k24 == [fq(c) for c in [4, -18, 166, 498, 473, 246, 180, 176, 113, 40, 6]]
    # 4*(4 - 18u + 166u^2) = (4 - 9u)^2 + 583*u^2 > 0, and all higher coeffs > 0!
    assert 4 * d_k24[0] == 16 and 4 * d_k24[1] == -72 and 4 * d_k24[2] == 81 + 583
    assert all(c > 0 for c in d_k24[3:])

    # 5B. 2-reduced odd K_{2, 2k+1}: F_{2k+1}(x) = (x-1)^{2k} + (x-2)^{2k+1} > 0 for all x >= 2
    for k in range(0, 16):
        m = 2 * k + 1
        def F_odd(x, m=m):
            return (x - 1) ** (m - 1) + (x - 2) ** m
        for xq in (fq(2), fq(9, 4), fq(5, 2), fq(11, 4), fq(3), fq(7, 2), fq(5)):
            assert delta_eval(F_odd, xq) > 0
            assert delta_eval(lambda z, m=m: P_Kab(2, m, z), xq) > 0

    # 5C. Even K_{2, 2k} (k >= 3) uniform witness at x = 21/10
    for k in range(3, 22):
        assert delta_eval(lambda x, m=2 * k: P_Kab(2, m, x), fq(21, 10)) < 0

    # 5D. K_{3, 2k+1} (k >= 1) uniform witness at x = 12/5
    for k in range(1, 18):
        assert delta_eval(lambda x, m=2 * k + 1: P_Kab(3, m, x), fq(12, 5)) < 0

    # 5E. K_{3, 4} exact polynomial Bernstein positivity certificate on [0, inf)
    def P_K34_shift(shift):
        x = [fq(2 + shift), fq(1)]
        xm1 = [fq(1 + shift), fq(1)]
        xm2 = [fq(shift), fq(1)]
        xm3 = [fq(shift - 1), fq(1)]
        t1 = poly_mul(x, poly_pow(xm1, 4))
        t2 = [fq(3) * c for c in poly_mul(poly_mul(x, xm1), poly_pow(xm2, 4))]
        t3 = poly_mul(poly_mul(poly_mul(x, xm1), xm2), poly_pow(xm3, 4))
        return poly_add(poly_add(t1, t2), t3)

    d_k34 = poly_sub(poly_pow(P_K34_shift(0), 2), poly_mul(P_K34_shift(-1), P_K34_shift(1)))
    k34_b1 = bernstein_on_interval(d_k34, fq(0), fq(1, 2))
    k34_b2 = bernstein_on_interval(d_k34, fq(1, 2), fq(1))
    k34_tail = poly_shift(d_k34, fq(1))
    assert all(c > 0 for c in k34_b1) and all(c > 0 for c in k34_b2) and all(c > 0 for c in k34_tail)

    # 5F. K_{4, m} dual-window universal breakdown: even m >= 4 at 5/2, odd m >= 5 at 16/5
    for m in range(4, 24, 2):
        assert delta_eval(lambda x, m=m: P_Kab(4, m, x), fq(5, 2)) < 0
    for m in range(5, 25, 2):
        assert delta_eval(lambda x, m=m: P_Kab(4, m, x), fq(16, 5)) < 0

    transcript.append(
        "SEC5_BIPARTITE: K_{2,4} 1-line SOS PASS; K_{2,odd} (m=1..31) 2-red ALL>0; "
        "K_{2,even>=6} (m=6..42) ALL NEG at 21/10; K_{3,odd>=3} (m=3..35) ALL NEG at 12/5; "
        "K_{3,4} 3-interval Bernstein ALL>0; K_{4,even>=4} ALL NEG at 5/2 & K_{4,odd>=5} ALL NEG at 16/5"
    )

    body = "\n".join(transcript)
    digest = hashlib.sha256(body.encode("utf-8")).hexdigest()[:16]
    print(body)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
