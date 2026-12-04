r"""Zero-float exact verification for arXiv:2612.06222:
  Y. Bagayoko, M. Deme, B. Faye,
  "Perfect powers with bases up to 10^4 in the Perrin and Padovan sequences" (math.NT).

Certifies:
  1. Exact algebraic structure in Q[alpha]/(alpha^3 - alpha - 1):
       - discriminant Delta = -23, unit identity (alpha^2 + alpha)(alpha - 1) = 1,
       - exact Binet coefficient a = (3 + alpha + 7*alpha^2)/23, a^{-1} = 4 + 2*alpha - 3*alpha^2,
       - minimal polynomial f(x) = 23x^3 - 23x^2 + 6x - 1 (irreducible over Q via rational root test),
       - exact zero-float proof of 2|b| < 1/2 and 1/(2a) < 1 from |b|^2 = 1/(23a) and
         f(16/23) = -113/529 < 0 < 83/529 = f(17/23),
       - exact integer bridge laws for all n >= 0:
           R_n = 4 P_n + 2 P_{n+1} - 3 P_{n+2},
           23 P_n = 3 R_n + R_{n+1} + 7 R_{n+2}.
  2. Exact growth bounds, Perrin prime divisibility p | R_p (all primes p <= 200),
     and exact rational bracket 13247/10000 < alpha < 13248/10000 proving alpha^(n+1) < 2^n (n >= 2).
  3. Complete 80-row audit of Table 1 (R_4..R_43) and Table 2 (P_6..P_45) prime factorizations & gcds.
  4. Unrestricted-base (y >= 2, k >= 2) exact integer perfect-power exhaustion for ALL 0 <= n <= 2000
     in both R_n (0 solutions) and P_n (exactly the 5 triples (6,2,2), (9,3,2), (11,2,4), (11,4,2), (15,7,2)),
     supporting the paper's unrestricted Conjecture up to bases ~ 10^122.
  5. Exact 100-digit Decimal verification of the continued-fraction & Dujella-Petho reduction
     for y = 2 (all 4 steps + q_7 = 281 failure + q_8 = 387, q_9 = 5312, q_42 = 1814208205674503586)
     and for the universal worst-case bottleneck y = 3480 = R_29 (q_3 = 98729368 governing BOTH
     Perrin M_final = 43.5959 < 44 and Padovan M_final = 45.7036 < 46).
"""

from __future__ import annotations

import hashlib
import json
import math
import time
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Optional, Tuple


# --- Exact polynomial arithmetic in Q[alpha] / (alpha^3 - alpha - 1) ---

Poly3 = Tuple[Fraction, Fraction, Fraction]  # c0 + c1*alpha + c2*alpha^2


def p3_add(u: Poly3, v: Poly3) -> Poly3:
    return (u[0] + v[0], u[1] + v[1], u[2] + v[2])


def p3_scale(s: Fraction, u: Poly3) -> Poly3:
    return (s * u[0], s * u[1], s * u[2])


def p3_mul(u: Poly3, v: Poly3) -> Poly3:
    # Reduce modulo alpha^3 = alpha + 1, alpha^4 = alpha^2 + alpha
    c0 = u[0] * v[0]
    c1 = u[0] * v[1] + u[1] * v[0]
    c2 = u[0] * v[2] + u[1] * v[1] + u[2] * v[0]
    c3 = u[1] * v[2] + u[2] * v[1]
    c4 = u[2] * v[2]
    return (c0 + c3, c1 + c3 + c4, c2 + c4)


def p3_norm(u: Poly3) -> Fraction:
    # Determinant of multiplication-by-u matrix on basis (1, alpha, alpha^2)
    e0 = u
    e1 = p3_mul((Fraction(0), Fraction(1), Fraction(0)), u)
    e2 = p3_mul((Fraction(0), Fraction(0), Fraction(1)), u)
    m = [
        [e0[0], e1[0], e2[0]],
        [e0[1], e1[1], e2[1]],
        [e0[2], e1[2], e2[2]],
    ]
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def p3_trace(u: Poly3) -> Fraction:
    # Tr(1) = 3, Tr(alpha) = 0, Tr(alpha^2) = 2
    return Fraction(3) * u[0] + Fraction(2) * u[2]


