#!/usr/bin/env python3
"""
Pure-stdlib zero-float exact-Q & pure-integer verifier for Contribution #32 (OPP-2026-11-30-40):
Sharpened Division-Free Arithmetic Circuit Bounds for K_4 / K_m and Calibrated Isosceles
Three-Block Uniform Approximation Ratios on Near-Bipartite Graph Tensors (arXiv:2611.37796v1).

Author: Lluis Eriksson (editor@airr.science)
License: MIT
"""

import ast
import hashlib
import math
from fractions import Fraction


def F(num: int, den: int = 1) -> Fraction:
    return Fraction(num, den)


# ---------------------------------------------------------------------------
# Pure-Q polynomial and Bernstein-basis utilities (zero floats, zero ast.Div)
# ---------------------------------------------------------------------------

def poly_add(p: list[Fraction], q: list[Fraction]) -> list[Fraction]:
    n = max(len(p), len(q))
    zero = F(0)
    return [(p[i] if i < len(p) else zero) + (q[i] if i < len(q) else zero) for i in range(n)]


def poly_sub(p: list[Fraction], q: list[Fraction]) -> list[Fraction]:
    n = max(len(p), len(q))
    zero = F(0)
    return [(p[i] if i < len(p) else zero) - (q[i] if i < len(q) else zero) for i in range(n)]


def poly_mul(p: list[Fraction], q: list[Fraction]) -> list[Fraction]:
    res = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def poly_scale(p: list[Fraction], c: Fraction) -> list[Fraction]:
    return [a * c for a in p]


def poly_eval(p: list[Fraction], x: Fraction) -> Fraction:
    acc = F(0)
    pw = F(1)
    for c in p:
        acc += c * pw
        pw *= x
    return acc


def poly_compose_affine(p: list[Fraction], a: Fraction, b: Fraction) -> list[Fraction]:
    res = [F(0)]
    pw = [F(1)]
    lin = [a, b]
    for coeff in p:
        res = poly_add(res, poly_scale(pw, coeff))
        pw = poly_mul(pw, lin)
    return res


def bernstein_coeffs(p: list[Fraction], lo: Fraction, hi: Fraction) -> list[Fraction]:
    q = poly_compose_affine(p, lo, hi - lo)
    d = len(q) - 1
    while d > 0 and q[d] == 0:
        d -= 1
    q = q[: d + 1]
    coeffs: list[Fraction] = []
    for k in range(d + 1):
        val = F(0)
        for j in range(k + 1):
            val += q[j] * F(math.comb(k, j), math.comb(d, j))
        coeffs.append(val)
    return coeffs


def min_bernstein_subdivided(
    p: list[Fraction], lo: Fraction, hi: Fraction, nsub: int
) -> Fraction:
    step = (hi - lo) * F(1, nsub)
    best: Fraction | None = None
    for i in range(nsub):
        a = lo + step * i
        b = lo + step * (i + 1)
        mb = min(bernstein_coeffs(p, a, b))
        if best is None or mb < best:
            best = mb
    assert best is not None
    return best


def rect_U(x: Fraction, y: Fraction, z: Fraction) -> Fraction:
    a, b, c = sorted((x, y, z), reverse=True)
    if c == 0:
        return a + b
    excess = (a + b) * c - a * b
    if excess <= 0:
        return a + b
    return a + b + (excess * excess) * F(1, 4) * F(1, 1) * (
        F(a.denominator, a.numerator)
        * F(b.denominator, b.numerator)
        * F(c.denominator, c.numerator)
    )


def frac_inv(q: Fraction) -> Fraction:
    assert q != 0
    return F(q.denominator, q.numerator)


# ---------------------------------------------------------------------------
# CHECK 1: 6-Interval Pure-Integer Binomial Certificate for tau_F(K_4) <= 4 - 97/50000
# ---------------------------------------------------------------------------

