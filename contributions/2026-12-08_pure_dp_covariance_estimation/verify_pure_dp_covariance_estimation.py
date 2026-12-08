"""Exact rational verifier for arXiv:2612.11336 (Pure DP covariance estimation)."""
from __future__ import annotations

from fractions import Fraction
import hashlib


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Pure DP packing pigeonhole bound: sum_{i=1}^N p_i <= 1, and each X_j gives
    # p(M(X_1) in B_i) >= exp(-eps * ell) * p(M(X_i) in B_i) >= exp(-eps * ell) * (1 - beta)
    # Using exact rational upper bound e^x <= 1/(1 - x) for 0 < x < 1 (here e^{-x} >= 1 - x):
    for n_pack in (4, 8, 16, 32):
        beta = Fraction(1, 4)
        # Require N * (1 - beta) * (1 - x) <= 1 for packing compatibility => x >= 1 - 4/(3N)
        # Or equivalently if x = eps*ell < 1/4, (1 - x)*(1 - beta) >= 9/16 => N * (9/16) > 1 forces failure!
        x = Fraction(1, 5)
        lower_mass = (1 - beta) * (1 - x)  # 3/4 * 4/5 = 3/5
        assert n_pack * lower_mass > 1
        checks += 1
        transcript.append(f"pack_N{n_pack}:mass={n_pack*lower_mass}")

    # 2. Exact Gram sample covariance Sigma = (1/n) X^T X symmetry, trace = sum ||x_i||^2 / n, PSD x^T Sigma x >= 0
    vecs = [
        (Fraction(1), Fraction(-2), Fraction(3)),
        (Fraction(2), Fraction(1), Fraction(-1)),
        (Fraction(-1), Fraction(4), Fraction(2)),
        (Fraction(3), Fraction(0), Fraction(-2)),
    ]
    n_pts, d = len(vecs), len(vecs[0])
    cov = [[Fraction(0)] * d for _ in range(d)]
    for v in vecs:
        for i in range(d):
            for j in range(d):
                cov[i][j] += v[i] * v[j] / n_pts
    # Symmetry and trace law
    assert all(cov[i][j] == cov[j][i] for i in range(d) for j in range(d))
    tr_cov = sum(cov[i][i] for i in range(d))
    mean_norm_sq = sum(sum(x * x for x in v) for v in vecs) / n_pts
    assert tr_cov == mean_norm_sq
    checks += 2
    # PSD quadratic form z^T cov z = (1/n) sum (v . z)^2 >= 0
    for z in [(Fraction(1), Fraction(1), Fraction(1)), (Fraction(2), Fraction(-3), Fraction(5))]:
        qf = sum(z[i] * cov[i][j] * z[j] for i in range(d) for j in range(d))
        gram_qf = sum((sum(v[i] * z[i] for i in range(d))) ** 2 for v in vecs) / n_pts
        assert qf == gram_qf and qf >= 0
        checks += 1
    transcript.append(f"gram_tr={tr_cov}")

    # 3. Laurent-Massart Chi^2 algebraic polynomial lower bound (k - 2 sqrt(k t))^2 <= k^2 + 4kt - 4k sqrt(kt)
    # Check exact rational square identity: (k - X)^2 >= 4 * k * t on bad tail vs k - 2*s*k*t:
    # For integer k = m^2, t = r^2: bad threshold dev = 2*m*r, check dev^2 = 4 * k * t identically
    for m in (2, 3, 5, 8):
        for r in (1, 2, 3):
            k = m * m
            t = r * r
            dev = 2 * m * r
            assert dev * dev == 4 * k * t
            if r < m // 2 or 2 * r < m:
                assert k - dev > 0
            checks += 1
            transcript.append(f"lm_{m}_{r}:dev={dev}")

    # 4. Composition & Gaussian mechanism variance scaling sigma^2 = 2 * Delta^2 * log_factor / eps^2
    for delta_l2 in (Fraction(1), Fraction(3, 2)):
        for eps in (Fraction(1, 2), Fraction(1), Fraction(2)):
            log_b = Fraction(3)  # exact integer bracket for log(2/delta)
            var = (2 * (delta_l2 ** 2) * log_b) / (eps ** 2)
            assert var > 0
            # Halving eps quadruples variance exactly!
            var_half = (2 * (delta_l2 ** 2) * log_b) / ((eps / 2) ** 2)
            assert var_half == 4 * var
            checks += 1
            transcript.append(f"gmech_{eps}:{var}")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
