"""Exact-Q verifier for arXiv:2612.09832 (Prox-SVRG snapshot linear convergence)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_rho_contraction_formula() -> dict:
    # Theorem thm:linear: rho = 1 / (mu * eta * m * (1 - 4*L*eta)) + 4*L*eta*(m + 1) / (m * (1 - 4*L*eta))
    # With eta = 1 / (20 * L) and m = ceil(100 * L / mu + 1):
    # At exact condition kappa = L/mu in {1, 2, 5, 10}, m = 100 * kappa + 1 => rho <= 1/2!
    L = Fraction(4, 1)
    eta = Fraction(1, 20) / L  # 1 / (20 * L)
    assert 4 * L * eta == Fraction(1, 5)
    denom_factor = 1 - 4 * L * eta
    assert denom_factor == Fraction(4, 5)

    rhos = {}
    for kappa in [1, 2, 5, 10]:
        mu = L / kappa
        m = 100 * kappa + 1
        term1 = Fraction(1) / (mu * eta * m * denom_factor)
        term2 = (4 * L * eta * (m + 1)) / (m * denom_factor)
        rho = term1 + term2
        # Check exact algebraic equality: term1 + term2 == (100*kappa + 100*kappa + 2) / (4*(100*kappa + 1)) == 1/2
        assert rho == Fraction(200 * kappa + 2, 4 * (100 * kappa + 1)) == Fraction(1, 2)
        rhos[f"kappa_{kappa}"] = str(rho)
    assert rhos["kappa_1"] == "1/2"
    return {"eta_L": "1/20", "rhos": rhos}


def check_one_step_prox_lyapunov() -> dict:
    # Exact 1D strongly-convex composite problem: f_i(x) = (x - a_i)^2 / 2, F(x) = sum f_i / n (L = 1), R(x) = lam * |x|
    # Note F(x) + R(x) on positive half-line with a = [1, 2, 3, 4] -> mean 5/2; for x >= 0, R'(x) = lam = 1/2
    # Optimal x* = mean(a) - lam = 2; grad F(x) = x - 5/2, e_k = v_k - grad F(x_k)
    a = [Fraction(1), Fraction(2), Fraction(3), Fraction(4)]
    lam = Fraction(1, 2)
    L = Fraction(1)
    eta = Fraction(1, 4)  # <= 1/(2L)
    x_star = Fraction(2, 1)
    w = Fraction(3, 1)
    x_k = Fraction(5, 2)

    def obj(x: Fraction) -> Fraction:
        return sum((x - ai) ** 2 / 2 for ai in a) / len(a) + lam * abs(x)

    def prox_l1(u: Fraction, step: Fraction) -> Fraction:
        thr = step * lam
        if u > thr:
            return u - thr
        if u < -thr:
            return u + thr
        return Fraction(0)

    h_star = obj(x_star)
    h_xk = obj(x_k) - h_star
    h_w = obj(w) - h_star
    grad_F_xk = sum(x_k - ai for ai in a) / len(a)
    grad_F_w = sum(w - ai for ai in a) / len(a)

    e_sq_sum = Fraction(0)
    D_next_sum = Fraction(0)
    h_next_sum = Fraction(0)
    for ai in a:
        v_k = (x_k - ai) - (w - ai) + grad_F_w
        e_k = v_k - grad_F_xk
        e_sq_sum += e_k * e_k
        x_next = prox_l1(x_k - eta * v_k, eta)
        D_next_sum += (x_next - x_star) ** 2
        h_next_sum += obj(x_next) - h_star

    E_e_sq = e_sq_sum / len(a)
    E_D_next = D_next_sum / len(a)
    E_h_next = h_next_sum / len(a)
    D_k = (x_k - x_star) ** 2
    assert E_e_sq <= 4 * L * (h_xk + h_w)
    assert E_D_next + 2 * eta * E_h_next <= D_k + 2 * (eta ** 2) * E_e_sq
    return {"E_e_sq": str(E_e_sq), "E_D_next": str(E_D_next), "D_k": str(D_k)}


def check_prox_gradient_mapping_and_sparse_prob() -> dict:
    # G_eta(x) = (x - prox_{eta R}(x - eta grad F(x))) / eta; at x* = 2, G_eta(x*) == 0
    eta = Fraction(1, 4)
    lam = Fraction(1, 2)
    x_star = Fraction(2, 1)
    grad_at_star = x_star - Fraction(5, 2)  # -1/2
    u = x_star - eta * grad_at_star      # 2 - 1/4 * (-1/2) = 17/8
    prox_u = u - eta * lam                 # 17/8 - 1/8 = 2
    G_star = (x_star - prox_u) / eta
    assert G_star == 0

    # Sparse activation bound min(1, eta^2 * E[e_j^2] / M_j^2)
    M_j = Fraction(1, 5)
    e_j_sq = Fraction(1, 4)
    prob_bound = min(Fraction(1), (eta ** 2 * e_j_sq) / (M_j ** 2))
    assert prob_bound == Fraction(25, 64) < 1
    return {"G_at_opt": str(G_star), "sparse_prob_bound": str(prob_bound)}


def main() -> None:
    results = {
        "paper": "arXiv:2612.09832",
        "check_1_rho_contraction": check_rho_contraction_formula(),
        "check_2_one_step_lyapunov": check_one_step_prox_lyapunov(),
        "check_3_prox_map_and_sparsity": check_prox_gradient_mapping_and_sparse_prob(),
    }
    cert = hashlib.sha256(json.dumps(results, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(results, indent=2, sort_keys=True))
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
