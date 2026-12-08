#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.10912 (Population Robustness under Local Tilts)."""

from fractions import Fraction
import hashlib


def abs_frac(x):
    return -x if x < 0 else x


def check_product_polarization():
    checks = 0
    samples = [
        ([Fraction(1, 2), Fraction(-3, 4), Fraction(2, 5)],
         [Fraction(2, 3), Fraction(1, 5), Fraction(-1, 2)],
         [Fraction(3, 5), Fraction(1, 3), Fraction(1, 15)]),
        ([Fraction(-1, 1), Fraction(4, 3), Fraction(0, 1), Fraction(1, 2)],
         [Fraction(1, 4), Fraction(-2, 3), Fraction(5, 6), Fraction(1, 3)],
         [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)]),
    ]
    for f_vals, g_vals, p_probs in samples:
        assert sum(p_probs) == 1
        n = len(f_vals)
        pn_fg = sum(f_vals[i] * g_vals[i] for i in range(n)) / n
        p_fg = sum(p_probs[i] * f_vals[i] * g_vals[i] for i in range(n))
        pn_f2 = sum(f_vals[i] ** 2 for i in range(n)) / n
        p_f2 = sum(p_probs[i] * (f_vals[i] ** 2) for i in range(n))
        pn_g2 = sum(g_vals[i] ** 2 for i in range(n)) / n
        p_g2 = sum(p_probs[i] * (g_vals[i] ** 2) for i in range(n))
        pn_s2 = sum((f_vals[i] + g_vals[i]) ** 2 for i in range(n)) / n
        p_s2 = sum(p_probs[i] * ((f_vals[i] + g_vals[i]) ** 2) for i in range(n))

        # Exact algebraic polarization: 2*(fg) = (f+g)^2 - f^2 - g^2
        assert pn_fg - p_fg == Fraction(1, 2) * ((pn_s2 - p_s2) - (pn_f2 - p_f2) - (pn_g2 - p_g2))
        lhs = abs_frac(pn_fg - p_fg)
        rhs = Fraction(1, 2) * (abs_frac(pn_s2 - p_s2) + abs_frac(pn_f2 - p_f2) + abs_frac(pn_g2 - p_g2))
        assert lhs <= rhs
        checks += 2
    return checks


def check_local_tilt_linear_response():
    checks = 0
    # 1D strongly convex quadratic loss: ell_theta(z) = (a*theta - z)^2 / 2
    # Exact population solution under tilt (1 + t*h(z)) with P[a^2] > 0
    z_pts = [Fraction(-2, 1), Fraction(0, 1), Fraction(1, 1), Fraction(3, 1)]
    weights = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 4), Fraction(1, 4)]
    h_vals = [Fraction(-1, 2), Fraction(1, 4), Fraction(1, 2), Fraction(-1, 3)]
    a = Fraction(2, 1)
    h0 = a * a  # Hessian H_0 = nabla^2 L_0(theta_0)
    theta_0 = sum(w * z for w, z in zip(weights, z_pts)) / a

    # Analytic influence functional nabla theta_0[h] = -H_0^{-1} P[h(Z) * a*(a*theta_0 - Z)]
    grad_j_h = sum(w * h * a * (a * theta_0 - z) for w, h, z in zip(weights, h_vals, z_pts))
    dtheta_h = -grad_j_h / h0

    for t in (Fraction(1, 10), Fraction(1, 20), Fraction(1, 50)):
        tilted_w = [w * (1 + t * h) for w, h in zip(weights, h_vals)]
        assert all(tw > 0 for tw in tilted_w)
        # Exact minimizer theta(t*h)
        theta_t = sum(tw * a * z for tw, z in zip(tilted_w, z_pts)) / (a * a * sum(tilted_w))
        p_h = sum(w * h for w, h in zip(weights, h_vals))
        # Exact residual expansion ratio check: |theta(t*h) - (theta_0 + t * dtheta_h)| <= |p_h * dtheta_h| * t^2 / (1 + t * p_h)
        exact_diff = abs_frac(theta_t - theta_0 - t * dtheta_h)
        denom = 1 + t * p_h
        bound = abs_frac(p_h * dtheta_h) * (t * t) / denom
        assert exact_diff == bound
        # Verify boundary quadratic gap L_h(theta) - L_h(theta(h)) = (lam/2)*(r/2)^2 = lam*r^2/8
        lam = a * a * denom
        for r in (Fraction(1, 2), Fraction(1, 1), Fraction(3, 2)):
            for sgn in (-1, 1):
                theta_b = theta_t + sgn * (r / 2)
                loss_b = sum(tw * Fraction(1, 2) * (a * theta_b - z) ** 2 for tw, z in zip(tilted_w, z_pts))
                loss_opt = sum(tw * Fraction(1, 2) * (a * theta_t - z) ** 2 for tw, z in zip(tilted_w, z_pts))
                assert loss_b - loss_opt == lam * (r * r) / 8
                checks += 1
        checks += 2
    return checks


def check_sign_subgradient_bound():
    checks = 0
    # Lemma: |sign(theta' - z) - sign(theta - z)| <= 2 * 1{theta <= z <= theta'}
    pts = [Fraction(-2, 1), Fraction(-1, 2), Fraction(0, 1), Fraction(3, 4), Fraction(2, 1)]
    for i in range(len(pts)):
        for j in range(i, len(pts)):
            th1, th2 = pts[i], pts[j]
            for z in pts:
                s1 = 1 if th1 > z else (-1 if th1 < z else 0)
                s2 = 1 if th2 > z else (-1 if th2 < z else 0)
                ind = 1 if (th1 <= z <= th2) else 0
                assert abs(s2 - s1) <= 2 * ind
                checks += 1
    return checks


def main():
    c1 = check_product_polarization()
    c2 = check_local_tilt_linear_response()
    c3 = check_sign_subgradient_bound()
    total = c1 + c2 + c3
    payload = f"2612.10912|c1={c1}|c2={c2}|c3={c3}|total={total}".encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
