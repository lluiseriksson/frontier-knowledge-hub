"""Zero-float exact rational verification for arXiv:2612.11699 (Covariance Quantum Walks)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Exact outer-product sample covariance vs pair-difference identity in R^d
    histories = [
        [[Fraction(1), Fraction(2)], [Fraction(4), Fraction(-1)]],
        [[Fraction(1, 2), Fraction(-3, 4)], [Fraction(5, 2), Fraction(1, 4)], [Fraction(-1), Fraction(3, 2)]],
        [
            [Fraction(2), Fraction(1), Fraction(-1)],
            [Fraction(-3), Fraction(4), Fraction(2)],
            [Fraction(0), Fraction(-2), Fraction(5)],
            [Fraction(5), Fraction(1), Fraction(0)],
        ],
    ]
    for xi in histories:
        N = len(xi)
        d = len(xi[0])
        mu = [sum(xi[i][j] for i in range(N)) / N for j in range(d)]
        cov_mean = [
            [sum((xi[i][r] - mu[r]) * (xi[i][c] - mu[c]) for i in range(N)) / (N - 1) for c in range(d)]
            for r in range(d)
        ]
        cov_pair = [
            [
                sum((xi[a][r] - xi[b][r]) * (xi[a][c] - xi[b][c]) for a in range(N) for b in range(a + 1, N))
                / (N * (N - 1))
                for c in range(d)
            ]
            for r in range(d)
        ]
        assert cov_mean == cov_pair
        # Symmetry & PSD on test vector v
        for r in range(d):
            for c in range(d):
                assert cov_pair[r][c] == cov_pair[c][r]
        v = [Fraction(k + 1, 3) for k in range(d)]
        quad = sum(v[r] * cov_pair[r][c] * v[c] for r in range(d) for c in range(d))
        assert quad >= 0
        checks += 3

        # 2. Pair-sum random sign covariance Cov(sum_{a<b} R_{ab} (xi_a - xi_b)) = gamma^2 Sigma_hat
        gamma_sq = Fraction(238, 100) ** 2 / d
        q = gamma_sq / (N * (N - 1))
        # E[R_ab] = (+1)*(q/2) + (-1)*(q/2) + 0*(1-q) = 0; E[R_ab^2] = q
        e_r = Fraction(1) * (q / 2) + Fraction(-1) * (q / 2)
        e_r2 = Fraction(1) * (q / 2) + Fraction(1) * (q / 2)
        assert e_r == 0 and e_r2 == q
        cov_walk = [
            [
                e_r2 * sum((xi[a][r] - xi[b][r]) * (xi[a][c] - xi[b][c]) for a in range(N) for b in range(a + 1, N))
                for c in range(d)
            ]
            for r in range(d)
        ]
        expected_walk = [[gamma_sq * cov_mean[r][c] for c in range(d)] for r in range(d)]
        assert cov_walk == expected_walk
        checks += 2

        # 3. Single random pair uniform choice with probability 1 / (N*(N-1)/2) and tilde scaling gamma/sqrt(2)
        # Note (gamma/sqrt(2))^2 * E[R^2] / (N*(N-1)/2) = (gamma^2/2) * 1 * 2/(N*(N-1)) = gamma^2/(N*(N-1))
        cov_single = [
            [
                Fraction(1, N * (N - 1) // 2)
                * (gamma_sq / 2)
                * sum((xi[a][r] - xi[b][r]) * (xi[a][c] - xi[b][c]) for a in range(N) for b in range(a + 1, N))
                for c in range(d)
            ]
            for r in range(d)
        ]
        assert cov_single == expected_walk
        checks += 1

    # 4. Telescoping coin path difference & increment unitary mod 2^b bijectivity
    coins = [[Fraction(1, 2), Fraction(-1, 2)], [Fraction(-1, 2), Fraction(1, 2)], [Fraction(1, 2), Fraction(1, 2)]]
    vbasis = [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(3)]]
    x0 = [Fraction(1), Fraction(-1)]
    hist = [x0]
    for cvec in coins:
        nxt = [hist[-1][j] + sum(cvec[l] * vbasis[l][j] for l in range(2)) for j in range(2)]
        hist.append(nxt)
    diff_1_3 = [hist[3][j] - hist[1][j] for j in range(2)]
    sum_2_3 = [sum(coins[t - 1][l] * vbasis[l][j] for t in range(2, 4) for l in range(2)) for j in range(2)]
    assert diff_1_3 == sum_2_3
    checks += 1

    for b in (2, 3, 4):
        M = 1 << b
        img = {(p + 1) % M for p in range(M)}
        assert len(img) == M
        checks += 1

    certs.append({"n_histories": str(len(histories)), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
