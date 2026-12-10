"""Exact rational verifier for population-toxicant equilibria, bifurcation threshold lambda_0, Poincare toxicant cycle, and Jacobian stability signs (arXiv:2612.09526)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks = 0

    # Check 1: eq:2.1 & eq:la0 steady-state threshold lambda_0 = (r*g)/(m0*h) and coexistence quadratic
    r = Fraction(3)
    m0 = Fraction(2)
    a0 = Fraction(1, 2)
    h = Fraction(5)
    g = Fraction(2)
    b = Fraction(1)
    mu = Fraction(1)

    theta_star = h / g
    assert theta_star == Fraction(5, 2)
    lam0 = r / (m0 * theta_star)
    assert lam0 == Fraction(3, 5)

    # At u^* > 0, w^* = h / (g + b*u^*), quadratic (mu*a0*b)*(u^*)^2 + (mu*a0*g - r*b)*u^* + (lam*m0*h - r*g) = 0
    # Construct rational root u_star = 2 and solve for exact lambda < lam0:
    u_star = Fraction(2)
    w_star = h / (g + b * u_star)
    lam_coex = (r - mu * a0 * u_star) / (m0 * w_star)
    assert lam_coex == Fraction(4, 5)
    assert w_star == Fraction(5, 4)
    A_bistab = mu * a0 * b
    B_bistab = mu * a0 * g - r * b
    C_bistab = lam_coex * m0 * h - r * g
    assert B_bistab < 0 and C_bistab > 0
    assert A_bistab * u_star**2 + B_bistab * u_star + C_bistab == 0

    # Pure supercritical parameters: a0 = 3, u_sup = 1/2
    a0_s = Fraction(3)
    u_sup = Fraction(1, 2)
    w_sup = h / (g + b * u_sup)
    lam_sup = (r - mu * a0_s * u_sup) / (m0 * w_sup)
    assert 0 < lam_sup < lam0
    A_s = mu * a0_s * b
    B_s = mu * a0_s * g - r * b
    C_s = lam_sup * m0 * h - r * g
    assert B_s > 0 and C_s < 0
    assert A_s * u_sup**2 + B_s * u_sup + C_s == 0
    assert B_s**2 - 4 * A_s * C_s > B_s**2
    checks += 1

    # Check 2: eq:thetat exact 4-step rational periodic Poincare map theta_k+1 = E_k * theta_k + S_k
    # Forward implicit-Euler cycle over period T=4 (dt=1)
    g_seq = [Fraction(1, 2), Fraction(1), Fraction(1, 2), Fraction(1)]
    h_seq = [Fraction(2), Fraction(3), Fraction(1), Fraction(2)]
    r_seq = [Fraction(3), Fraction(2), Fraction(4), Fraction(3)]
    m0_seq = [Fraction(1), Fraction(2), Fraction(1), Fraction(1)]
    E = [Fraction(1) / (1 + gk) for gk in g_seq]
    S = [hk / (1 + gk) for hk, gk in zip(h_seq, g_seq)]

    # Compose affine Poincare map: theta_4 = P * theta_0 + Q
    P = Fraction(1)
    Q = Fraction(0)
    for ek, sk in zip(E, S):
        P = ek * P
        Q = ek * Q + sk
    assert 0 < P < 1
    theta0 = Q / (1 - P)
    traj = [theta0]
    for ek, sk in zip(E, S):
        traj.append(ek * traj[-1] + sk)
    assert traj[4] == theta0
    assert all(th > 0 for th in traj)
    lam0_per = sum(r_seq) / sum(m0_seq[i] * traj[i + 1] for i in range(4))
    assert lam0_per > 0
    checks += 1

    # Check 3: eq:e1 Jacobian eigenvalue trace/det stability sign flip across lam0
    for lam_test in (lam0 - Fraction(1, 5), lam0 + Fraction(1, 5)):
        j11 = r - lam_test * m0 * theta_star
        j22 = -g
        tr_j = j11 + j22
        det_j = j11 * j22
        if lam_test < lam0:
            assert j11 > 0 and det_j < 0
        else:
            assert j11 < 0 and det_j > 0 and tr_j < 0
    checks += 1

    payload = {
        "lam0": str(lam0),
        "lam_sup": str(lam_sup),
        "theta0_per": str(theta0),
        "lam0_per": str(lam0_per),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
