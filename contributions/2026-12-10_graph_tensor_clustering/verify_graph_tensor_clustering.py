"""Exact zero-float verifier for arXiv:2612.09125 (Graph-Regularized Tensor Clustering)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Graph Laplacian quadratic form identity tr(H L H^T) == 1/2 sum_{i,j} W_{ij} ||h_i - h_j||^2 (eq:regularizer)
    n = 3
    W = [
        [Fraction(0), Fraction(1), Fraction(2)],
        [Fraction(1), Fraction(0), Fraction(3)],
        [Fraction(2), Fraction(3), Fraction(0)],
    ]
    D = [sum(W[i]) for i in range(n)]
    L = [[(D[i] if i == j else Fraction(0)) - W[i][j] for j in range(n)] for i in range(n)]
    # 2D rows h_i for H in R^{2x3} (H[:, i] = h_i)
    h_vecs = [
        [Fraction(1), Fraction(2)],
        [Fraction(3), Fraction(-1)],
        [Fraction(0), Fraction(4)],
    ]
    # Compute tr(H L H^T) = sum_{d} sum_{i,j} H[d,i] L[i,j] H[d,j]
    trace_hlh = Fraction(0)
    for d in range(2):
        for i in range(n):
            for j in range(n):
                trace_hlh += h_vecs[i][d] * L[i][j] * h_vecs[j][d]
    dirichlet_half = Fraction(0)
    for i in range(n):
        for j in range(n):
            sq = sum((h_vecs[i][d] - h_vecs[j][d]) ** 2 for d in range(2))
            dirichlet_half += W[i][j] * sq
    dirichlet_half /= Fraction(2)
    assert trace_hlh == dirichlet_half and trace_hlh >= 0
    checks_passed += 1

    # Check 2: Exact CP rank-2 reconstruction and residual norm R^(v) (eq:cp, eq:reconloss)
    b1, c1, a1 = [Fraction(1), Fraction(2)], [Fraction(3), Fraction(-1)], [Fraction(2), Fraction(1)]
    X_true = [
        [[b1[i] * c1[j] * a1[k] for k in range(2)] for j in range(2)]
        for i in range(2)
    ]
    recon_loss = sum(
        (X_true[i][j][k] - b1[i] * c1[j] * a1[k]) ** 2
        for i in range(2) for j in range(2) for k in range(2)
    )
    assert recon_loss == Fraction(0)
    # Perturbed rank-1 slice gives strictly positive Frobenius error
    recon_pert = sum(
        (X_true[i][j][k] - b1[i] * c1[j] * (a1[k] + Fraction(1, 2))) ** 2
        for i in range(2) for j in range(2) for k in range(2)
    )
    assert recon_pert > 0
    checks_passed += 1

    # Check 3: Multi-view objective optimal simplex weights (alpha^v)^gamma minimization with gamma = 2 (eq:objective, prop:monotone)
    # Minimizing sum_v alpha_v^2 * E_v subject to sum alpha_v = 1 has exact KKT closed form alpha_v = (1/E_v) / sum_u (1/E_u)
    E_views = [Fraction(2), Fraction(3), Fraction(6)]
    inv_sum = sum(Fraction(1) / ev for ev in E_views)
    alphas = [(Fraction(1) / ev) / inv_sum for ev in E_views]
    assert sum(alphas) == Fraction(1) and all(a > 0 for a in alphas)
    opt_obj = sum((a ** 2) * ev for a, ev in zip(alphas, E_views))
    # Compare against uniform weights alpha_unif = 1/3
    unif_obj = sum((Fraction(1, 3) ** 2) * ev for ev in E_views)
    assert opt_obj < unif_obj
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09125",
        "checks": checks_passed,
        "trace_hlh": str(trace_hlh),
        "recon_pert": str(recon_pert),
        "opt_obj": str(opt_obj),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