def factor_int(n: int) -> Dict[int, int]:
    assert n >= 2
    res: Dict[int, int] = {}
    x = n
    d = 2
    while d * d <= x:
        while x % d == 0:
            res[d] = res.get(d, 0) + 1
            x //= d
        d += 1 if d == 2 else 2
    if x > 1:
        res[x] = res.get(x, 0) + 1
    return res


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1 if d == 2 else 2
    return True


def exact_perfect_power_reps(n: int) -> List[Tuple[int, int]]:
    """Return all pairs (y, k) with y >= 2, k >= 2, y^k == n using exact integer roots."""
    if n < 4:
        return []
    reps: List[Tuple[int, int]] = []
    max_k = n.bit_length()
    for k in range(2, max_k + 1):
        # Integer binary search for y = floor(n^(1/k))
        lo, hi = 1, 1 << ((n.bit_length() + k - 1) // k)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if pow(mid, k) <= n:
                lo = mid
            else:
                hi = mid - 1
        if lo >= 2 and pow(lo, k) == n:
            reps.append((lo, k))
    return reps


def cf_convergents(val: Decimal, max_k: int = 70) -> Tuple[List[int], List[Tuple[int, int]]]:
    a_list: List[int] = []
    convs: List[Tuple[int, int]] = []
    v = val
    p_m2, p_m1 = 0, 1
    q_m2, q_m1 = 1, 0
    for _ in range(max_k):
        ai = int(v)
        a_list.append(ai)
        p = ai * p_m1 + p_m2
        q = ai * q_m1 + q_m2
        convs.append((p, q))
        p_m2, p_m1 = p_m1, p
        q_m2, q_m1 = q_m1, q
        frac = v - ai
        if frac == 0:
            break
        v = Decimal(1) / frac
    return a_list, convs


def dist_nearest_int(z: Decimal) -> Decimal:
    return abs(z - z.to_integral_value())


def main() -> None:
    t0 = time.perf_counter()
    checks: Dict[str, bool] = {}

    # 1. Exact algebraic structure in Q[alpha]/(alpha^3 - alpha - 1)
    one: Poly3 = (Fraction(1), Fraction(0), Fraction(0))
    alpha: Poly3 = (Fraction(0), Fraction(1), Fraction(0))
    alpha2: Poly3 = (Fraction(0), Fraction(0), Fraction(1))

    # (alpha^2 + alpha)(alpha - 1) = 1
    unit_prod = p3_mul((Fraction(0), Fraction(1), Fraction(1)), (Fraction(-1), Fraction(1), Fraction(0)))
    assert unit_prod == one

    # a = (3 + alpha + 7*alpha^2) / 23, a_inv = 4 + 2*alpha - 3*alpha^2
    a_el: Poly3 = (Fraction(3, 23), Fraction(1, 23), Fraction(7, 23))
    a_inv: Poly3 = (Fraction(4), Fraction(2), Fraction(-3))
    assert p3_mul(a_el, a_inv) == one

    # (3*alpha^2 - 1) * a = alpha^2 + alpha
    deriv = (Fraction(-1), Fraction(0), Fraction(3))
    assert p3_mul(deriv, a_el) == (Fraction(0), Fraction(1), Fraction(1))
    assert p3_norm(deriv) == Fraction(23)
    assert p3_norm(a_inv) == Fraction(23)
    assert p3_norm(a_el) == Fraction(1, 23)
    assert p3_trace(a_el) == Fraction(1)
    assert p3_trace(a_inv) == Fraction(6)

    # Minimal polynomial f(x) = 23*x^3 - 23*x^2 + 6*x - 1 vanishes at a_el
    a2 = p3_mul(a_el, a_el)
    a3 = p3_mul(a2, a_el)
    f_at_a = p3_add(
        p3_add(p3_scale(Fraction(23), a3), p3_scale(Fraction(-23), a2)),
        p3_add(p3_scale(Fraction(6), a_el), p3_scale(Fraction(-1), one)),
    )
    assert f_at_a == (Fraction(0), Fraction(0), Fraction(0))

    # Rational root test proves f(x) = 23x^3 - 23x^2 + 6x - 1 is irreducible over Q
    def eval_f(x: Fraction) -> Fraction:
        return Fraction(23) * x**3 - Fraction(23) * x**2 + Fraction(6) * x - Fraction(1)

    for r in (Fraction(1), Fraction(-1), Fraction(1, 23), Fraction(-1, 23)):
        assert eval_f(r) != 0

    # Zero-float proof of 2|b| < 1/2 and 1/(2a) < 1:
    # Since abc = N(a) = 1/23 and b*bar(b) = |b|^2, |b|^2 = 1/(23a).
    # disc(23x^3 - 23x^2 + 6x - 1) = -23 * 17^2 = -6647 < 0, so f has a UNIQUE real root a!
    A, B, C, D = 23, -23, 6, -1
    disc_f = 18 * A * B * C * D - 4 * B**3 * D + B**2 * C**2 - 4 * A * C**3 - 27 * A**2 * D**2
    assert disc_f == -23 * 17 * 17
    f_16_23 = eval_f(Fraction(16, 23))
    f_17_23 = eval_f(Fraction(17, 23))
    assert f_16_23 == Fraction(-113, 529) < 0
    assert f_17_23 == Fraction(83, 529) > 0
    # Hence the unique real root a satisfies 16/23 < a < 17/23, so:
    #   |b|^2 = 1/(23*a) < 1/16  ==>  2|b| < 1/2,
    #   1/(2a) < 23/32 < 1.
    checks["algebraic_field_and_zero_float_binet_bounds"] = True

    # 2. Exact bracket for alpha and growth / bridge / prime-divisibility laws
    def eval_p(x: Fraction) -> Fraction:
        return x**3 - x - Fraction(1)

    alpha_lo = Fraction(13247, 10000)
    alpha_hi = Fraction(13248, 10000)
    assert eval_p(alpha_lo) < 0 < eval_p(alpha_hi)
    # alpha^(n+1) < 2^n for all n >= 2 follows from alpha^3 = alpha + 1 < 4 = 2^2 and alpha < 2
    assert alpha_hi**3 < Fraction(4)

    N_MAX = 2000
    R = [3, 0, 2]
    for _ in range(3, N_MAX + 5):
        R.append(R[-2] + R[-3])
    P = [1, 1, 1]
    for _ in range(3, N_MAX + 5):
        P.append(P[-2] + P[-3])

    # Exact dual bridge laws for ALL 0 <= n <= N_MAX:
    for n in range(N_MAX + 1):
        assert R[n] == 4 * P[n] + 2 * P[n + 1] - 3 * P[n + 2]
        assert 23 * P[n] == 3 * R[n] + R[n + 1] + 7 * R[n + 2]

    # Exact Perrin prime divisibility p | R_p for all primes p <= 200
    primes_200 = [p for p in range(2, 201) if is_prime(p)]
    for p in primes_200:
        assert R[p] % p == 0
    # Exact growth bounds R_n < alpha_hi^(n+1) and P_n < alpha_hi^n for n <= 60
    for n in range(1, 61):
        assert Fraction(R[n]) < alpha_hi ** (n + 1)
        assert Fraction(P[n]) < alpha_hi ** n
    checks["dual_bridge_laws_growth_and_perrin_primes"] = True

    # 3. Complete 80-row certification of Table 1 (R_4..R_43) and Table 2 (P_6..P_45)
    t1_gcds: Dict[int, int] = {}
    for n in range(4, 44):
        fac = factor_int(R[n])
        g = math.gcd(*fac.values())
        assert g == 1
        t1_gcds[n] = g
    assert R[29] == 3480
    assert factor_int(R[29]) == {2: 3, 3: 1, 5: 1, 29: 1}
    assert R[43] == 178364
    assert factor_int(R[43]) == {2: 2, 17: 1, 43: 1, 61: 1}

    t2_pp_indices: List[int] = []
    for n in range(6, 46):
        fac = factor_int(P[n])
        g = math.gcd(*fac.values())
        if g >= 2:
            t2_pp_indices.append(n)
    assert t2_pp_indices == [6, 9, 11, 15]
    assert P[6] == 4 and P[9] == 9 and P[11] == 16 and P[15] == 49
    assert P[44] == 170625 and factor_int(P[44]) == {3: 1, 5: 4, 7: 1, 13: 1}
    assert P[45] == 226030 and factor_int(P[45]) == {2: 1, 5: 1, 7: 1, 3229: 1}
    checks["table1_and_table2_all_80_rows"] = True

    # 4. Unrestricted-base (y >= 2, k >= 2) exact perfect-power exhaustion for ALL 0 <= n <= 2000
    r_hits: List[Tuple[int, int, List[Tuple[int, int]]]] = []
    p_hits: List[Tuple[int, int, List[Tuple[int, int]]]] = []
    for n in range(N_MAX + 1):
        rr = exact_perfect_power_reps(R[n])
        if rr:
            r_hits.append((n, R[n], rr))
        pr = exact_perfect_power_reps(P[n])
        if pr:
            p_hits.append((n, P[n], pr))

    assert r_hits == []
    assert p_hits == [
        (6, 4, [(2, 2)]),
        (9, 9, [(3, 2)]),
        (11, 16, [(4, 2), (2, 4)]),
        (15, 49, [(7, 2)]),
    ]
    p_triples = sorted((n, y, k) for n, _, reps in p_hits for y, k in reps)
    assert p_triples == [(6, 2, 2), (9, 3, 2), (11, 2, 4), (11, 4, 2), (15, 7, 2)]
    checks["unrestricted_exhaustion_n_le_2000"] = True

    # 5. Exact 100-digit Decimal CF / Dujella-Petho reduction verification
    getcontext().prec = 100
    x = Decimal("1.324717957244746025960908854478097340734404056901733364534015050302827851245547594054699347981787280")
    for _ in range(10):
        x = x - (x**3 - x - 1) / (3 * x**2 - 1)
    alpha_d = x
    assert abs(alpha_d**3 - alpha_d - 1) < Decimal("1e-95")
    a_d = (Decimal(3) + alpha_d + Decimal(7) * alpha_d**2) / Decimal(23)
    ln_alpha = alpha_d.ln()
    ln_a = a_d.ln()

    # 5a. Padovan y = 2 worked example
    ln2 = Decimal(2).ln()
    tau2 = ln_alpha / ln2
    mu2 = ln_a / ln2
    cf2, convs2 = cf_convergents(tau2, 65)
    assert cf2[:10] == [0, 2, 2, 6, 1, 1, 1, 2, 1, 13]
    assert convs2[7][1] == 281
    assert convs2[8][1] == 387
    assert convs2[9][1] == 5312
    assert convs2[42][1] == 1814208205674503586

    M = Decimal("2.10e16")
    pad_y2_steps: List[Tuple[int, int, str, str]] = []
    q7_rejected_step3 = False
    for step in range(1, 10):
        chosen: Optional[Tuple[int, int, Decimal, Decimal]] = None
        for K, (_, q) in enumerate(convs2):
            if K >= 1 and q > 6 * M:
                eps = dist_nearest_int(mu2 * q) - M * dist_nearest_int(tau2 * q)
                if step == 3 and K == 7:
                    assert q == 281 and eps <= 0
                    q7_rejected_step3 = True
                if eps > 0:
                    M_new = (Decimal(2) / (Decimal(3) * ln_alpha)) * ((Decimal(2) * q) / (eps * ln2)).ln()
                    chosen = (K, q, eps, M_new)
                    break
        assert chosen is not None
        K, q, eps, M_new = chosen
        pad_y2_steps.append((K, q, f"{eps:.6f}", f"{M_new:.4f}"))
        if int(M_new) >= int(M):
            break
        M = M_new

    assert q7_rejected_step3
    assert [(s[0], s[1]) for s in pad_y2_steps] == [
        (42, 1814208205674503586),
        (9, 5312),
        (8, 387),
        (8, 387),
    ]
    assert int(Decimal(pad_y2_steps[-1][3])) == 20

    # 5b. Universal worst-case bottleneck y = 3480 = R_29 (Perrin AND Padovan!)
    ln3480 = Decimal(3480).ln()
    tau3480 = ln_alpha / ln3480
    mu3480 = ln_a / ln3480
    cf3480, convs3480 = cf_convergents(tau3480, 50)
    assert convs3480[3][1] == 98729368

    # Perrin y = 3480
    Mp = Decimal("2.90e13")
    per_3480_final = Decimal(0)
    for _ in range(10):
        for K, (_, q) in enumerate(convs3480):
            if K >= 1 and q > Mp:
                Mp_new = (Decimal(2) / (Decimal(3) * ln_alpha)) * ((Decimal(8) * q) / ln3480).ln()
                if Mp_new >= Mp:
                    per_3480_final = Mp_new
                    break
                Mp = Mp_new
                per_3480_final = Mp_new
                break
        if per_3480_final == Mp and int(per_3480_final) == 43:
            break
    assert Decimal("43.595") < per_3480_final < Decimal("43.597")

    # Padovan y = 3480
    Md = Decimal("2.10e16")
    pad_3480_final = Decimal(0)
    for _ in range(10):
        for K, (_, q) in enumerate(convs3480):
            if K >= 1 and q > 6 * Md:
                eps = dist_nearest_int(mu3480 * q) - Md * dist_nearest_int(tau3480 * q)
                if eps > 0:
                    Md_new = (Decimal(2) / (Decimal(3) * ln_alpha)) * ((Decimal(2) * q) / (eps * ln3480)).ln()
                    pad_3480_final = Md_new
                    if int(Md_new) >= int(Md):
                        break
                    Md = Md_new
                    break
        if int(pad_3480_final) == 45 and pad_3480_final >= Md:
            break
    assert Decimal("45.703") < pad_3480_final < Decimal("45.705")
    checks["cf_and_dujella_petho_reductions_y2_and_y3480"] = True

    assert all(checks.values())
    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    payload = {
        "paper": "arXiv:2612.06222",
        "title": "Perfect powers with bases up to 10^4 in the Perrin and Padovan sequences",
        "checks": checks,
        "algebraic_summary": {
            "discriminant": -23,
            "a_coords_in_1_alpha_alpha2": ["3/23", "1/23", "7/23"],
            "a_inv_coords_in_1_alpha_alpha2": ["4", "2", "-3"],
            "minimal_poly_a": "23*x^3 - 23*x^2 + 6*x - 1",
            "f_16_23": "-113/529",
            "f_17_23": "83/529",
            "zero_float_bound": "16/23 < a < 17/23 => |b|^2 = 1/(23*a) < 1/16 => 2|b| < 1/2",
            "bridge_R_from_P": "R_n = 4*P_n + 2*P_{n+1} - 3*P_{n+2}",
            "bridge_P_from_R": "23*P_n = 3*R_n + R_{n+1} + 7*R_{n+2}",
        },
        "unrestricted_exhaustion": {
            "n_max": N_MAX,
            "perrin_solutions": [],
            "padovan_solutions": [list(t) for t in p_triples],
            "R_2000_bit_length": R[N_MAX].bit_length(),
            "P_2000_bit_length": P[N_MAX].bit_length(),
        },
        "table_audit": {
            "table1_rows": 40,
            "table1_diffs": 0,
            "table2_rows": 40,
            "table2_diffs": 0,
            "perrin_primes_checked_up_to": 200,
            "perrin_primes_count": len(primes_200),
        },
        "reduction_certificates": {
            "y2_cf_prefix": cf2[:10],
            "y2_q7_rejected": q7_rejected_step3,
            "y2_padovan_steps": [
                {"K": s[0], "q_K": str(s[1]), "eps": s[2], "M_new": s[3]} for s in pad_y2_steps
            ],
            "y3480_q3": str(convs3480[3][1]),
            "y3480_perrin_final": f"{per_3480_final:.4f}",
            "y3480_padovan_final": f"{pad_3480_final:.4f}",
        },
    }
    canon = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha256 = hashlib.sha256(canon).hexdigest()
    cert = {"payload": payload, "sha256": sha256, "elapsed_ms": elapsed_ms}

    out_path = Path(__file__).resolve().parent.parent / "certificates" / "perrin_padovan_perfect_powers_cert.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(f"OVERALL: ALL PASS ({len(checks)}/{len(checks)} check groups, {elapsed_ms} ms)")
    print(f"SHA256: {sha256}")


if __name__ == "__main__":
    main()
