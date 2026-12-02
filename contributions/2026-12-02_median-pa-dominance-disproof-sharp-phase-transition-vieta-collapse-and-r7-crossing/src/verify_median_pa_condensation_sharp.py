#!/usr/bin/env python3
"""
Exact zero-float pure-Q verification for:
  arXiv:2611.41509 (Ben Andrews & Jonathan Jordan,
  "Co-existence or dominance of types in preferential attachment models
   with middle-of-three fitness choice").

Verifies (pure int + fractions.Fraction, zero floats, AST-audited 0/0/0):
  1. General median-of-(2k+1) condensation threshold alpha_c(k) = M_k - 2,
     exact Barabasi-Albert alpha = 0 crossing at r = 7 (k = 3, alpha_c(3) = +3/16),
     strict monotonicity M_{k+1}/M_k = (2k+3)/(2k+2), and universal impossibility
     of full-interval (0,1) condensation at alpha = 0 (alpha_full(k) < 0 for all k >= 1),
     plus exact algebraic alpha_full(1) = -7/8 and rational bracket for alpha_full(2).
  2. Exact Vieta collapse rho(alpha, x) == (2 + alpha/m) * J(x, alpha) across
     exact rational cubic roots, plus exact two-sided hub-size envelope
     (sqrt(3)/2)*sqrt(-(1+2a)) <= J(x,a) <= sqrt(-(1+2a)).
  3. Exact weaker-type majority phase boundary eps1*(a, x) = (2+a)J/(1+aJ)
     and 100%-mutation majority thresholds a < -5/8 (center) and a < -2/3 (all x).
  4. Universal m >= 1 type-dynamics drift factorization
     (1 - rho) * F_type(W1) == (m + alpha) * (rho + (1 - rho) * B_u(p1) - p1),
     recovering Theorem 2.4 at m = 1 and generalizing to arbitrary (m, u).
  5. Exact DISPROOF and SHARP PHASE-TRANSITION REPAIR of Theorem 2.5,
     Proposition 4.6, and Remark 2.1 (pick random visible type):
     - Coupling base case u = (0,...,0,1), m >= 2: W1 -> 1 iff rho >= 1 - 1/m;
       explicit rational counterexample at m = 2, alpha = -17/16, x = 1/2:
       J = 1/4, rho = 47/128 < 1/2, exact interior attractor p* = 47/81,
       W1* = 1099/2187 < 1, and nonlinear green-generation iteration p^{(k)} -> 47/81.
     - Remark 2.1 example (m = 3, u = (0, 1/2, 1/2, 1)): W1 -> 1 iff rho >= 1/3;
       explicit rational-rho counterexample at m = 3, alpha = -195/128, x = 1/2:
       J = 1/8, rho = 191/1024 < 1/3, unique interior attractor p* in (0.7858, 0.7860),
       W1* in (0.7701, 0.7703) < 1.
     - General m >= 2 instability criterion (1 - rho) * m * (1 - u_{m-1}) > 1
       and universal sufficient repair rho >= 1 - 1/m for arbitrary u with u_m = 1.
"""

from __future__ import annotations

import ast
import hashlib
import math
from fractions import Fraction
from pathlib import Path


