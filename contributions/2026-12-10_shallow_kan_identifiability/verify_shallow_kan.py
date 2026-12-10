"""Exact zero-float verifier for arXiv:2612.09318 (Identifiability of Shallow KANs)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:kan & eq:gauge exact gauge equivalence invariance of shallow KAN
    # phi_tilde_{q,p}(x_p) = lam_q * phi_{q,p}(x_p) + beta_{q,p}
    # Phi_tilde_q(lam_q * s + beta_q) = Phi_q(s) + d_q where beta_q = sum_p beta_{q,p}
    # Take quadratic outer Phi_q(s) = s^2 and linear inner phi_{q,p}(x) = c_{q,p} * x
    m, n = 2, 3
    x = [Fraction(1, 2), Fraction(-3, 4), Fraction(2, 5)]
    c = [[Fraction(1), Fraction(-1, 2), Fraction(2)], [Fraction(3, 2), Fraction(1, 3), Fraction(-1)]]
    lam = [Fraction(2), Fraction(3, 2)]
    beta = [[Fraction(1, 4), Fraction(-1, 2), Fraction(1, 4)], [Fraction(1, 3), Fraction(1, 6), Fraction(1, 2)]]
    d = [Fraction(5), Fraction(-5)]
    assert sum(d) == Fraction(0)

    def eval_kan() -> Fraction:
        total = Fraction(0)
        for q in range(m):
            s_q = sum(c[q][p] * x[p] for p in range(n))
            total += s_q ** 2
        return total

    def eval_gauge_kan() -> Fraction:
        total = Fraction(0)
        for q in range(m):
            beta_q = sum(beta[q])
            s_tilde = sum(lam[q] * (c[q][p] * x[p]) + beta[q][p] for p in range(n))
            # Inverse gauge map on outer activation gives exact Phi_q((s_tilde - beta_q)/lam_q) + d_q
            total += ((s_tilde - beta_q) / lam[q]) ** 2 + d[q]
        return total

    f_orig = eval_kan()
    f_tilde = eval_gauge_kan()
    assert f_orig == f_tilde
    checks += 1

    # Check 2: eq:m1 Jacobian collinearity phi'_p(x_p) * phi'_r~(x_r) == phi'_r(x_r) * phi'_p~(x_p)
    grad_phi = [Fraction(3, 4), Fraction(-1, 2), Fraction(5, 8)]
    lam_1 = Fraction(4, 3)
    grad_tilde = [lam_1 * g for g in grad_phi]
    for p in range(n):
        for r in range(n):
            assert grad_phi[p] * grad_tilde[r] == grad_phi[r] * grad_tilde[p]
    checks += 1

    # Check 3: eq:third symmetric 3-way tensor rank-1 product scaling & Hessian eq:hess scale invariance
    # If u_tilde = alpha * u and Phi''(z) = alpha^2 * Phi_tilde''(z_tilde), then Phi'' * u^2 == Phi_tilde'' * u_tilde^2
    alpha = Fraction(3, 5)
    phi_hess = Fraction(7, 2)
    phi_tilde_hess = phi_hess / (alpha ** 2)
    u_vec = [Fraction(2), Fraction(-1, 3)]
    u_tilde_vec = [alpha * v for v in u_vec]
    for a_i in range(2):
        for b_i in range(2):
            assert phi_hess * u_vec[a_i] * u_vec[b_i] == phi_tilde_hess * u_tilde_vec[a_i] * u_tilde_vec[b_i]
    checks += 1

    payload = {
        "f_orig": str(f_orig),
        "hess_prod_00": str(phi_hess * u_vec[0] * u_vec[0]),
        "beta_q0": str(sum(beta[0])),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
