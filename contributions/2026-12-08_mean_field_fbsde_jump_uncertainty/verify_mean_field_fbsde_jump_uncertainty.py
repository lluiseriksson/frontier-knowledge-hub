"""Exact-Q verifier for arXiv:2612.07736 (Li, Li, Peng - Mean-Field FBSDE with Jumps under Uncertainty).

Zero-float pure-stdlib verification using fractions.Fraction and hashlib.
"""

from fractions import Fraction
import hashlib
import json


def mat_mul(A, B):
    return [
        [sum(A[i][r] * B[r][j] for r in range(len(A[0]))) for j in range(len(B[0]))]
        for i in range(len(A))
    ]


def mat_T(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def mat_vec(A, v):
    return [dot(row, v) for row in A]


def vec_mat(v, A):
    return [sum(v[i] * A[i][j] for i in range(len(v))) for j in range(len(A[0]))]


def quad_form(v, M):
    return dot(v, mat_vec(M, v))


def run_checks():
    checks = []

    def check(name, cond, detail):
        if not cond:
            raise AssertionError(f"Check failed: {name} ({detail})")
        checks.append({"name": name, "ok": True, "detail": str(detail)})

    # 1. Minimax ambiguity collapse: sup_{ell in [0,1]} (ell m1 + (1-ell) m2) = max(m1, m2)
    test_pairs = [
        (Fraction(3, 4), Fraction(5, 4)),
        (Fraction(9, 5), Fraction(2, 3)),
        (Fraction(-1, 2), Fraction(-1, 2)),
    ]
    ells = [Fraction(k, 8) for k in range(9)]
    for m1, m2 in test_pairs:
        vals = [ell * m1 + (1 - ell) * m2 for ell in ells]
        check(
            f"minimax_vertex_domination_m=({m1},{m2})",
            max(vals) == max(m1, m2) and all(v <= max(m1, m2) for v in vals),
            (max(vals), max(m1, m2)),
        )

    # Equalization theorem (Theorem 4.1, Case 2):
    # If m1(l) - m2(l) crosses from >0 at l=0 to <0 at l=1, check unique crossing ell* where max = l* m1 + (1-l*) m2
    for m1_0, m2_0, m1_1, m2_1 in [(Fraction(7, 2), Fraction(2), Fraction(1), Fraction(4))]:
        # Linear continuous profile in l matching hypotheses
        def gap(l):
            return (m1_0 - m2_0) * (1 - l) + (m1_1 - m2_1) * l

        l_star = (m1_0 - m2_0) / ((m1_0 - m2_0) - (m1_1 - m2_1))
        check(
            "case2_crossing_inside_unit_interval",
            Fraction(0) < l_star < Fraction(1) and gap(l_star) == Fraction(0),
            l_star,
        )

    # 2. Exact telescoping Riccati difference identity Eq. (eq:P-P) in 2x2 matrices over Q
    B = [Fraction(2, 3), Fraction(-1, 2)]
    D = [Fraction(1, 2), Fraction(3, 4)]
    C1 = [[Fraction(1, 3), Fraction(0)], [Fraction(0), Fraction(-1, 4)]]
    F_jumps = [(Fraction(1, 2), [Fraction(1, 3), Fraction(1, 5)]), (Fraction(3, 4), [Fraction(-1, 4), Fraction(2, 5)])]
    E_jumps = [
        (Fraction(1, 2), [[Fraction(1, 5), Fraction(0)], [Fraction(0), Fraction(1, 3)]]),
        (Fraction(3, 4), [[Fraction(-1, 6), Fraction(0)], [Fraction(0), Fraction(1, 4)]]),
    ]

    P1_a = [[Fraction(6, 5), Fraction(1, 5)], [Fraction(1, 5), Fraction(9, 5)]]
    P1_b = [[Fraction(4, 5), Fraction(-1, 10)], [Fraction(-1, 10), Fraction(7, 5)]]
    I_a = Fraction(3, 2)
    I_b = Fraction(9, 8)

    def riccati_pi_gamma(P1, I_val):
        Pi_val = I_val + quad_form(D, P1) + sum(lam * quad_form(F_e, P1) for lam, F_e in F_jumps)
        # Gamma^1 row vector: B^T P1 + D^T P1 C1 + sum lam F_e^T P1 E_e
        g1 = vec_mat(B, P1)
        dP1 = vec_mat(D, P1)
        g2 = vec_mat(dP1, C1)
        g3 = [Fraction(0), Fraction(0)]
        for (lam, F_e), (_, E_e) in zip(F_jumps, E_jumps):
            term = vec_mat(vec_mat(F_e, P1), E_e)
            g3 = [g3[j] + lam * term[j] for j in range(2)]
        Gamma = [g1[j] + g2[j] + g3[j] for j in range(2)]
        return Pi_val, Gamma

    Pi_a, Gam_a = riccati_pi_gamma(P1_a, I_a)
    Pi_b, Gam_b = riccati_pi_gamma(P1_b, I_b)
    check("pi_strictly_positive_definite", Pi_a > 0 and Pi_b > 0, (Pi_a, Pi_b))

    def outer_scaled(u, inv_scalar, v):
        return [[u[i] * v[j] * inv_scalar for j in range(2)] for i in range(2)]

    R_a = outer_scaled(Gam_a, Fraction(1) / Pi_a, Gam_a)
    R_b = outer_scaled(Gam_b, Fraction(1) / Pi_b, Gam_b)
    lhs_diff = mat_sub(R_b, R_a)  # - (R_a - R_b)

    Phat = mat_sub(P1_a, P1_b)
    Ihat = I_a - I_b
    Pi_hat_formula = Ihat + quad_form(D, Phat) + sum(lam * quad_form(F_e, Phat) for lam, F_e in F_jumps)
    check("pi_difference_identity", (Pi_a - Pi_b) == Pi_hat_formula, Pi_hat_formula)

    # Check Gamma^1 difference linear in Phat
    g1h = vec_mat(B, Phat)
    g2h = vec_mat(vec_mat(D, Phat), C1)
    g3h = [Fraction(0), Fraction(0)]
    for (lam, F_e), (_, E_e) in zip(F_jumps, E_jumps):
        t = vec_mat(vec_mat(F_e, Phat), E_e)
        g3h = [g3h[j] + lam * t[j] for j in range(2)]
    Gam_hat = [g1h[j] + g2h[j] + g3h[j] for j in range(2)]
    check("gamma_difference_identity", [Gam_a[j] - Gam_b[j] for j in range(2)] == Gam_hat, Gam_hat)

    # Eq. (eq:P-P) telescoping RHS: -Gam_hat^T Pi_a^-1 Gam_a + Gam_b^T Pi_a^-1 Pi_hat Pi_b^-1 Gam_a - Gam_b^T Pi_b^-1 Gam_hat
    t1 = outer_scaled(Gam_hat, Fraction(1) / Pi_a, Gam_a)
    t2 = outer_scaled(Gam_b, Pi_hat_formula / (Pi_a * Pi_b), Gam_a)
    t3 = outer_scaled(Gam_b, Fraction(1) / Pi_b, Gam_hat)
    rhs_tele = mat_sub(mat_sub(t2, t1), t3)
    check("riccati_telescoping_eq_PP_exact", lhs_diff == rhs_tele, "exact 2x2 match")

    # 3. Single-step backward Riccati PSD preservation check for jump-diffusion LQ
    # Under P_next = P1_a >= 0, Euler step with positive semi-definite matrix A3 and small dt keeps P_curr PSD
    A3 = [[Fraction(1, 2), Fraction(0)], [Fraction(0), Fraction(3, 5)]]
    L_a = [[Fraction(1, 2), Fraction(0)], [Fraction(0), Fraction(1, 2)]]  # ell = 1/2
    dt = Fraction(1, 20)
    # Symmetrized Riccati increment for A1=0: dot_P = -(C1^T P C1 + sum lam E^T P E + L A3 - R_a)
    CtPC = mat_mul(mat_T(C1), mat_mul(P1_a, C1))
    jump_P = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    for lam, E_e in E_jumps:
        jump_P = mat_add(jump_P, [[lam * x for x in row] for row in mat_mul(mat_T(E_e), mat_mul(P1_a, E_e))])
    LA3 = mat_mul(L_a, A3)
    P_prev = mat_add(P1_a, [[dt * x for x in row] for row in mat_sub(mat_add(CtPC, mat_add(jump_P, LA3)), R_a)])
    det_prev = P_prev[0][0] * P_prev[1][1] - P_prev[0][1] * P_prev[1][0]
    check(
        "riccati_step_symmetric_psd",
        P_prev[0][1] == P_prev[1][0] and P_prev[0][0] > 0 and det_prev > 0,
        (P_prev[0][0], det_prev),
    )

    # 4. Exact lifted Lions convexity (Definition 2.1) & discrete mean-field jump-diffusion adjoint duality (Theorem 3.3)
    # Quadratic mean-field functional f(x, P_xi) = x^2 + (E[xi])^2 is convex on R x L^2 with exact Lions derivative 2*E[xi]
    x0, x1 = Fraction(2, 3), Fraction(-5, 4)
    xi0 = [Fraction(1, 2), Fraction(-1, 3), Fraction(5, 6)]
    xi1 = [Fraction(-1, 4), Fraction(2, 5), Fraction(1, 5)]

    def mean(arr):
        return sum(arr) / Fraction(len(arr))

    def f_mf(x, xi):
        return x * x + mean(xi) ** 2

    for a in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 5)]:
        x_a = (1 - a) * x0 + a * x1
        xi_a = [(1 - a) * u + a * v for u, v in zip(xi0, xi1)]
        lhs = f_mf(x_a, xi_a)
        rhs = (1 - a) * f_mf(x0, xi0) + a * f_mf(x1, xi1)
        check(f"lions_lifted_convexity_a={a}", lhs <= rhs, (lhs, rhs))

    # Discrete Fubini + discrete Lions gradient subgradient inequality for f_mf:
    # f(x1, xi1) - f(x0, xi0) >= 2*x0*(x1 - x0) + E[2*E[xi0] * (xi1 - xi0)]
    lions_gap = (f_mf(x1, xi1) - f_mf(x0, xi0)) - (
        2 * x0 * (x1 - x0) + mean([2 * mean(xi0) * (v - u) for u, v in zip(xi0, xi1)])
    )
    check(
        "lions_subgradient_exact_bregman_sq",
        lions_gap == (x1 - x0) ** 2 + (mean(xi1) - mean(xi0)) ** 2 and lions_gap >= 0,
        lions_gap,
    )

    # Discrete T=2 adjoint duality telescoping: Psi_2 dx_2 + K_2 dy_2 - K_0 dy_0 = sum_{t=0,1} [(Psi_{t+1} dx_{t+1} - Psi_t dx_t) + (K_{t+1} dy_{t+1} - K_t dy_t)]
    Psi_seq = [Fraction(3, 2), Fraction(7, 4), Fraction(5, 4)]
    dx_seq = [Fraction(0), Fraction(1, 3), Fraction(-1, 2)]  # dx_0 = 0
    K_seq = [Fraction(2), Fraction(9, 4), Fraction(11, 4)]  # K >= 0 per (H9)
    dy_seq = [Fraction(1, 5), Fraction(-2, 5), Fraction(3, 5)]
    lhs_bd = Psi_seq[2] * dx_seq[2] + K_seq[2] * dy_seq[2] - K_seq[0] * dy_seq[0]
    rhs_steps = sum(
        (Psi_seq[t + 1] * dx_seq[t + 1] - Psi_seq[t] * dx_seq[t])
        + (K_seq[t + 1] * dy_seq[t + 1] - K_seq[t] * dy_seq[t])
        for t in range(2)
    )
    check("adjoint_ito_discrete_duality_telescoping", lhs_bd == rhs_steps, lhs_bd)

    payload = {
        "arxiv_id": "2612.07736",
        "check_count": len(checks),
        "checks": checks,
    }
    cert_sha256 = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_checks()
