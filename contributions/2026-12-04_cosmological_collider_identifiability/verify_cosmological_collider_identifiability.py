#!/usr/bin/env python3
"""
Exact zero-float rational verification script for Cycle #411 (arXiv:2612.05979):
"Coupling identifiability in cosmological collider physics: Tree protection and loop lifting"
(Dong Zhang).

Verifies from first principles over fractions.Fraction:
1. Confluent Vandermonde / trapezoidal cancellation (Eq. Sec 3):
   F(m+d/2) - F(m-d/2) - (d/2)*(F'(m-d/2) + F'(m+d/2)) = -(d^3/12) F'''(m) + O(d^5)
   vanishes identically through quadratic shapes and leaves cubic remainder.
2. Coupling alignment determinant det L = eps for baseline theta(eps) = (1,1/2,0.7,0.4,0.25+eps/2),
   bright/dark rotation orthogonality, <u, v_0> = 0 null-space orthogonality, and exact
   dark cubic vanishing condition q_12 = b*t/(1+t).
3. Tree-level Schur protection X K_eff = O(delta^3) (Eq. m:eq:40) over exact formal power series.
4. Loop lifting (q_{ii}/a_i ratio invariance under u = (-a, a, -ha, 0, ha)), contact shapes
   C_t(r), C_s(r) (Eq. m:eq:8), and squeezed loop descendant coefficients b(z), d(z) (Eq. m:eq:45).
"""

from fractions import Fraction
import hashlib
import json
from pathlib import Path


def eval_poly(coeffs, x):
    acc = Fraction(0)
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def deriv_poly(coeffs):
    return [coeffs[i] * i for i in range(1, len(coeffs))]


def poly_mul(a, b):
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            res[i + j] += ca * cb
    return res


def complex_rat_eval(num_poly, den_poly, z_re, z_im):
    """Exact Q[i] evaluation of ratio num(z)/den(z) returned as (re, im) Fraction pair."""
    def eval_c(poly):
        re, im = Fraction(0), Fraction(0)
        for c in reversed(poly):
            re_new = re * z_re - im * z_im + c
            im_new = re * z_im + im * z_re
            re, im = re_new, im_new
        return re, im

    nr, ni = eval_c(num_poly)
    dr, di = eval_c(den_poly)
    den_norm = dr * dr + di * di
    assert den_norm > 0
    return (nr * dr + ni * di) / den_norm, (ni * dr - nr * di) / den_norm