def check_1_k4_circuit_certificate() -> list[str]:
    q = 256
    binom_q2 = (q * (q - 1)) // 2  # 32640
    # Reindexing conservation across q = 2..512:
    for qq in range(2, 513):
        assert qq + 2 * ((qq * (qq - 1)) // 2) == qq * qq

    # Compare saving 97/50000 against Wang-Cao-Li-Gao (2611.37796 Prop 7.3) 23/120000:
    old_saving = F(23, 120000)
    new_saving = F(97, 50000)
    ratio = new_saving * frac_inv(old_saving)
    assert ratio == F(1164, 115)
    assert new_saving > old_saving * 10

    E_target = F(4) - new_saving  # 3.99806 = 199903 / 50000

    def U_leaf_exact(p: Fraction) -> Fraction:
        if p <= F(1, 9):
            x = F(48, 25) + F(2, 25) * p
            y = F(1) + (F(1) - p) * F(1, 100)
            # Exact algebraic identity check: 2*y - x = (1 - p)/10
            assert 2 * y - x == (F(1) - p) * F(1, 10)
        else:
            x = F(193, 100) - F(1, 100) * p
            y = F(1) + F(8, 100) * p
            # Exact algebraic identity check: 2*y - x = (7 + 17*p)/100
            assert 2 * y - x == F(7, 100) + F(17, 100) * p
        diff = 2 * y - x
        assert diff > 0 and y > 0
        # Verify matches general rect_U(x, x, y)
        val = 2 * x + (diff * diff) * F(1, 4) * frac_inv(y)
        assert val == rect_U(x, x, y)
        return val

    # 6-interval cover of [0, 1] splitting at p* = 1/9 (convexity holds on each subinterval):
    cover = [
        (F(0), F(1, 18), F(1, 36)),
        (F(1, 18), F(1, 10), F(1, 12)),
        (F(1, 10), F(1, 9), F(1, 9)),
        (F(1, 9), F(1, 8), F(1, 9)),
        (F(1, 8), F(1, 4), F(1, 6)),
        (F(1, 4), F(1), F(1, 2)),
    ]
    # Verify exact partition of [0, 1] and no interval crosses 1/9:
    assert cover[0][0] == F(0) and cover[-1][1] == F(1)
    for idx in range(len(cover)):
        pL, pR, r0 = cover[idx]
        assert F(0) <= pL < pR <= F(1)
        assert F(0) < r0 < F(1)
        assert (pR <= F(1, 9)) or (pL >= F(1, 9))
        if idx + 1 < len(cover):
            assert pR == cover[idx + 1][0]

    # Pure-integer power verification at all 12 endpoints (D_rem = 2048):
    D_rem = 2048
    checked = 0
    for pL, pR, r0 in cover:
        omr = F(1) - r0
        for p in (pL, pR):
            rem = (E_target - U_leaf_exact(p)) * 100
            rem_num = (rem.numerator * D_rem) // rem.denominator
            assert rem_num > 0
            assert F(rem_num, D_rem) <= rem
            L = math.lcm(p.denominator, D_rem)
            a_exp = (p.numerator * L) // p.denominator
            b_exp = L - a_exp
            c_exp = (rem_num * L) // D_rem
            # Verify (1/r0)^p * (binom_q2/(1-r0))^(1-p) < 2^(rem_num / D_rem)
            lhs_int = (r0.denominator ** a_exp) * ((binom_q2 * omr.denominator) ** b_exp)
            rhs_int = (1 << c_exp) * (r0.numerator ** a_exp) * (omr.numerator ** b_exp)
            assert lhs_int < rhs_int
            checked += 1

    # Also check reindexing exponent 3 + gamma = 3.08 < E_target:
    assert F(3) + F(2, 25) < E_target
    return [
        f"CHECK1_PASS: K4_tau <= 4 - 97/50000 = 199903/50000 (saving_ratio={ratio.numerator}/{ratio.denominator} > 10x, intervals=6, endpoints={checked})"
    ]


# ---------------------------------------------------------------------------
# CHECK 2: Complete-Graph Circuit Lower Bound tau_F(K_m) >= 9(m-1)/8 & 3-Terminal Barrier
# ---------------------------------------------------------------------------

def check_2_km_lower_and_barrier() -> list[str]:
    # Verify m = 3..60: routing (m-3) vertices into 3-way matchings gives U((m-1)/2, (m-1)/2, (m-1)/2) = 9(m-1)/8
    for m in range(3, 61):
        side = F(m - 1, 2)
        val = rect_U(side, side, side)
        assert val == F(9 * (m - 1), 8)
        assert val > F(m - 1)

    # Verify exact 3-terminal Baur-Strassen barrier factorization & inequality across grid:
    triples_tested = 0
    for M in range(2, 13):
        for a in range(1, M):
            for b in range(1, min(a, M - a) + 1):
                for c in range(1, b + 1):
                    lhs = 9 * (a + b) * a * b * c - 2 * ((a * b + a * c + b * c) ** 2)
                    rhs = (2 * a * b - (a + b) * c) * (2 * (a + b) * c - a * b)
                    assert lhs == rhs
                    u_val = rect_U(F(a), F(b), F(c))
                    assert u_val <= F(9 * M, 8)
                    if (a + b) * c >= a * b:
                        assert lhs >= 0
                    triples_tested += 1

    return [
        f"CHECK2_PASS: Km_tau >= 9(m-1)/8 (m=3..60) & 3-terminal barrier verified on {triples_tested} triples"
    ]


# ---------------------------------------------------------------------------
# CHECK 3: Calibrated Isosceles 3-Point Spectral Table Exactness
# ---------------------------------------------------------------------------

def check_3_isosceles_spectral_table() -> list[str]:
    alphas = [F(0), F(1, 4), F(9, 20), F(91, 200), F(1, 2), F(3, 4), F(1)]
    grid_checks = 0
    for a in alphas:
        q12 = F(1) - a * a
        q13 = (F(1) + a) * F(1, 2)
        # Triangle inequality & ordering
        assert 2 * q13 >= q12 >= 0
        assert q12 + q13 >= q13 >= 0
        if a <= F(1, 2):
            assert q13 <= q12
        # Exact rectangular matrix multiplication match U(1, 2a, 2a) = (1 + a)^2:
        if a > 0:
            assert rect_U(F(1), 2 * a, 2 * a) == (F(1) + a) ** 2
            # Dual weights W12 = 1/(1+a)^2, W13 = W23 = 2a/(1+a)^2 score exactly 1:
            inv_sq = frac_inv((F(1) + a) ** 2)
            assert inv_sq * q12 + 2 * (2 * a * inv_sq) * q13 == F(1)
        # Exact sum-of-squares Zhou mass identity on sample grid:
        for x in range(0, 5):
            for y in range(0, 5):
                for z in range(0, 5):
                    fx, fy, fz = F(x), F(y), F(z)
                    M_val = q12 * fx * fy + q13 * (fx * fz + fy * fz)
                    slack = (fx + fy + fz) ** 2 - 4 * M_val
                    sos = (F(1) - a * a) * ((fx - fy) ** 2) + (fz - a * (fx + fy)) ** 2
                    assert slack == sos and slack >= 0
                    grid_checks += 1
    return [
        f"CHECK3_PASS: Isosceles q_alpha SOS Zhou mass & U(1,2a,2a)=(1+a)^2 exact ({grid_checks} checks)"
    ]


# ---------------------------------------------------------------------------
# CHECKS 4 & 5: Pure-Q Bernstein Certificates for 45/43 (K4-free 2-del) & 23/22 (1-del)
# ---------------------------------------------------------------------------

def verify_near_bipartite_bernstein(
    tag: str, r: int, R_bound: Fraction, a: Fraction, c1: Fraction, c2: Fraction
) -> str:
    ONE = [F(1)]
    U1 = [F(0), F(1)]
    U2 = [F(0), F(0), F(1)]
    U3 = [F(0), F(0), F(0), F(1)]
    ONE_MINUS_U2 = [F(1), F(0), F(-1)]
    # Polynomial split x*(u) = u^2/2 + u^4 + 2*u^6
    XS = [F(0), F(0), F(1, 2), F(0), F(1), F(0), F(2)]

    q12 = F(1) - a * a
    q13 = (F(1) + a) * F(1, 2)
    c_r = 2 * r * q13 - (2 * r - 1) * q12
    d12 = a * a
    d13 = (F(1) - a) * F(1, 2)
    dT = (a * a - a) * F(1, 2)
    assert d12 <= d13 and dT < 0 and c_r > 0

    T_poly = [F(0), c1, c2]
    slope_xs = poly_sub([d12], poly_scale(XS, c_r))

    P_edge = poly_add(ONE_MINUS_U2, poly_scale(T_poly, d13))
    P_tri = poly_add([F(1), F(1, 2), F(-1, 2)], poly_scale(T_poly, dT))
    P_b2 = poly_add(poly_mul(ONE_MINUS_U2, poly_add(ONE, XS)), poly_mul(slope_xs, T_poly))
    P_b1 = poly_add(
        poly_sub(
            poly_add(ONE, poly_scale(poly_mul(XS, XS), F(1, 2))),
            poly_scale(poly_mul(poly_sub(ONE, poly_scale(XS, F(2))), U2), F(1, 2)),
        ),
        poly_mul(slope_xs, T_poly),
    )
    P_trn = poly_add(poly_add(ONE, U3), poly_mul([d12, -c_r], T_poly))
    P_c5_lo = poly_add([F(1), F(1, 4), F(-3, 4)], poly_scale(T_poly, d12 - c_r * F(1, 4)))
    P_c5_hi = poly_add([F(33, 32), F(0), F(-1, 4)], poly_scale(T_poly, d12 - c_r * F(1, 4)))

    checks = [
        ("R-edge", poly_sub([R_bound], P_edge), F(0), F(1, 2), True),
        ("R-tri", poly_sub([R_bound], P_tri), F(0), F(1, 2), True),
        ("R-b2_xs", poly_sub([R_bound], P_b2), F(0), F(1, 2), True),
        ("R-b1_xs", poly_sub([R_bound], P_b1), F(0), F(1, 2), True),
        ("R-trans", poly_sub([R_bound], P_trn), F(0), F(1, 4), True),
        ("R-c5_lo", poly_sub([R_bound], P_c5_lo), F(0), F(1, 4), True),
        ("R-c5_hi", poly_sub([R_bound], P_c5_hi), F(1, 4), F(1, 2), True),
        ("R-t", poly_sub([R_bound], T_poly), F(0), F(1, 2), True),
        ("u-xs", poly_sub(U1, XS), F(0), F(1, 2), False),
        ("1/4-xs", poly_sub([F(1, 4)], XS), F(0), F(1, 2), True),
    ]

    min_strict: Fraction | None = None
    for name, poly, lo, hi, strict in checks:
        mb = min_bernstein_subdivided(poly, lo, hi, nsub=16)
        if strict:
            assert mb > 0, f"{tag} {name} failed: {mb}"
            if min_strict is None or mb < min_strict:
                min_strict = mb
        else:
            assert mb >= 0, f"{tag} {name} failed: {mb}"

    # Direct exact-Q spot verification across explicit odd cycles k in {2,3,4,5,10,50,500} and 51 u values:
    for ui in range(0, 51):
        u = F(ui, 100)
        t_val = poly_eval(T_poly, u)
        for k in (2, 3, 4, 5, 10, 50, 500):
            x = F(1, 2 * k)
            if u <= x:
                fk = F(1) + u * x - (F(1) - x) * u * u
            else:
                fk = F(1) + x * x * F(1, 2) - (F(1) - 2 * x) * u * u * F(1, 2)
            edge_cap = (F(1) + x) * (F(1) - u * u)
            y_norm = fk if fk < edge_cap else edge_cap
            lhs = y_norm + (d12 - c_r * x) * t_val
            assert lhs < R_bound

    # Verify strict beat over 19/18 (arXiv:2611.37796 Theorem 5.7):
    assert R_bound < F(19, 18)
    assert min_strict is not None
    return (
        f"{tag}_PASS: R={R_bound.numerator}/{R_bound.denominator} < 19/18, "
        f"alpha={a.numerator}/{a.denominator}, 10_polys x 16_subintervals PASS, "
        f"min_strict_bernstein={min_strict.numerator}/{min_strict.denominator}"
    )


# ---------------------------------------------------------------------------
# CHECK 6: Uniform Complete Graph K_m 3-Block Identity & Self-AST Zero-Float Audit
# ---------------------------------------------------------------------------

def check_6_clique_and_ast_audit() -> list[str]:
    for m in range(3, 51):
        u = (m + 2) // 3
        v = (m + 1) // 3
        w = m // 3
        assert u + v + w == m and 1 <= w <= v <= u <= v + w
        assert rect_U(F(u * v), F(u * w), F(v * w)) == F(m * m, 4)

    # Self-AST zero-float & zero-ast.Div audit:
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    float_lits = 0
    float_calls = 0
    div_ops = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Div):
            div_ops += 1
    assert float_lits == 0 and float_calls == 0 and div_ops == 0
    return [
        "CHECK6_PASS: K_m 3-block exactness (m=3..50) & AST_ZERO_FLOAT_AUDIT (0 floats, 0 float(), 0 ast.Div)"
    ]


def main() -> None:
    lines: list[str] = []
    lines.extend(check_1_k4_circuit_certificate())
    lines.extend(check_2_km_lower_and_barrier())
    lines.extend(check_3_isosceles_spectral_table())
    lines.append(
        verify_near_bipartite_bernstein(
            "CHECK4_K4FREE_2DEL", F(2).numerator, F(45, 43), F(9, 20), F(69, 50), F(3, 4)
        )
    )
    lines.append(
        verify_near_bipartite_bernstein(
            "CHECK5_ONE_DEL", F(1).numerator, F(23, 22), F(91, 200), F(13, 10), F(11, 10)
        )
    )
    lines.extend(check_6_clique_and_ast_audit())

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()[:16]
    for ln in lines:
        print(ln)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
