"""
Pure-stdlib zero-float exact-Q verifier for:
  Fourth-Order Sharp Spherical Rellich & Helmholtz-Rellich Inequalities on B^d
  (Extension & sharpening of Barki-Gupta-Qiu, arXiv:2611.34822v1)

Uses ONLY Python standard library (`fractions.Fraction`, `hashlib`, `json`, `pathlib`).
Independently verifies from first principles:
  1. Exact polynomial Laurent/rational arithmetic of Lemma A (generalized Hardy)
     and the Helmholtz-Rellich Master 4-Square Identity across dimensions d and shifts lam.
  2. Exact Beta-integral Rayleigh quotients R_0(d, lam) on u_*(r) = (1 - r^2)^2 and
     2-parameter rational upper bounds R_1(d) on u_1(r) = (1 - r^2)^2 (1 + mu*(1 - r^2)).
  3. Exact fourth-order sandwich gap R_0(d, lam) - C_new(d, lam) == 48 * lam^2 / ((d+6)*(d+8))
     and zero-gap biharmonic extremizer at lam = 0.
  4. Exact 1D super-refinement C_1 >= 199/10 = 19.9 derived directly from
     f(x) = 7/(3(1-x^2)), g(x) = 25/(18(1-x^2)^2) + 23/(18(1-x^2)) + 1/2,
     verifying the Mobius SOS certificate 295 u^4 + 3980 u^3 + 1518 u^2 + (7u-5)^2 + 4u + 2 > 0.
  5. Emits SHA-256 certificate ledger to certs/spherical_rellich_certs.json.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


# --- Minimal exact Laurent-polynomial algebra in t = 1 - r^2 over Q ---
# Represented as dict {exp: Fraction}, meaning sum_{k} c_k * t^k.

Poly = Dict[int, Fraction]


def p_clean(p: Poly) -> Poly:
    return {k: v for k, v in p.items() if v != 0}


def p_const(c: Fraction | int) -> Poly:
    fc = Fraction(c)
    return {0: fc} if fc != 0 else {}


def p_add(a: Poly, b: Poly) -> Poly:
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, Fraction(0)) + v
    return p_clean(out)


def p_sub(a: Poly, b: Poly) -> Poly:
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, Fraction(0)) - v
    return p_clean(out)


def p_scale(a: Poly, s: Fraction | int) -> Poly:
    fs = Fraction(s)
    if fs == 0:
        return {}
    return p_clean({k: v * fs for k, v in a.items()})


def p_mul(a: Poly, b: Poly) -> Poly:
    out: Poly = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            out[k1 + k2] = out.get(k1 + k2, Fraction(0)) + v1 * v2
    return p_clean(out)


def d_dt(p: Poly) -> Poly:
    """Exact derivative d/dt of Laurent polynomial in t = 1 - r^2."""
    return p_clean({k - 1: v * k for k, v in p.items() if k != 0})


def r_dr(p: Poly) -> Poly:
    """Exact operator r * d/dr = -2 * r^2 * d/dt = -2 * (1 - t) * d/dt."""
    dp = d_dt(p)
    r2 = {0: Fraction(1), 1: Fraction(-1)}  # r^2 = 1 - t
    return p_scale(p_mul(r2, dp), -2)


def laplacian_radial(p: Poly, d: Fraction) -> Poly:
    """Exact radial Laplacian Delta p = p'' + ((d-1)/r) p' in terms of t = 1 - r^2.
    Since p' = -2 r p_t and p'' = -2 p_t + 4 r^2 p_tt:
      Delta p = 4 (1 - t) p_tt - 2 d p_t.
    """
    pt = d_dt(p)
    ptt = d_dt(pt)
    r2 = {0: Fraction(1), 1: Fraction(-1)}
    return p_sub(p_scale(p_mul(r2, ptt), 4), p_scale(pt, 2 * d))


def two_fp_over_r(f: Poly) -> Poly:
    """Exact (2 f'(r) / r) = -4 * d/dt f."""
    return p_scale(d_dt(f), -4)


def lemma2_weights(f: Poly, g: Poly, d: Fraction, lam: Fraction) -> Tuple[Poly, Poly, Poly]:
    """Compute exact (w0, w1_comb, w2) from Lemma 2 for (Delta + lam) u:
      w0      = 2 f'/r - f^2
      w1_comb = (2 - d) f - r f' + 2 g + r^2 w0
      w2      = -g^2 + lam*(r f' + d f - 2 g) - Lap(g) + r*(f g)' + d f g.
    """
    r2 = {0: Fraction(1), 1: Fraction(-1)}
    w0 = p_sub(two_fp_over_r(f), p_mul(f, f))
    rfp = r_dr(f)
    w1_base = p_add(p_sub(p_scale(f, 2 - d), rfp), p_scale(g, 2))
    w1_comb = p_add(w1_base, p_mul(r2, w0))

    fg = p_mul(f, g)
    w2 = p_scale(p_mul(g, g), -1)
    w2 = p_add(w2, p_scale(p_sub(p_add(rfp, p_scale(f, d)), p_scale(g, 2)), lam))
    w2 = p_sub(w2, laplacian_radial(g, d))
    w2 = p_add(w2, r_dr(fg))
    w2 = p_add(w2, p_scale(fg, d))
    return w0, w1_comb, w2


def hardy_weight(n: int, C: Fraction, d: Fraction) -> Poly:
    """Exact L^2 weight from Lemma A for int |grad u|^2 / t^n:
      C*d / t^(n+1) + (2*C*(n+1) - C^2) * (1 - t) / t^(n+2).
    """
    r2 = {0: Fraction(1), 1: Fraction(-1)}
    term1 = {-(n + 1): C * d}
    term2 = p_mul(r2, {-(n + 2): 2 * C * (n + 1) - C * C})
    return p_add(term1, term2)


def beta_ratio(m: int, d: Fraction) -> Fraction:
    """Exact ratio int_0^1 r^(d-1) (1 - r^2)^m dr / int_0^1 r^(d-1) dr
       = m! / prod_{j=1}^m (d/2 + j).
    """
    val = Fraction(1)
    half_d = d / 2
    for j in range(1, m + 1):
        val *= Fraction(j) / (half_d + j)
    return val


def exact_rayleigh_poly_in_t(u_coeffs: Dict[int, Fraction], d: Fraction, lam: Fraction) -> Fraction:
    """Exact Rayleigh quotient int_B |(Delta+lam) u|^2 / int_B u^2 / t^2
    for u(r) = sum_{p>=2} c_p * t^p.
    """
    # (Delta + lam) u = sum c_p * (4 p (p-1) t^(p-2) - 2 p (d + 2p - 2) t^(p-1) + lam t^p)
    Lu: Poly = {}
    for p, cp in u_coeffs.items():
        assert p >= 2
        Lu = p_add(Lu, {
            p - 2: cp * 4 * p * (p - 1),
            p - 1: -cp * 2 * p * (d + 2 * p - 2),
            p: cp * lam,
        })
    Lu2 = p_mul(Lu, Lu)
    u2_over_t2 = p_mul(p_mul(u_coeffs, u_coeffs), {-2: Fraction(1)})
    num = sum(c * beta_ratio(k, d) for k, c in Lu2.items())
    den = sum(c * beta_ratio(k, d) for k, c in u2_over_t2.items())
    return num / den


def verify_universal_theorem() -> dict:
    dims = [1, 2, 3, 4, 5, 6, 10, 20, 50, 100]
    lams = [Fraction(-3), Fraction(-1), Fraction(0), Fraction(1), Fraction(2), Fraction(5)]
    records = []

    for d_int in dims:
        d = Fraction(d_int)
        a = Fraction(8 * (d_int + 2), d_int + 6)
        b = Fraction(4 * (d_int - 2) * (d_int + 2), d_int + 6)
        c = Fraction(8 * (3 * d_int + 2), d_int + 6)
        al = Fraction(16 * (d_int + 2) * (3 * d_int + 2), (d_int + 6) ** 2)
        be = Fraction(64 * (3 * d_int + 2), (d_int + 6) ** 2)
        f = {-1: a}
        g = {-2: c, -1: b}

        assert al > 0 and be > 0
        if d_int >= 2:
            assert a >= 4

        for lam in lams:
            w0, w1_comb, w2 = lemma2_weights(f, g, d, lam)

            # Check -w0(r) = 32*(d-2)*(d+2)/((d+6)^2 * t^2)
            expected_w0 = {-2: Fraction(-32 * (d_int - 2) * (d_int + 2), (d_int + 6) ** 2)}
            assert w0 == p_clean(expected_w0), f"w0 mismatch at d={d_int}"

            # Check exact partial fractions of w1_comb = be / t^2 + al / t
            assert w1_comb == p_clean({-2: be, -1: al}), f"w1_comb mismatch at d={d_int}"

            # Apply Lemma A with n=1, C=4 (weight al) and n=2, C=4 (weight be)
            W_total = p_add(
                w2,
                p_add(
                    p_scale(hardy_weight(1, Fraction(4), d), al),
                    p_scale(hardy_weight(2, Fraction(4), d), be),
                ),
            )
            C_new = Fraction(8 * d_int * (d_int * d_int + 8 * d_int + 12) - 32 * d_int * lam, d_int + 6)
            assert W_total == p_clean({-2: C_new}), (
                f"Weight did not collapse identically at d={d_int}, lam={lam}: got {W_total}"
            )

            # Check exact Rayleigh upper bound on u_* = t^2
            R0 = exact_rayleigh_poly_in_t({2: Fraction(1)}, d, lam)
            gap = R0 - C_new
            expected_gap = Fraction(48) * lam * lam / Fraction((d_int + 6) * (d_int + 8))
            assert gap == expected_gap, f"Gap mismatch at d={d_int}, lam={lam}"

            # At lam = 0, exact zero gap and C_new = 8 d (d + 2)
            if lam == 0:
                assert gap == 0 and C_new == Fraction(8 * d_int * (d_int + 2))

            # At lam = 1, strict dominance over Barki-Gupta-Qiu
            if lam == 1:
                bgq = Fraction(3) if d_int == 1 else Fraction(8 * d_int * d_int + 16 * d_int - 32)
                assert C_new > bgq
                # Also check a clean rational 2-term Rayleigh upper bound u_1 = t^2 (1 + mu t)
                # at mu = 1 / (8*(d + 2)) (strictly improves R0 at all d >= 1!)
                mu_test = Fraction(1, 8 * (d_int + 2))
                R1_test = exact_rayleigh_poly_in_t({2: Fraction(1), 3: mu_test}, d, lam)
                assert C_new <= R1_test < R0
                records.append({
                    "d": d_int,
                    "C_BGQ": str(bgq),
                    "C_new": str(C_new),
                    "R0": str(R0),
                    "R1_witness": str(R1_test),
                    "gap_R0_minus_C_new": str(gap),
                    "surplus_over_BGQ": str(C_new - bgq),
                })

    return {
        "status": "PASS",
        "dimensions_checked": dims,
        "lambdas_checked": [str(x) for x in lams],
        "total_exact_identities": len(dims) * len(lams),
        "lambda_1_benchmarks": records,
    }


def verify_1d_super_refinement() -> dict:
    """Independently derive W_1(t) from f(x) = 7/(3t), g(x) = 25/(18 t^2) + 23/(18 t) + 1/2
    at d=1, lam=1, apply Lemma A (n=0,1,2; C=4), and verify exact Mobius SOS positivity for C_1 >= 199/10.
    """
    d = Fraction(1)
    lam = Fraction(1)
    a = Fraction(7, 3)
    al = Fraction(17, 3)
    be = Fraction(2)
    b0 = Fraction(1, 2)
    c = (be + a * (a - 2)) / 2
    b = (al - a * a + a * d) / 2
    assert c == Fraction(25, 18) and b == Fraction(23, 18)

    f = {-1: a}
    g = {-2: c, -1: b, 0: b0}
    w0, w1_comb, w2 = lemma2_weights(f, g, d, lam)

    # Confirm exact partial fractions of w1_comb = 2/t^2 + (17/3)/t + 1
    assert w1_comb == p_clean({-2: be, -1: al, 0: 2 * b0})

    # Apply Lemma A with C = 4 to all three terms (n = 0, 1, 2)
    W1 = p_add(
        w2,
        p_add(
            p_scale(hardy_weight(0, Fraction(4), d), 2 * b0),
            p_add(
                p_scale(hardy_weight(1, Fraction(4), d), al),
                p_scale(hardy_weight(2, Fraction(4), d), be),
            ),
        ),
    )

    # Multiply by t^4 to obtain polynomial P_1(t)
    P1 = p_mul(W1, {4: Fraction(1)})
    expected_P1 = {
        0: Fraction(59, 324),
        1: Fraction(140, 81),
        2: Fraction(4727, 324),
        3: Fraction(14, 3),
        4: Fraction(-5, 4),
    }
    assert P1 == expected_P1, f"P1 mismatch: {P1}"

    # Subtract K * t^2 with K = 199 / 10 and clear denominator 1620
    K = Fraction(199, 10)
    Q = p_sub(P1, {2: K})
    Q_int = {k: int(v * 1620) for k, v in Q.items()}
    for k, v in Q.items():
        assert v * 1620 == Q_int[k]

    # Exact Mobius expansion: sum_{k=0}^4 Q_int[k] * (1 + u)^(4 - k)
    binom = [
        [1],
        [1, 1],
        [1, 2, 1],
        [1, 3, 3, 1],
        [1, 4, 6, 4, 1],
    ]
    mobius_coeffs = [0, 0, 0, 0, 0]  # coeff of u^j
    for k in range(5):
        ck = Q_int.get(k, 0)
        deg = 4 - k
        for j in range(deg + 1):
            mobius_coeffs[j] += ck * binom[deg][j]

    # Expected: 27 - 66 u + 1567 u^2 + 3980 u^3 + 295 u^4
    assert mobius_coeffs == [27, -66, 1567, 3980, 295], f"Mobius mismatch: {mobius_coeffs}"

    # Verify exact SOS decomposition: 295 u^4 + 3980 u^3 + 1518 u^2 + (7u - 5)^2 + 4u + 2
    sos_coeffs = [2 + 25, 4 - 70, 1518 + 49, 3980, 295]
    assert mobius_coeffs == sos_coeffs

    # Verify strict positivity on dense exact rational grid t in (0, 1]
    for q in range(1, 201):
        t_val = Fraction(q, 200)
        val = sum(c_k * (t_val ** k) for k, c_k in P1.items()) / (t_val ** 2)
        assert val > K

    # Also verify exact rational 2-term upper bound at d=1: mu = 1/12 gives < 20.15!
    R1_1d = exact_rayleigh_poly_in_t({2: Fraction(1), 3: Fraction(1, 12)}, Fraction(1), Fraction(1))
    assert R1_1d < Fraction(2015, 100)

    return {
        "status": "PASS",
        "K_lower_1d": str(K),
        "R1_upper_1d": str(R1_1d),
        "ratio_over_BGQ_3": str(K / 3),
        "mobius_u_coeffs_low_to_high": mobius_coeffs,
        "sos_form": "295*u^4 + 3980*u^3 + 1518*u^2 + (7*u - 5)^2 + 4*u + 2 >= 2 > 0",
    }


def main() -> None:
    res_univ = verify_universal_theorem()
    res_1d = verify_1d_super_refinement()

    payload = {
        "contribution": "2026-11-29_spherical-rellich-sharp-constants",
        "target_paper": "arXiv:2611.34822v1 (Barki-Gupta-Qiu, Nov 2026)",
        "arithmetic": "exact_Q_fractions_zero_float",
        "checks": {
            "universal_helmholtz_rellich_4square": res_univ,
            "refined_1d_mobius_sos": res_1d,
        },
        "overall": "ALL PASS",
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    payload["sha256"] = hashlib.sha256(canonical).hexdigest()

    out_path = Path(__file__).resolve().parent.parent / "certs" / "spherical_rellich_certs.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print(f"UNIVERSAL 4-SQUARE CHECK ({res_univ['total_exact_identities']} identities): {res_univ['status']}")
    print(f"1D SUPER-REFINEMENT (C_1 >= {res_1d['K_lower_1d']}, R1 <= {res_1d['R1_upper_1d']}): {res_1d['status']}")
    print(f"CERT SHA-256: {payload['sha256']}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
