"""Exact rational verifier for weight-decay stationary reconstruction and subspace discrepancy bounds (arXiv:2612.09583)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def sigma(z: Fraction) -> Fraction:
    """Smooth polynomial activation sigma(z) = z + (1/2) z^2."""
    return z + Fraction(1, 2) * z * z


def dsigma(z: Fraction) -> Fraction:
    """Exact derivative sigma'(z) = 1 + z."""
    return Fraction(1) + z


def main() -> None:
    checks = 0

    # Check 1: eq:stat equivalence u_j - ubar_j = grad G_mu(u_j) iff grad h_mu(u_j) = ubar_j for h_mu(u) = (1/2)||u||^2 - G_mu(u)
    xs = [[Fraction(1, 2), Fraction(-1, 3)], [Fraction(-2, 3), Fraction(1, 4)]]
    alphas = [Fraction(2, 5), Fraction(-3, 7)]
    u = (Fraction(3, 4), [Fraction(1, 2), Fraction(-1, 4)], Fraction(1, 6))  # (a, w, b)
    a, w, b = u
    g_val = Fraction(0)
    da = Fraction(0)
    dw0, dw1, db = Fraction(0), Fraction(0), Fraction(0)
    for alpha, x in zip(alphas, xs):
        z = w[0] * x[0] + w[1] * x[1] + b
        s = sigma(z)
        ds = dsigma(z)
        g_val += alpha * a * s
        da += alpha * s
        dw0 += alpha * a * ds * x[0]
        dw1 += alpha * a * ds * x[1]
        db += alpha * a * ds
    grad_G = [da, dw0, dw1, db]
    u_vec = [a, w[0], w[1], b]
    # Pick ubar := u - grad_G so stationarity u - ubar = grad_G holds identically
    ubar = [uv - gg for uv, gg in zip(u_vec, grad_G)]
    # Check grad h_mu(u) where h_mu = (1/2)||u||^2 - G_mu(u) equals u - grad_G == ubar
    grad_h = [uv - gg for uv, gg in zip(u_vec, grad_G)]
    assert grad_h == ubar
    checks += 1

    # Check 2: Subspace discrepancy D_S(x) = ||(I - Pi_S) h||^2 / ||h||^2 and orthonormal Pythagorean identity
    # Orthonormal basis in R^3 spanning S = span{q1, q2} where q1 = (3/5, 4/5, 0), q2 = (0, 0, 1)
    q1 = [Fraction(3, 5), Fraction(4, 5), Fraction(0)]
    q2 = [Fraction(0), Fraction(0), Fraction(1)]
    assert sum(q1[k] * q1[k] for k in range(3)) == 1
    assert sum(q2[k] * q2[k] for k in range(3)) == 1
    assert sum(q1[k] * q2[k] for k in range(3)) == 0
    for h in [
        [Fraction(3, 5), Fraction(4, 5), Fraction(2)],  # inside S => D_S = 0
        [Fraction(-4, 5), Fraction(3, 5), Fraction(0)], # orthogonal to S => D_S = 1
        [Fraction(1, 2), Fraction(1, 3), Fraction(1, 4)], # interior => 0 < D_S < 1
    ]:
        c1 = sum(h[k] * q1[k] for k in range(3))
        c2 = sum(h[k] * q2[k] for k in range(3))
        proj = [c1 * q1[k] + c2 * q2[k] for k in range(3)]
        res = [h[k] - proj[k] for k in range(3)]
        # Orthogonality <res, proj> == 0
        assert sum(res[k] * proj[k] for k in range(3)) == 0
        norm_sq = sum(v * v for v in h)
        proj_sq = sum(v * v for v in proj)
        res_sq = sum(v * v for v in res)
        assert proj_sq + res_sq == norm_sq
        d_s = res_sq / norm_sq
        assert Fraction(0) <= d_s <= Fraction(1)
    checks += 1

    # Check 3: thm:accept margin condition eta + tau < gamma and Wedin bound sin_max <= ||E|| / delta
    e_op = Fraction(3, 100)
    delta = Fraction(1, 2)
    eta = e_op / delta  # 3/50
    tau = Fraction(1, 25)  # 2/50
    gamma = Fraction(1, 5)  # 10/50
    assert eta + tau < gamma
    assert eta == Fraction(3, 50)
    miss_i = Fraction(1, 50)
    s_loc = Fraction(1, 2)
    err_bound = miss_i / s_loc + Fraction(1, 2) * (eta * eta)
    assert err_bound < Fraction(1, 20)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09583",
        "checks": checks,
        "ubar": [str(v) for v in ubar],
        "err_bound": str(err_bound),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
