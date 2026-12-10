"""Exact zero-float verifier for arXiv:2612.09003 (Hierarchical Meta-Learning Init)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def matmul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    rows, inner, cols = len(a), len(a[0]), len(b[0])
    return [
        [sum((a[i][k] * b[k][j] for k in range(inner)), Fraction(0)) for j in range(cols)]
        for i in range(rows)
    ]


def transpose(a: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[a[j][i] for j in range(len(a))] for i in range(len(a[0]))]


def matadd(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def main() -> None:
    checks_passed = 0

    # Check 1: Three-level Linear-Gaussian marginal covariance hierarchy (eqs 61-63)
    # Sigma_tilde = Phi Sigma_w Phi^T + X P0 X^T + (sigma0^2 + sigma^2) I
    x_mat = [[Fraction(1), Fraction(2)], [Fraction(-1), Fraction(1)]]
    p0 = [[Fraction(3, 2), Fraction(0)], [Fraction(0), Fraction(1, 2)]]
    phi = [[Fraction(2), Fraction(1)], [Fraction(0), Fraction(3)]]
    sig_w = [[Fraction(1, 4), Fraction(0)], [Fraction(0), Fraction(1, 2)]]
    sig0_sq = Fraction(1, 5)
    sig_sq = Fraction(3, 10)

    xp0xt = matmul(matmul(x_mat, p0), transpose(x_mat))
    phiswphit = matmul(matmul(phi, sig_w), transpose(phi))
    n = 2
    eye_sig1 = [[sig0_sq if i == j else Fraction(0) for j in range(n)] for i in range(n)]
    eye_sig2 = [[sig_sq if i == j else Fraction(0) for j in range(n)] for i in range(n)]

    sigma1 = matadd(xp0xt, eye_sig1)
    sigma2 = matadd(sigma1, eye_sig2)
    sigma_tilde = matadd(phiswphit, sigma2)

    # Symmetry & exact trace decomposition:
    for i in range(n):
        for j in range(n):
            assert sigma_tilde[i][j] == sigma_tilde[j][i]
    tr_tilde = sum(sigma_tilde[i][i] for i in range(n))
    tr_expected = sum(phiswphit[i][i] + xp0xt[i][i] for i in range(n)) + Fraction(n) * (sig0_sq + sig_sq)
    assert tr_tilde == tr_expected
    checks_passed += 1

    # Check 2: Scalar quadratic form u^T Sigma_tilde u >= (sig0_sq + sig_sq) * ||u||^2 > 0
    u = [Fraction(3), Fraction(-2)]
    q_tilde = sum(u[i] * sigma_tilde[i][j] * u[j] for i in range(n) for j in range(n))
    u_norm_sq = sum(ui * ui for ui in u)
    assert q_tilde >= (sig0_sq + sig_sq) * u_norm_sq > Fraction(0)
    checks_passed += 1

    # Check 3: Posterior precision additivity and Woodbury marginal likelihood scalar identity
    # (p0^{-1} + x^2 / s0^2)^{-1} vs marginalized (x^2 * p0 + s0^2)
    x_s, p0_s, s0_s = Fraction(2), Fraction(3, 2), Fraction(1, 5)
    post_var = Fraction(1) / (Fraction(1) / p0_s + (x_s * x_s) / s0_s)
    marg_var = x_s * x_s * p0_s + s0_s
    # Determinant/variance identity: (p0 * s0^2) / post_var == x^2 * p0 + s0^2!
    assert (p0_s * s0_s) / post_var == marg_var
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09003",
        "checks": checks_passed,
        "tr_tilde": str(tr_tilde),
        "q_tilde": str(q_tilde),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