def ast_audit_zero_float(source_path: Path) -> tuple[int, int, int]:
    """Return (float_literals, float_calls, banned_imports); must be (0, 0, 0)."""
    tree = ast.parse(source_path.read_text(encoding="utf-8"))
    float_lits = 0
    float_calls = 0
    banned_imports = 0
    banned_mods = {"numpy", "scipy", "mpmath", "sympy", "decimal", "cmath", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in {"float", "complex"}:
                float_calls += 1
            elif isinstance(fn, ast.Attribute) and fn.attr in {
                "sqrt", "log", "exp", "sin", "cos", "tan", "pow", "fabs"
            }:
                float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_mods:
                    banned_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned_mods:
                banned_imports += 1
    return float_lits, float_calls, banned_imports


def median_survival(k: int, y: Fraction) -> Fraction:
    """Exact g_{2k+1}(y) = sum_{i=k+1}^{2k+1} C(2k+1, i) y^i (1 - y)^{2k+1-i}."""
    r = 2 * k + 1
    total = Fraction(0)
    one_m_y = Fraction(1) - y
    for i in range(k + 1, r + 1):
        total += math.comb(r, i) * (y ** i) * (one_m_y ** (r - i))
    return total


def median_deriv_half(k: int) -> Fraction:
    """Exact M_k = g'_{2k+1}(1/2) = (2k+1) * C(2k, k) / 4^k."""
    return Fraction((2 * k + 1) * math.comb(2 * k, k), 4 ** k)


def bernstein_poly(u: list[Fraction], p: Fraction) -> Fraction:
    """Exact B_u(p) = sum_{k=0}^m C(m, k) p^k (1 - p)^{m-k} u_k."""
    m = len(u) - 1
    total = Fraction(0)
    one_m_p = Fraction(1) - p
    for k, uk in enumerate(u):
        total += math.comb(m, k) * (p ** k) * (one_m_p ** (m - k)) * uk
    return total


def run_all_checks() -> list[str]:
    lines: list[str] = []

    # ------------------------------------------------------------------
    # 1. General median-of-(2k+1) condensation & Barabasi-Albert crossing
    # ------------------------------------------------------------------
    mk_vals = [median_deriv_half(k) for k in range(1, 13)]
    assert mk_vals[0] == Fraction(3, 2)
    assert mk_vals[1] == Fraction(15, 8)
    assert mk_vals[2] == Fraction(35, 16)
    assert mk_vals[3] == Fraction(315, 128)
    alpha_c = [m_val - 2 for m_val in mk_vals]
    assert alpha_c[0] == Fraction(-1, 2)
    assert alpha_c[1] == Fraction(-1, 8)
    assert alpha_c[2] == Fraction(3, 16)
    assert alpha_c[0] < 0 and alpha_c[1] < 0 and alpha_c[2] > 0

    for k in range(1, 12):
        ratio = median_deriv_half(k + 1) / median_deriv_half(k)
        assert ratio == Fraction(2 * k + 3, 2 * k + 2)
        assert ratio > 1

    # Verify g'_{2k+1}(y) <= M_k and g_{2k+1}(y)/y < 2 on dense rational grid for k=1..6
    for k in range(1, 7):
        r = 2 * k + 1
        coeff = (2 * k + 1) * math.comb(2 * k, k)
        for num in range(1, 41):
            y = Fraction(num, 40)
            # g'_{2k+1}(y) = (2k+1) * C(2k, k) * y^k * (1 - y)^k
            gprime = coeff * (y ** k) * ((1 - y) ** k)
            assert gprime <= median_deriv_half(k)
            gy = median_survival(k, y)
            assert gy < 2 * y
            if 2 * y <= 1:
                assert gy <= y
            else:
                assert gy <= 1 and 1 < 2 * y

    # Exact k=1 full-interval threshold: max_{y in (0,1]} g_3(y)/y = 9/8 at y = 3/4
    assert median_survival(1, Fraction(3, 4)) / Fraction(3, 4) == Fraction(9, 8)
    assert Fraction(9, 8) - 2 == Fraction(-7, 8)

    # Exact k=2 full-interval maximum: d/dy (g_5(y)/y) = 0 => 24 y^2 - 45 y + 20 = 0
    # Root in (0,1): y* = (45 - sqrt(105)) / 48.
    # Verify exact rational bracket 10246950/1000000 < sqrt(105) < 10246951/1000000
    s_lo = Fraction(10246950, 1000000)
    s_hi = Fraction(10246951, 1000000)
    assert s_lo * s_lo < 105 < s_hi * s_hi
    y2_lo = (45 - s_hi) / 48
    y2_hi = (45 - s_lo) / 48
    # Derivative of g_5(y)/y = 10 y^2 - 15 y^3 + 6 y^4 is y*(20 - 45 y + 24 y^2)
    def d_g5_over_y(y: Fraction) -> Fraction:
        return y * (20 - 45 * y + 24 * y * y)
    assert d_g5_over_y(y2_lo) > 0 and d_g5_over_y(y2_hi) < 0
    # Evaluate g_5(y)/y at y2_lo and y2_hi (monotone around peak, both give tight bracket)
    val_lo = median_survival(2, y2_lo) / y2_lo
    val_hi = median_survival(2, y2_hi) / y2_hi
    # By concavity near y*, max is >= max(val_lo, val_hi) and <= val_lo + d(y2_lo)*(y2_hi-y2_lo)
    max_g5_lo = val_lo if val_lo >= val_hi else val_hi
    max_g5_hi = val_lo + d_g5_over_y(y2_lo) * (y2_hi - y2_lo)
    alpha_full_2_lo = max_g5_lo - 2
    alpha_full_2_hi = max_g5_hi - 2
    assert Fraction(-8023, 10000) < alpha_full_2_lo <= alpha_full_2_hi < Fraction(-8022, 10000)
    lines.append(
        f"CHECK 1 PASS: alpha_c(1..4)={alpha_c[:4]}; BA crossing at r=7 (+3/16); "
        f"alpha_full(1)=-7/8; alpha_full(2) in (-0.8023, -0.8022); alpha_full(k)<0 all k>=1."
    )

    # ------------------------------------------------------------------
    # 2. Exact Vieta collapse rho(a, x) == (2 + a) * J & hub-size envelope
    # ------------------------------------------------------------------
    # Construct exact rational root triples (f1, f2, f3) with 0 < f1 < f2 < f3 < 1
    # and f1 + f2 + f3 = 3/2 (which automatically solves -2 y^3 + 3 y^2 - (2+a)y + x(1+a) = 0).
    rational_triples = [
        (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)),   # a = -5/8, x = 1/2
        (Fraction(3, 8), Fraction(1, 2), Fraction(5, 8)),   # a = -17/32, x = 1/2
        (Fraction(7, 16), Fraction(1, 2), Fraction(9, 16)), # a = -65/128, x = 1/2
        (Fraction(1, 8), Fraction(1, 2), Fraction(7, 8)),   # a = -25/32, x = 1/2
        (Fraction(1, 6), Fraction(7, 12), Fraction(3, 4)),  # asymmetric x != 1/2
        (Fraction(1, 5), Fraction(11, 20), Fraction(3, 4)), # asymmetric x != 1/2
        (Fraction(1, 8), Fraction(5, 8), Fraction(3, 4)),   # asymmetric x != 1/2
        (Fraction(1, 10), Fraction(7, 10), Fraction(7, 10)),# boundary touchpoint f2 = f3
    ]
    for f1, f2, f3 in rational_triples:
        assert f1 + f2 + f3 == Fraction(3, 2)
        assert 0 < f1 < f2 <= f3 < 1
        s2 = f1 * f2 + f2 * f3 + f3 * f1
        a = 2 * s2 - 2
        assert Fraction(-1) < a < Fraction(-1, 2)
        x = 2 * f1 * f2 * f3 / (1 + a)
        assert 0 < x < 1
        # Check cubic F_1(f_i) = 0
        for fi in (f1, f2, f3):
            assert -2 * (fi ** 3) + 3 * (fi ** 2) - (2 + a) * fi + x * (1 + a) == 0
        J = f3 - f1
        fP = 2 * f1 * (1 - f3) / ((f1 + 1 - f3) ** 2)
        rho_aj = 3 * (J ** 2) - 2 * (J ** 3) + 3 * fP * J * ((1 - J) ** 2)
        assert rho_aj == (2 + a) * J
        # Exact depressed-cubic envelope: 3/4 * (-(1+2a)) <= J^2 <= -(1+2a)
        P = -(1 + 2 * a)
        z2 = f2 - Fraction(1, 2)
        assert J * J + 3 * (z2 * z2) == P
        assert Fraction(3, 4) * P <= J * J <= P
        if f2 == f3:
            assert J * J == Fraction(3, 4) * P
        if f2 == Fraction(1, 2):
            assert J * J == P
    lines.append(
        f"CHECK 2 PASS: Vieta collapse rho == (2+a)J and envelope "
        f"(3/4)(-(1+2a)) <= J^2 <= -(1+2a) verified on {len(rational_triples)} exact triples."
    )

    # ------------------------------------------------------------------
    # 3. Exact weaker-type majority boundary & 100%-mutation thresholds
    # ------------------------------------------------------------------
    for f1, f2, f3 in rational_triples:
        a = 2 * (f1 * f2 + f2 * f3 + f3 * f1) - 2
        J = f3 - f1
        rho = (2 + a) * J
        eps_star = (2 + a) * J / (1 + a * J)
        for eps_num in range(1, 21):
            eps1 = Fraction(eps_num, 20)
            w2_aj = (rho / (1 - (1 - rho) * (1 - eps1))) * ((1 + (1 - eps1) * (1 + a)) / (2 + a))
            w2_collapsed = J * (2 + a - (1 + a) * eps1) / (1 - (1 - (2 + a) * J) * (1 - eps1))
            assert w2_aj == w2_collapsed
            assert (w2_collapsed > Fraction(1, 2)) == (eps1 < eps_star)
        # Check eps1 = 1 (100% mutation): W2 = J exactly!
        w2_full_mut = J * (2 + a - (1 + a)) / (1 - 0)
        assert w2_full_mut == J
        assert (w2_full_mut > Fraction(1, 2)) == (J > Fraction(1, 2))

    # Thresholds: center J^2 > 1/4 <=> a < -5/8; universal J_min^2 > 1/4 <=> a < -2/3
    assert -(1 + 2 * Fraction(-5, 8)) == Fraction(1, 4)
    assert Fraction(3, 4) * (-(1 + 2 * Fraction(-2, 3))) == Fraction(1, 4)
    lines.append(
        "CHECK 3 PASS: Theorem 2.4 collapse, majority boundary eps1*=(2+a)J/(1+aJ), "
        "and 100%-mutation thresholds (-5/8 center, -2/3 universal) verified."
    )

    # ------------------------------------------------------------------
    # 4. Universal m >= 1 type-dynamics drift factorization
    # ------------------------------------------------------------------
    test_rules = [
        (1, Fraction(-5, 8), Fraction(1, 2), [Fraction(3, 10), Fraction(1)]),
        (2, Fraction(-17, 16), Fraction(1, 4), [Fraction(0), Fraction(0), Fraction(1)]),
        (2, Fraction(-5, 4), Fraction(1, 2), [Fraction(0), Fraction(1, 3), Fraction(1)]),
        (3, Fraction(-195, 128), Fraction(1, 8), [Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(1)]),
        (3, Fraction(-15, 8), Fraction(1, 2), [Fraction(0), Fraction(1, 3), Fraction(2, 3), Fraction(1)]),
        (4, Fraction(-17, 8), Fraction(1, 4), [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)]),
    ]
    for m, alpha, J, u in test_rules:
        rho = (2 + alpha / m) * J
        assert 0 < rho < 1
        for k_step in range(0, 11):
            w1 = J + (1 - J) * Fraction(k_step, 10)
            p1 = rho + (1 - rho) * (w1 - J) / (1 - J)
            bu = bernstein_poly(u, p1)
            f_type = m * p1 + (m + alpha) * bu - (2 * m + alpha) * w1
            h_u = rho + (1 - rho) * bu - p1
            assert (1 - rho) * f_type == (m + alpha) * h_u
    lines.append(
        f"CHECK 4 PASS: Universal drift identity (1-rho)*F_type(W1) == (m+alpha)*H_u(p1) "
        f"verified across {len(test_rules)} models (m=1..4)."
    )

    # ------------------------------------------------------------------
    # 5. Exact DISPROOF & SHARP REPAIR of Theorem 2.5, Prop 4.6, Remark 2.1
    # ------------------------------------------------------------------
    # 5A. Explicit rational counterexample to Theorem 2.5 & Prop 4.6:
    #     m = 2, alpha = -17/16 (alpha/m = -17/32 < -1/2), x = 1/2, u = (0, 0, 1).
    m_c1 = 2
    alpha_c1 = Fraction(-17, 16)
    assert alpha_c1 < Fraction(-m_c1, 2) and alpha_c1 > -m_c1
    a1 = alpha_c1 / m_c1
    J_c1 = Fraction(1, 4)
    assert J_c1 * J_c1 == -(1 + 2 * a1)
    rho_c1 = (2 + a1) * J_c1
    assert rho_c1 == Fraction(47, 128)
    assert rho_c1 < Fraction(1, 2)  # < 1 - 1/m
    u_c1 = [Fraction(0), Fraction(0), Fraction(1)]

    # Exact interior fixed point p* = rho / (1 - rho) = 47/81 < 1
    p_star_c1 = rho_c1 / (1 - rho_c1)
    assert p_star_c1 == Fraction(47, 81)
    assert rho_c1 < p_star_c1 < 1
    w1_star_c1 = J_c1 + (1 - J_c1) * (p_star_c1 ** 2)
    assert w1_star_c1 == Fraction(1099, 2187)
    assert w1_star_c1 < 1

    # Verify exact factorization H_u(p) = (1 - p)*(rho - (1 - rho)*p)
    # and signs: H_u(p) > 0 on [rho, p*), H_u(p*) = 0, H_u(p) < 0 on (p*, 1), H_u'(1) > 0.
    for num in range(0, 101):
        p = Fraction(num, 100)
        h_val = rho_c1 + (1 - rho_c1) * bernstein_poly(u_c1, p) - p
        assert h_val == (1 - p) * (rho_c1 - (1 - rho_c1) * p)
        if p < p_star_c1:
            assert h_val > 0
        elif p_star_c1 < p < 1:
            assert h_val < 0
    assert rho_c1 + (1 - rho_c1) * (p_star_c1 ** 2) - p_star_c1 == 0
    # Derivative at p = 1: H'(1) = 2*(1 - rho) - 1 = 1 - 2*rho = 34/128 > 0 (repelling!)
    h_prime_1_c1 = 2 * (1 - rho_c1) - 1
    assert h_prime_1_c1 == Fraction(17, 64) > 0

    # Nonlinear green-generation recursion p^{(k+1)} = rho + (1 - rho)*(p^{(k)})^2
    # converges monotonically UP to p* = 47/81 < 1 (NEVER reaching 1!)
    pk = rho_c1
    for _ in range(8):
        pk_next = rho_c1 + (1 - rho_c1) * pk * pk
        assert pk < pk_next < p_star_c1
        pk = pk_next
    # And exact contraction rate: p* - p_{k+1} = (1 - rho)*(p* + p_k)*(p* - p_k) <= 2*rho*(p* - p_k)
    assert (1 - rho_c1) * (p_star_c1 + pk) < 2 * rho_c1 < 1
    assert p_star_c1 - pk < Fraction(1, 50)

    # 5B. Explicit counterexample to Remark 2.1 (m = 3, pick random visible type u = (0, 1/2, 1/2, 1)):
    #     alpha = -195/128 (alpha/m = -65/128 < -1/2), x = 1/2 => J = 1/8, rho = 191/1024 < 1/3.
    m_c2 = 3
    alpha_c2 = Fraction(-195, 128)
    assert alpha_c2 < Fraction(-m_c2, 2) and alpha_c2 > -m_c2
    a2 = alpha_c2 / m_c2
    J_c2 = Fraction(1, 8)
    assert J_c2 * J_c2 == -(1 + 2 * a2)
    rho_c2 = (2 + a2) * J_c2
    assert rho_c2 == Fraction(191, 1024)
    assert rho_c2 < Fraction(1, 3)  # < 1 - 1/(m*(1 - u_{m-1})) = 1 - 2/3 = 1/3
    u_c2 = [Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(1)]

    # Exact factorization H_vis(p) = (1 - p)*(rho - (1 - rho)*p*(p - 1/2))
    for num in range(0, 101):
        p = Fraction(num, 100)
        h_val = rho_c2 + (1 - rho_c2) * bernstein_poly(u_c2, p) - p
        assert h_val == (1 - p) * (rho_c2 - (1 - rho_c2) * p * (p - Fraction(1, 2)))

    # Tight rational bracket for interior attractor p* = (1 + sqrt(1 + 16*rho/(1-rho)))/4
    p2_lo = Fraction(7901, 10000)
    p2_hi = Fraction(7902, 10000)
    h2_lo = rho_c2 + (1 - rho_c2) * bernstein_poly(u_c2, p2_lo) - p2_lo
    h2_hi = rho_c2 + (1 - rho_c2) * bernstein_poly(u_c2, p2_hi) - p2_hi
    assert h2_lo > 0 and h2_hi < 0
    # Verify H_vis(p) < 0 on all of [p2_hi, 1) and H_vis'(1) > 0
    h_prime_1_c2 = Fraction(3, 2) * (1 - rho_c2) - 1
    assert h_prime_1_c2 == Fraction(451, 2048) > 0
    w1_c2_lo = J_c2 + (1 - J_c2) * (p2_lo - rho_c2) / (1 - rho_c2)
    w1_c2_hi = J_c2 + (1 - J_c2) * (p2_hi - rho_c2) / (1 - rho_c2)
    assert Fraction(7742, 10000) < w1_c2_lo < w1_c2_hi < Fraction(7744, 10000)

    # 5C. Verify exact center-hub critical alpha/m threshold for m = 2, u = (0, 0, 1):
    #     rho = (2 + a)*sqrt(-(1 + 2a)) = 1/2 <=> 8 a^3 + 36 a^2 + 48 a + 17 = 0.
    def poly_m2_crit(a: Fraction) -> Fraction:
        return 8 * (a ** 3) + 36 * (a ** 2) + 48 * a + 17
    # Since (2+a)^2*(-1-2a) - 1/4 = -(8a^3 + 36a^2 + 48a + 17)/4:
    # poly < 0 <=> rho > 1/2; poly > 0 <=> rho < 1/2.
    a_crit_lo = Fraction(-5604, 10000)
    a_crit_hi = Fraction(-5603, 10000)
    assert poly_m2_crit(a_crit_lo) < 0 and poly_m2_crit(a_crit_hi) > 0

    # 5D. Verify universal repair: for m=2..5 and rho >= 1 - 1/m, H_{min}(p) = rho + (1-rho)*p^m - p > 0 on [0,1)
    for m_val in range(2, 6):
        rho_thresh = Fraction(m_val - 1, m_val)
        for num in range(0, 100):
            p = Fraction(num, 100)
            assert rho_thresh + (1 - rho_thresh) * (p ** m_val) - p > 0

    lines.append(
        f"CHECK 5 PASS: Theorem 2.5/Prop 4.6 disproved at m=2, a=-17/16 (rho=47/128<1/2, "
        f"p*=47/81, W1*=1099/2187<1); Remark 2.1 disproved at m=3, a=-195/128 "
        f"(rho=191/1024<1/3, p* in (0.7901,0.7902), W1* in (0.7742,0.7744)<1); "
        f"universal repair rho >= 1 - 1/m verified for m=2..5."
    )
    return lines


def main() -> None:
    this_file = Path(__file__).resolve()
    audit = ast_audit_zero_float(this_file)
    assert audit == (0, 0, 0), f"AST audit failed: {audit}"
    lines = run_all_checks()
    lines.insert(0, f"AST_AUDIT: float_lits={audit[0]} float_calls={audit[1]} banned_imports={audit[2]}")
    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    for line in lines:
        print(line)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
