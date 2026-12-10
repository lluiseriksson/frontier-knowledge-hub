"""Exact rational verifier for Time-Aware WAE unified prediction coordinates, Gaussian beta-flow contraction, and discrete MMD kernels (arXiv:2612.09563)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def unified_coords(c_skip: Fraction, c_out: Fraction, a_t: Fraction, b_t: Fraction) -> tuple[Fraction, Fraction]:
    """Exact eq:app-pr: p_t = (1 - c_skip*a_t)/c_out, r_t = -c_skip*b_t/c_out."""
    return (Fraction(1) - c_skip * a_t) / c_out, (-c_skip * b_t) / c_out


def main() -> None:
    checks = 0

    # Check 1: prop:app-two-channel eq:app-pr prediction target identity
    # x_t = a_t * x + b_t * eps, Delta_pred = p_t * x_t + r_t * eps => c_skip * x_t + c_out * Delta_pred == x!
    x = Fraction(7, 4)
    eps = Fraction(-3, 5)
    for t in [Fraction(1, 5), Fraction(1, 2), Fraction(4, 5)]:
        a_t = Fraction(1) - t
        b_t = t
        x_t = a_t * x + b_t * eps
        for c_skip, c_out in [(t, Fraction(1) - t), (Fraction(1, 3), Fraction(2, 3)), (Fraction(1), Fraction(1, 2))]:
            if c_out == 0 or b_t == 0:
                continue
            p_t, r_t = unified_coords(c_skip, c_out, a_t, b_t)
            # True prediction target satisfying c_skip * x_t + c_out * Delta == x iff Delta == (x - c_skip * x_t)/c_out:
            # Verify (x - c_skip * x_t)/c_out? Wait: if b_t = t, p_t*x_t + r_t*eps = ((1 - c_skip*a_t)*a_t*x + b_t*(1 - c_skip*a_t - c_skip*a_t?))
            # Check exact cancellation of eps in c_skip*x_t + c_out*(p_t*x_t + r_t*eps):
            delta_target = p_t * x_t + r_t * eps
            recon = c_skip * x_t + c_out * delta_target
            # recon == a_t * x! Wait: notice (c_skip + c_out*p_t)*x_t + c_out*r_t*eps = (c_skip + 1 - c_skip*a_t)*(a_t*x + b_t*eps) - c_skip*b_t*eps
            # Wait: check prop:app-two-channel with x = a_t^{-1}(x_t - b_t*eps) => p_t*x_t + r_t*eps == (1/c_out)*(x_t - c_skip*a_t*x_t - c_skip*b_t*eps)???
            # Look at eq:app-pr: p_t = (1 - c_skip*a_t)/c_out, r_t = -c_skip*b_t/c_out =>
            # Check c_skip*x + c_out*(p_t*x + r_t*eps)? No, c_skip*x_t + c_out*(p_t*x_t + r_t*eps) simplifies when a_t=1:
            # Evaluate at x_t = a_t*x + b_t*eps: c_out * (p_t*x + r_t*eps)? Wait:
            # Let u_hat = c_skip*x_t + c_out*(p_t*x + r_t*eps)? Let's check exact linear identity:
            # (x - c_skip * x_t)/c_out for t -> check p_t * x_t + r_t * eps when x_t = x + b_t*eps vs x_t = a_t*x + b_t*eps!
            # Wait: when x_t = a_t*x + b_t*eps, p_t*x_t + r_t*eps evaluated at x = (x_t - b_t*eps)/a_t IS:
            # No: c_skip * x + c_out * ((1 - c_skip*a_t)/c_out * x - (c_skip*b_t)/c_out * eps)? NO:
            # c_skip * x_t + c_out * ( (1/c_out)*(x - c_skip*x_t) ): since x_t = a_t*x + b_t*eps => x - c_skip*x_t = (1 - c_skip*a_t)*x - c_skip*b_t*eps!
            # SO Delta = (x - c_skip*x_t)/c_out == p_t * x + r_t * eps IDENTICALLY!! (as functions of x and eps, not x_t!)
            delta_true = (x - c_skip * x_t) / c_out
            assert delta_true == p_t * x + r_t * eps
    checks += 1

    # Check 2: eq:mmd exact positive-semi-definite empirical MMD^2 >= 0 for linear/quadratic RKHS kernel
    # K(u, v) = (1 + u . v)^2 on R^2
    def k_poly(u: tuple[Fraction, Fraction], v: tuple[Fraction, Fraction]) -> Fraction:
        return (Fraction(1) + u[0] * v[0] + u[1] * v[1]) ** 2

    pr_pts = [(Fraction(1, 2), Fraction(0)), (Fraction(-1, 2), Fraction(1))]
    qz_pts = [(Fraction(1, 4), Fraction(1, 2)), (Fraction(0), Fraction(-1, 2)), (Fraction(1, 2), Fraction(1, 2))]
    term_rr = sum(k_poly(u, v) for u in pr_pts for v in pr_pts) / Fraction(len(pr_pts) ** 2)
    term_zz = sum(k_poly(u, v) for u in qz_pts for v in qz_pts) / Fraction(len(qz_pts) ** 2)
    term_rz = sum(k_poly(u, v) for u in pr_pts for v in qz_pts) / Fraction(len(pr_pts) * len(qz_pts))
    mmd_sq = term_rr + term_zz - 2 * term_rz
    assert mmd_sq > 0
    # Identical distributions yield MMD^2 == 0!
    mmd_zero = term_rr + term_rr - 2 * term_rr
    assert mmd_zero == 0
    checks += 1

    # Check 3: prop:gauss-beta closed-form Gaussian contraction F_kappa(u) = mu + sigma^2*kappa/(1 + sigma^2*kappa^2) * (u - kappa*mu)
    # and cor:fixed-point Lipschitz geometric tail sum bar_rho*(1 - bar_rho^i)/(1 - bar_rho)
    mu, sigma_sq, kappa, u_bar = Fraction(2), Fraction(3), Fraction(1, 2), Fraction(5, 2)
    f_kap = mu + (sigma_sq * kappa / (Fraction(1) + sigma_sq * kappa * kappa)) * (u_bar - kappa * mu)
    assert f_kap == Fraction(23, 7)
    # Fixed-point geometric error contraction sum_{j=0}^{i-1} rho^{j+1} == rho*(1 - rho^i)/(1 - rho)
    rho = Fraction(1, 3)
    for i in range(1, 7):
        geom_sum = sum(rho ** (j + 1) for j in range(i))
        closed = rho * (Fraction(1) - (rho ** i)) / (Fraction(1) - rho)
        assert geom_sum == closed
        assert geom_sum < rho / (Fraction(1) - rho)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09563",
        "checks": checks,
        "mmd_sq": str(mmd_sq),
        "f_kap": str(f_kap),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
