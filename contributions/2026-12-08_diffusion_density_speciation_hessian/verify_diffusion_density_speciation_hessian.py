"""Exact zero-float verifier for arXiv:2612.11618 (Density speciation events in Diffusion Models)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks = 0
    results: dict[str, object] = {}

    # 1. Exact Bayesian posterior score & Hessian decomposition (prop:mixture-hessian, lem:denoiser-split):
    # Check over rational finite 3-component mixture in R^2:
    # sum_k gamma_k = 1, S = sum_k gamma_k S_k, H = sum_k gamma_k H_k + sum_k gamma_k (S_k - S)(S_k - S)^T,
    # and sum_k gamma_k (S_k - S) = 0 identically!
    gamma = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    assert sum(gamma) == 1
    s_vecs = [
        (Fraction(2), Fraction(-1)),
        (Fraction(-1), Fraction(3)),
        (Fraction(4), Fraction(2)),
    ]
    h_mats = [
        [[Fraction(-2), Fraction(1, 2)], [Fraction(1, 2), Fraction(-3)]],
        [[Fraction(-1), Fraction(0)], [Fraction(0), Fraction(-4)]],
        [[Fraction(-3), Fraction(-1)], [Fraction(-1), Fraction(-2)]],
    ]
    s_mix = (
        sum(g * v[0] for g, v in zip(gamma, s_vecs)),
        sum(g * v[1] for g, v in zip(gamma, s_vecs)),
    )
    # Zero centered first moment identity
    cent0 = sum(g * (v[0] - s_mix[0]) for g, v in zip(gamma, s_vecs))
    cent1 = sum(g * (v[1] - s_mix[1]) for g, v in zip(gamma, s_vecs))
    assert cent0 == 0 and cent1 == 0
    checks += 2

    # Compute Hessian via law-of-total-variance formula vs direct second moment minus outer S S^T!
    # Note: H + S S^T = sum_k gamma_k (H_k + S_k S_k^T)!
    h_mix_law = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    for i in range(2):
        for j in range(2):
            avg_h = sum(g * h[i][j] for g, h in zip(gamma, h_mats))
            cov_s = sum(g * (v[i] - s_mix[i]) * (v[j] - s_mix[j]) for g, v in zip(gamma, s_vecs))
            h_mix_law[i][j] = avg_h + cov_s
            direct = sum(g * (h[i][j] + v[i] * v[j]) for g, h, v in zip(gamma, h_mats, s_vecs)) - s_mix[i] * s_mix[j]
            assert h_mix_law[i][j] == direct
            checks += 1

    # Covariance quadratic form x^T Cov(S_k) x >= 0 for arbitrary leverage directions
    for vx, vy in [(Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)), (Fraction(2), Fraction(-3))]:
        q_cov = sum(
            g * ((v[0] - s_mix[0]) * vx + (v[1] - s_mix[1]) * vy) ** 2
            for g, v in zip(gamma, s_vecs)
        )
        assert q_cov >= 0
        checks += 1

    # 2. Exact Tweedie denoiser-covariance bridge (lem:tweedie & eq:cov-split):
    # S_t = (alpha_t m_t - x)/sigma_t^2, H_t = -(1/sigma^2) I + (alpha^2/sigma^4) Sigma_t
    # Check Cov_{gamma}(S_k) == (alpha^2 / sigma^4) * Cov_{gamma}(m_k)!
    alpha = Fraction(3, 5)
    sigma = Fraction(4, 5)  # note alpha^2 + sigma^2 = 1 (variance-preserving OU)!
    assert alpha * alpha + sigma * sigma == 1
    x_pt = (Fraction(1, 2), Fraction(-1, 4))
    m_vecs = tuple(
        ((sigma * sigma * v[0] + x_pt[0]) / alpha, (sigma * sigma * v[1] + x_pt[1]) / alpha)
        for v in s_vecs
    )
    m_mix = (
        sum(g * m[0] for g, m in zip(gamma, m_vecs)),
        sum(g * m[1] for g, m in zip(gamma, m_vecs)),
    )
    assert ((alpha * m_mix[0] - x_pt[0]) / (sigma * sigma), (alpha * m_mix[1] - x_pt[1]) / (sigma * sigma)) == s_mix
    cov_s_00 = sum(g * (v[0] - s_mix[0]) ** 2 for g, v in zip(gamma, s_vecs))
    cov_m_00 = sum(g * (m[0] - m_mix[0]) ** 2 for g, m in zip(gamma, m_vecs))
    assert cov_s_00 == (alpha * alpha / (sigma ** 4)) * cov_m_00
    checks += 3

    results["vp_schedule_ok"] = True
    results["cov_s_00"] = str(cov_s_00)
    cert_payload = json.dumps(results, sort_keys=True)
    cert_sha = hashlib.sha256(cert_payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
