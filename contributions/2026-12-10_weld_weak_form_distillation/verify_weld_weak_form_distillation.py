"""Exact zero-float verifier for arXiv:2612.08407 (WeLD Weak-Form PDE Distillation)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def solve_2x2(h: list[list[Fraction]], rhs: list[Fraction]) -> list[Fraction]:
    det = h[0][0] * h[1][1] - h[0][1] * h[1][0]
    assert det != 0
    return [
        (h[1][1] * rhs[0] - h[0][1] * rhs[1]) / det,
        (-h[1][0] * rhs[0] + h[0][0] * rhs[1]) / det,
    ]


def weighted_ls(g: list[list[Fraction]], b: list[Fraction], w: list[Fraction], lam: Fraction) -> list[Fraction]:
    # Normal matrix G^T diag(w) G + lam * I_2
    h = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    rhs = [Fraction(0), Fraction(0)]
    for r in range(len(b)):
        for i in range(2):
            rhs[i] += w[r] * g[r][i] * b[r]
            for j in range(2):
                h[i][j] += w[r] * g[r][i] * g[r][j]
    h[0][0] += lam
    h[1][1] += lam
    return solve_2x2(h, rhs)


def main() -> None:
    checks_passed = 0

    # Check 1: Weighted weak-form student solve scale invariance & teacher excess loss R(th) - R(th_t) == (th - th_t)^T H (th - th_t) (prop:loss, prop:convex)
    g_mat = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)], [Fraction(1), Fraction(1)]]
    b_vec = [Fraction(2), Fraction(3), Fraction(6)]
    w_vec = [Fraction(1), Fraction(2), Fraction(1)]
    th_1 = weighted_ls(g_mat, b_vec, w_vec, lam=Fraction(0))
    th_scaled = weighted_ls(g_mat, b_vec, [Fraction(5) * w for w in w_vec], lam=Fraction(0))
    assert th_1 == th_scaled
    # Verify orthogonal projection identity: sum w_r (g_r.th_1 - b_r)^2 + (th_alt - th_1)^T H (th_alt - th_1) == sum w_r (g_r.th_alt - b_r)^2
    th_alt = [Fraction(3), Fraction(2)]
    def res_loss(th: list[Fraction]) -> Fraction:
        return sum(w * (sum(gr[i] * th[i] for i in range(2)) - br) ** 2 for gr, br, w in zip(g_mat, b_vec, w_vec))

    diff = [ta - ts for ta, ts in zip(th_alt, th_1)]
    quad_excess = sum(
        w * (sum(gr[i] * diff[i] for i in range(2))) ** 2
        for gr, w in zip(g_mat, w_vec)
    )
    assert res_loss(th_alt) == res_loss(th_1) + quad_excess
    checks_passed += 1

    # Check 2: Spectral SNR bounded feature transformation s_mk = q_mk / (1 + q_mk) in [0, 1) (eq:snr-feat)
    qs = [Fraction(0), Fraction(1, 3), Fraction(2), Fraction(19)]
    ss = [q / (Fraction(1) + q) for q in qs]
    assert ss == [Fraction(0), Fraction(1, 4), Fraction(2, 3), Fraction(19, 20)]
    for s in ss:
        assert Fraction(0) <= s < Fraction(1)
    assert all(ss[i] < ss[i + 1] for i in range(len(ss) - 1))
    checks_passed += 1

    # Check 3: Empirical Bayes shrinkage variance-bias convex identity (eq:eb-shrinkage, eq:eb-decomp)
    tau_sq = Fraction(9, 16)
    sigma_sq = Fraction(3, 16)
    alpha_k = tau_sq / (tau_sq + sigma_sq)
    assert alpha_k == Fraction(3, 4)
    th_est = Fraction(5)
    mu_prior = Fraction(1)
    th_star = Fraction(3)
    th_eb = alpha_k * th_est + (Fraction(1) - alpha_k) * mu_prior
    assert th_eb - th_star == alpha_k * (th_est - th_star) + (Fraction(1) - alpha_k) * (mu_prior - th_star) == Fraction(1)
    checks_passed += 1

    cert = {
        "arxiv": "2612.08407",
        "th_1": [str(x) for x in th_1],
        "quad_excess": str(quad_excess),
        "ss": [str(x) for x in ss],
        "alpha_k": str(alpha_k),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