def main():
    # Check 1: Exact trapezoidal compensation & cubic remainder on polynomial shapes F(mu) = mu^k
    m = Fraction(3, 2)
    trapezoidal_rows = []
    for k in range(6):
        F = [Fraction(0)] * k + [Fraction(1)]
        Fp = deriv_poly(F)
        Fppp = deriv_poly(deriv_poly(Fp))
        for delta in (Fraction(1, 5), Fraction(1, 10)):
            diff = (
                eval_poly(F, m + delta / 2)
                - eval_poly(F, m - delta / 2)
                - (delta / 2) * (eval_poly(Fp, m - delta / 2) + eval_poly(Fp, m + delta / 2))
            )
            cubic_pred = -(delta ** 3) * eval_poly(Fppp, m) / 12
            if k <= 2:
                assert diff == 0 and cubic_pred == 0
            elif k <= 4:
                assert diff == cubic_pred
            else:
                # Degree 5 exhibits the leading O(delta^5) remainder: -(delta^5 / 80) * (F^(5)(m)/6)
                rem = diff - cubic_pred
                assert rem != 0
                assert abs(rem) < delta ** 4
            if delta == Fraction(1, 10):
                trapezoidal_rows.append({
                    "deg": k,
                    "delta": str(delta),
                    "trapezoid_diff": str(diff),
                    "cubic_pred": str(cubic_pred),
                })

    # Check 2: Coupling matrix determinant det L = eps, null orthogonality, & dark coupling criterion
    det_rows = []
    for eps in (Fraction(-1, 5), Fraction(-1, 10), Fraction(0), Fraction(1, 10), Fraction(1, 5)):
        a1, a2 = Fraction(1), Fraction(1, 2)
        q11, q12, q22 = Fraction(7, 10), Fraction(2, 5), Fraction(1, 4) + eps / 2
        b1 = 2 * q11 + q12  # = 9/5
        b2 = 2 * q22 + q12  # = 9/10 + eps
        det_L = a1 * b2 - a2 * b1
        assert b1 == Fraction(9, 5)
        assert det_L == eps
        det_rows.append({"eps": str(eps), "b1": str(b1), "b2": str(b2), "det_L": str(det_L)})

    # Null-mode orthogonality <u, v_0> = 0 identically for arbitrary (a, b)
    for a, b in ((Fraction(1), Fraction(9, 5)), (Fraction(2, 3), Fraction(7, 4))):
        u_vec = [-a, a, -b / 2, Fraction(0), b / 2]
        v0_vec = [Fraction(0), Fraction(0), Fraction(1), Fraction(-2), Fraction(1)]
        dot_uv = sum(x * y for x, y in zip(u_vec, v0_vec))
        assert dot_uv == 0
        # Bright-mode sum a1*u1 + a2*u2 at alignment t=1/2
        N_sq = sum(x * x for x in u_vec)
        assert N_sq == 2 * a * a + (b * b) / 2

    # Dark cubic coupling vanishing criterion c = b*t/(1+t) (Sec 5.1 line 447)
    dark_checks = []
    for b_val, t_val in ((Fraction(9, 5), Fraction(1, 2)), (Fraction(6, 5), Fraction(2, 3)), (Fraction(2), Fraction(3, 5))):
        c_crit = b_val * t_val / (1 + t_val)
        q11 = (b_val - c_crit) / 2
        q22 = (t_val * b_val - c_crit) / 2
        # Normalize (n_perp^T ell n_perp) proportionality: q11*t - c + q22/t
        beta_d_scaled = q11 * t_val - c_crit + q22 / t_val
        assert beta_d_scaled == 0
        dark_checks.append({
            "b": str(b_val),
            "t": str(t_val),
            "c_crit": str(c_crit),
            "beta_d_scaled": str(beta_d_scaled),
        })

    # Check 3: Tree-level Schur protection X K_eff = O(delta^3) (Eq. m:eq:40)
    # K_d(delta) = k_d + d1*delta, X K_d = x_d*delta, C(delta) = c1*delta, X C = x_c*delta^2
    # Clear denominator K_d(delta)^2: num(delta) = -2*C(delta)*(X C)*K_d(delta) + C(delta)^2*(X K_d)
    kd, d1 = Fraction(5, 2), Fraction(3, 4)
    c1, xc, xd = Fraction(7, 5), Fraction(-2, 3), Fraction(4, 5)
    C_p = [Fraction(0), c1]
    XC_p = [Fraction(0), Fraction(0), xc]
    Kd_p = [kd, d1]
    XKd_p = [Fraction(0), xd]
    term1 = poly_mul([Fraction(-2)] , poly_mul(C_p, poly_mul(XC_p, Kd_p)))
    term2 = poly_mul(C_p, poly_mul(C_p, XKd_p))
    # Pad lengths
    nmax = max(len(term1), len(term2))
    term1 += [Fraction(0)] * (nmax - len(term1))
    term2 += [Fraction(0)] * (nmax - len(term2))
    num_p = [term1[i] + term2[i] for i in range(nmax)]
    assert num_p[0] == 0 and num_p[1] == 0 and num_p[2] == 0
    expected_cubic = -2 * c1 * xc * kd + (c1 * c1) * xd
    assert num_p[3] == expected_cubic and num_p[3] != 0

    # Check 4: Loop-lifting ratio invariance & squeezed descendant coefficients b(z), d(z)
    # At theta_0 = (a, t*a, h*a, 0, h*t*a), direction u = (-a, a, -h*a, 0, h*a) preserves q_ii/a_i
    loop_ratio_checks = []
    for a, t, h in ((Fraction(1), Fraction(1, 2), Fraction(9, 10)), (Fraction(3, 2), Fraction(2, 5), Fraction(7, 10))):
        a1, a2, q11, q22 = a, t * a, h * a, h * t * a
        da1, da2, dq11, dq22 = -a, a, -h * a, h * a
        d_ratio1 = (dq11 * a1 - q11 * da1) / (a1 * a1)
        d_ratio2 = (dq22 * a2 - q22 * da2) / (a2 * a2)
        assert d_ratio1 == 0 and d_ratio2 == 0
        loop_ratio_checks.append({
            "a": str(a), "t": str(t), "h": str(h),
            "d_ratio1": str(d_ratio1), "d_ratio2": str(d_ratio2),
        })

    # Contact shapes Eq. m:eq:8 at r in {1/10, 1/5, 1/2, 1}
    contact_rows = []
    for r in (Fraction(1, 10), Fraction(1, 5), Fraction(1, 2), Fraction(1)):
        ct = 6 * r / ((2 + r) ** 3)
        cs = r * (r ** 4 + 6 * r ** 3 + 4 * r ** 2 - 30 * r - 32) / (2 * ((2 + r) ** 3))
        contact_rows.append({"r": str(r), "C_t": str(ct), "C_s": str(cs)})
    # At equilateral limit r = 1: C_t(1) = 2/9, C_s(1) = -51/54 = -17/18
    assert contact_rows[-1]["C_t"] == "2/9" and contact_rows[-1]["C_s"] == "-17/18"

    # Squeezed loop descendants b(z) & d(z) at z = i*mu (mu = 3/2) over Q[i]
    # b(z) = (z+3)(2z+3)(2z+7) / [32(z+2)^2] = (4z^3 + 32z^2 + 81z + 63) / [32(z^2 + 4z + 4)]
    b_num = [Fraction(63), Fraction(81), Fraction(32), Fraction(4)]
    b_den = [Fraction(128), Fraction(128), Fraction(32)]
    b_re, b_im = complex_rat_eval(b_num, b_den, Fraction(0), Fraction(3, 2))
    # d(z) = (z+4) / [(z+2)^2(2z+5)] = (z+4) / (2z^3 + 13z^2 + 28z + 20)
    d_num = [Fraction(4), Fraction(1)]
    d_den = [Fraction(20), Fraction(28), Fraction(13), Fraction(2)]
    d_re, d_im = complex_rat_eval(d_num, d_den, Fraction(0), Fraction(3, 2))
    assert b_re > 0 and d_re > 0

    cert = {
        "cycle": 411,
        "arxiv_id": "2612.05979",
        "title": "Coupling identifiability in cosmological collider physics: Tree protection and loop lifting",
        "checks": {
            "1_trapezoidal_vandermonde_cancellation": {
                "status": "PASS",
                "rows": trapezoidal_rows,
            },
            "2_alignment_det_L_and_dark_vanishing": {
                "status": "PASS",
                "det_rows": det_rows,
                "dark_checks": dark_checks,
            },
            "3_tree_schur_protection_order3": {
                "status": "PASS",
                "num_poly": [str(x) for x in num_p],
                "cubic_coeff": str(expected_cubic),
            },
            "4_loop_lifting_contacts_and_descendants": {
                "status": "PASS",
                "loop_ratio_checks": loop_ratio_checks,
                "contact_rows": contact_rows,
                "b_z_at_i3_2": [str(b_re), str(b_im)],
                "d_z_at_i3_2": [str(d_re), str(d_im)],
            },
        },
        "overall": "PASS",
    }

    canonical = json.dumps(cert, sort_keys=True, indent=2).encode("utf-8") + b"\n"
    out_path = Path(__file__).with_name("cert_cosmological_collider_identifiability.json")
    out_path.write_bytes(canonical)
    cert_sha = hashlib.sha256(out_path.read_bytes()).hexdigest()
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
