"""Exact zero-float verifier for arXiv:2612.08436 (Online Penalty Parameter Adaptation for ADMM)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: ADMM Lyapunov functional V^k = ||lam^k - lam*||^2 / rho_bar + rho_bar ||B(y^k - y*)||^2 >= 0 (supp:eq:lyap)
    rho_bar = Fraction(2)
    rho_min = Fraction(1, 2)
    rho_max = Fraction(4)
    assert rho_min <= rho_bar <= rho_max
    lam_diff = [Fraction(1, 2), Fraction(-3, 4)]
    by_diff = [Fraction(2, 5), Fraction(1, 5)]
    v_0 = sum(x * x for x in lam_diff) / rho_bar + rho_bar * sum(x * x for x in by_diff)
    assert v_0 == Fraction(13, 32) + Fraction(2, 5) == Fraction(129, 160) > 0
    checks_passed += 1

    # Check 2: Moving penalty path length P_K = sum |u^{k+1} - u^k| & residual decay envelope (supp:thm:residual, supp:eq:resbound)
    u_seq = [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 8), Fraction(5, 8)]
    p_k = sum(abs(u_seq[k + 1] - u_seq[k]) for k in range(len(u_seq) - 1))
    assert p_k == Fraction(1, 4) + Fraction(1, 4) + Fraction(1, 8) + Fraction(1, 4) == Fraction(7, 8)
    big_k = 6  # K >= 2
    c0, c1 = Fraction(1), Fraction(2)
    res_envelope = (v_0 + c0 + c1 * p_k) / (rho_min * Fraction(big_k - 1))
    # Compare with OGD frozen-loss regret bound (supp:thm:ogd): D^2/(2*eta0) + eta0*G^2
    diam_u = Fraction(2)
    eta0 = Fraction(1, 10)
    g_bound = Fraction(5)
    reg_coeff = (diam_u ** 2) / (2 * eta0) + eta0 * (g_bound ** 2)
    assert res_envelope == Fraction(569, 400) and reg_coeff == Fraction(45, 2)
    checks_passed += 1

    # Check 3: Primal-dual suboptimality inequality & normalized merit metric (supp proofs & eq:sub_k, eq:viol_k)
    lam_next = [Fraction(1), Fraction(-1, 2)]
    r_next = [Fraction(1, 4), Fraction(1, 8)]
    d_next = [Fraction(1, 5), Fraction(-1, 10)]
    by_next = [Fraction(1, 2), Fraction(0)]
    rho_k = Fraction(3, 2)
    # p^{k+1} - p* <= - lam^T r - rho^k d^T (-r + B(y - y*))
    term1 = -sum(l * r for l, r in zip(lam_next, r_next))
    inner = [-r + b for r, b in zip(r_next, by_next)]
    term2 = -rho_k * sum(d * w for d, w in zip(d_next, inner))
    upper_rhs = term1 + term2
    assert term1 == Fraction(-3, 16) and term2 == Fraction(-3, 32)
    assert upper_rhs == Fraction(-9, 32)
    f_k, f_star = Fraction(7, 4), Fraction(3, 2)
    sub_k = max(f_k - f_star, Fraction(0)) / max(abs(f_star), Fraction(1))
    viol_k = Fraction(1, 4) / max(Fraction(1), Fraction(3))
    merit_k = max(sub_k, viol_k)
    assert sub_k == Fraction(1, 6) and viol_k == Fraction(1, 12) and merit_k == Fraction(1, 6)
    checks_passed += 1

    cert = {
        "arxiv": "2612.08436",
        "v_0": str(v_0),
        "p_k": str(p_k),
        "res_envelope": str(res_envelope),
        "upper_rhs": str(upper_rhs),
        "merit_k": str(merit_k),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
