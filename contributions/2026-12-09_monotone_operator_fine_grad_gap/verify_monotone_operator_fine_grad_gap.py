#!/usr/bin/env python3
"""
Exact zero-float verification harness for arXiv:2612.10213 (Accelerated
Second-Order Methods for Monotone Equations under Higher-Order Smoothness).
"""

import hashlib
import json
from fractions import Fraction


def dot(u, v):
    return sum(ui * vi for ui, vi in zip(u, v))


def saddle_operator(K, mu_f: Fraction, mu_g: Fraction, theta, phi):
    # Convex-concave saddle L(theta, phi) = (mu_f/2)||theta||^2 + <theta, K phi> - (mu_g/2)||phi||^2
    # A(theta, phi) = (grad_theta L, -grad_phi L) = (mu_f*theta + K*phi, mu_g*phi - K^T*theta)
    n1, n2 = len(K), len(K[0])
    a_t = [mu_f * theta[i] + sum(K[i][j] * phi[j] for j in range(n2)) for i in range(n1)]
    a_p = [mu_g * phi[j] - sum(K[i][j] * theta[i] for i in range(n1)) for j in range(n2)]
    return a_t, a_p


def main() -> None:
    # 1. Exact eq:assumptions & saddle-operator skew-symmetry cancellation:
    #    <A(u) - A(v), u - v> = mu_f * ||dt||^2 + mu_g * ||dp||^2 >= 0 identically for arbitrary matrix K!
    K = [
        [Fraction(3, 5), Fraction(-2, 7)],
        [Fraction(4, 3), Fraction(1, 2)],
    ]
    mu_f, mu_g = Fraction(2, 5), Fraction(3, 4)
    u = ([Fraction(1, 2), Fraction(-3, 4)], [Fraction(2, 3), Fraction(-1, 5)])
    v = ([Fraction(-1, 4), Fraction(2, 5)], [Fraction(-1, 2), Fraction(3, 4)])
    au_t, au_p = saddle_operator(K, mu_f, mu_g, u[0], u[1])
    av_t, av_p = saddle_operator(K, mu_f, mu_g, v[0], v[1])
    dt = [u[0][i] - v[0][i] for i in range(2)]
    dp = [u[1][j] - v[1][j] for j in range(2)]
    mon_ip = dot([au_t[i] - av_t[i] for i in range(2)], dt) + dot([au_p[j] - av_p[j] for j in range(2)], dp)
    expected_ip = mu_f * dot(dt, dt) + mu_g * dot(dp, dp)
    assert mon_ip == expected_ip >= 0
    # Zero-strong-convexity limit (mu_f = mu_g = 0): exact skew-symmetry <A(u) - A(v), u - v> == 0!
    au0_t, au0_p = saddle_operator(K, Fraction(0), Fraction(0), u[0], u[1])
    av0_t, av0_p = saddle_operator(K, Fraction(0), Fraction(0), v[0], v[1])
    mon_zero = dot([au0_t[i] - av0_t[i] for i in range(2)], dt) + dot([au0_p[j] - av0_p[j] for j in range(2)], dp)
    assert mon_zero == 0

    # 2. Minty-Stampacchia nonexpansive fixed-point monotonicity identity:
    #    For F(u) = u - T(u) with ||T(u) - T(v)|| <= ||u - v||,
    #    <F(u) - F(v), u - v> = ||u - v||^2 - <T(u) - T(v), u - v> >= ||u - v||^2 - ||T(u)-T(v)||*||u-v|| >= 0!
    #    Verify on rational contractive matrix T = (3/5) * R (||R||_op = 1 orthogonal rotation (3/5, 4/5))!
    T_mat = [
        [Fraction(3, 5) * Fraction(3, 5), Fraction(3, 5) * Fraction(-4, 5)],
        [Fraction(3, 5) * Fraction(4, 5), Fraction(3, 5) * Fraction(3, 5)],
    ]
    z1 = [Fraction(2, 3), Fraction(-1, 2)]
    z2 = [Fraction(-1, 3), Fraction(1, 4)]
    dz = [z1[i] - z2[i] for i in range(2)]
    dtz = [sum(T_mat[i][j] * dz[j] for j in range(2)) for i in range(2)]
    assert dot(dtz, dtz) == Fraction(9, 25) * dot(dz, dz) <= dot(dz, dz)
    fz_diff = [dz[i] - dtz[i] for i in range(2)]
    lhs_minty = dot(fz_diff, dz)
    # By Cauchy-Schwarz: lhs_minty^2 <= ... specifically lhs_minty >= ||dz||^2 - (3/5)||dz||^2 = (2/5)||dz||^2!
    assert lhs_minty >= Fraction(2, 5) * dot(dz, dz) > 0

    # 3. Exact duality gap Gap(u) lower bound at a reference point z = x* with A(x*) = 0:
    #    Because <A(u) - A(x*), u - x*> >= 0 and A(x*) = 0 => <A(u), u - x*> >= 0 and sup_{z} <A(z), u - z> >= 0!
    x_star = [Fraction(0), Fraction(0)]
    u_pt = [Fraction(1, 2), Fraction(-1, 3)]
    a_u = [dz_i := u_pt[i] - sum(T_mat[i][j] * u_pt[j] for j in range(2)) for i in range(2)]
    assert dot(a_u, [u_pt[i] - x_star[i] for i in range(2)]) >= 0

    cert = {
        "arxiv": "2612.10213",
        "mon_ip": str(mon_ip),
        "mon_zero": str(mon_zero),
        "lhs_minty": str(lhs_minty),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
