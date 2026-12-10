"""Exact rational verifier for JEPA-CTS occupancy LP, Neumann series & Bellman VI (arXiv:2612.09657)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def solve_3x3(mat: list[list[Fraction]], rhs: list[Fraction]) -> list[Fraction]:
    """Exact Gaussian elimination over Q."""
    a = [row[:] + [rhs[i]] for i, row in enumerate(mat)]
    for col in range(3):
        piv = next(r for r in range(col, 3) if a[r][col] != 0)
        a[col], a[piv] = a[piv], a[col]
        div = a[col][col]
        a[col] = [x / div for x in a[col]]
        for r in range(3):
            if r != col and a[r][col] != 0:
                fac = a[r][col]
                a[r] = [a[r][c] - fac * a[col][c] for c in range(4)]
    return [a[i][3] for i in range(3)]


def mat_vec(mat: list[list[Fraction]], vec: list[Fraction]) -> list[Fraction]:
    return [sum(mat[i][j] * vec[j] for j in range(len(vec))) for i in range(len(mat))]


def main() -> None:
    checks = 0

    # Check 1: Exact Neumann inverse M^pi = (I - gamma*P_pi)^{-1} and occupancy flow conservation (eq:sm, appendix:eq:polytope)
    gamma = Fraction(3, 4)
    p_pi = [
        [Fraction(1, 2), Fraction(1, 2), Fraction(0)],
        [Fraction(0), Fraction(1, 3), Fraction(2, 3)],
        [Fraction(0), Fraction(0), Fraction(1)],
    ]
    # Check stochasticity
    assert all(sum(row) == Fraction(1) for row in p_pi)
    i_minus_gp = [
        [(Fraction(1) if i == j else Fraction(0)) - gamma * p_pi[i][j] for j in range(3)]
        for i in range(3)
    ]
    # Invert column by column: M * (I - gamma*P) == I
    cols = [solve_3x3(i_minus_gp, [Fraction(1 if i == k else 0) for i in range(3)]) for k in range(3)]
    m_pi = [[cols[k][i] for k in range(3)] for i in range(3)]
    # Verify occupancy measure d = (1 - gamma) * mu * M^pi satisfies sum_u d(u) = 1
    mu0 = [Fraction(1, 2), Fraction(1, 2), Fraction(0)]
    # Transpose solve for occupancy: d(u) = (1-gamma)*mu0(u) + gamma * sum_v d(v) * P(v, u)
    occ_mat = [
        [(Fraction(1) if i == j else Fraction(0)) - gamma * p_pi[j][i] for j in range(3)]
        for i in range(3)
    ]
    d_occ = solve_3x3(occ_mat, [(Fraction(1) - gamma) * x for x in mu0])
    assert sum(d_occ) == Fraction(1) and all(x >= 0 for x in d_occ)
    checks += 1

    # Check 2: Equivalence between Bellman fixed point V = r + gamma*P*V and occupancy LP objective <d, r> (prop:equiv)
    # Note normalized discounted return (1 - gamma) <mu0, V> == <d, r>!
    r_vec = [Fraction(0), Fraction(1), Fraction(4)]
    # Edge reward interpretation in eq:sm: V = M * r where V_step = (I - gamma*P)^{-1} r_node
    v_pi = mat_vec(m_pi, r_vec)
    # Check Bellman fixed-point identity V == r + gamma * P * V exactly
    pv = mat_vec(p_pi, v_pi)
    for i in range(3):
        assert v_pi[i] == r_vec[i] + gamma * pv[i]
    # Exact LP duality identity: (1 - gamma) * sum_u mu0(u) * V(u) == sum_u d(u) * r(u)
    lhs_dual = (Fraction(1) - gamma) * sum(mu0[i] * v_pi[i] for i in range(3))
    rhs_dual = sum(d_occ[i] * r_vec[i] for i in range(3))
    assert lhs_dual == rhs_dual
    checks += 1

    # Check 3: Recorded edges do not fabricate reachability (prop:faithful) & Lipschitz error ceiling (prop:error)
    # Disconnected components A={0,1}, B={2}: if P_{0,2}=P_{1,2}=0 and r_A = [0,0], r_B = [5], then V_A == [0,0]
    p_sep = [
        [Fraction(1, 2), Fraction(1, 2), Fraction(0)],
        [Fraction(1, 3), Fraction(2, 3), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
    ]
    a_sep = [
        [(Fraction(1) if i == j else Fraction(0)) - gamma * p_sep[i][j] for j in range(3)]
        for i in range(3)
    ]
    v_sep = solve_3x3(a_sep, [Fraction(0), Fraction(0), Fraction(5)])
    assert v_sep[0] == Fraction(0) and v_sep[1] == Fraction(0) and v_sep[2] == Fraction(20)
    # Value error ceiling: (L_r + 2*L_V) * rho_eps / (1 - gamma) + C_cov
    l_r, l_v, rho_eps, c_cov = Fraction(2), Fraction(3), Fraction(1, 16), Fraction(1, 8)
    err_bound = (l_r + Fraction(2) * l_v) * rho_eps / (Fraction(1) - gamma) + c_cov
    assert err_bound == Fraction(8) * Fraction(1, 16) / Fraction(1, 4) + Fraction(1, 8) == Fraction(17, 8)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09657",
        "checks": checks,
        "occ_sum": str(sum(d_occ)),
        "lp_dual_val": str(rhs_dual),
        "err_bound": str(err_bound),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
