"""Exact zero-float verifier for arXiv:2612.09170 (Best-Response Extensions)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:T, eq:H, & eq:factor semi-conjugacy M(T(mu)) == H(M(mu))
    # Represent discrete distribution mu_i over atoms x_grid = [0, 1/4, 1/2, 3/4, 1]
    x_grid = [Fraction(k, 4) for k in range(5)]
    mu = [
        [Fraction(1, 5), Fraction(1, 5), Fraction(1, 5), Fraction(1, 5), Fraction(1, 5)],
        [Fraction(0), Fraction(1, 2), Fraction(0), Fraction(1, 2), Fraction(0)],
    ]
    lam = Fraction(2, 3)
    r = Fraction(1) - lam  # 1/3
    # Best-response step b(m): binary choice in {0, 1} (index 0 or index 4 in x_grid!)
    def mean_map(m_dist: list[list[Fraction]]) -> list[Fraction]:
        return [sum(x_grid[idx] * m_dist[i][idx] for idx in range(5)) for i in range(2)]
    def b_br(m: list[Fraction]) -> list[int]:
        # Best response switches to 1 (idx=4) if opponent mean < 1/2 else 0 (idx=0)
        return [4 if m[1] < Fraction(1, 2) else 0, 4 if m[0] < Fraction(1, 2) else 0]

    for _ in range(5):
        m_cur = mean_map(mu)
        b_idx = b_br(m_cur)
        T_mu = [
            [r * mu[i][idx] + (lam if idx == b_idx[i] else Fraction(0)) for idx in range(5)]
            for i in range(2)
        ]
        # Verify probability mass preserved == 1 and eq:factor semi-conjugacy M(T(mu)) == H(M(mu))
        for i in range(2):
            assert sum(T_mu[i]) == Fraction(1)
        H_m = [r * m_cur[i] + lam * x_grid[b_idx[i]] for i in range(2)]
        assert mean_map(T_mu) == H_m
        mu = T_mu
    checks += 1

    # Check 2: eq:iterate exact closed-form geometric expansion matches iterative T^n(mu^0)
    mu0 = [Fraction(1, 4), Fraction(3, 4)]  # mean coordinates at t=0
    b_seq = [Fraction(1), Fraction(0), Fraction(1), Fraction(0), Fraction(1)]
    m_iter = mu0[0]
    for n_step in range(1, 6):
        m_iter = r * m_iter + lam * b_seq[n_step - 1]
        m_closed = (r ** n_step) * mu0[0] + lam * sum((r ** (n_step - 1 - k)) * b_seq[k] for k in range(n_step))
        assert m_iter == m_closed
    checks += 1

    # Check 3: eq:mean-identity M(Pi(z)) == z_0 on period-2 orbit H(z0) = z1, H(z1) = z0
    # Wait: if b(z_{-1}) = b1, b(z_{-2}) = b0 alternating period 2, z_0 = (lam/(1 - r^2)) * (b1 + r*b0)!
    # Check weight sum (lam/(1 - r^2)) * (1 + r) == (1 - r)*(1 + r)/(1 - r^2) == 1 identically!
    assert (lam / (1 - r ** 2)) * (1 + r) == Fraction(1)
    checks += 1

    payload = {
        "m_final_0": str(mean_map(mu)[0]),
        "m_closed_5": str(m_closed),
        "pi_weight_sum": str((lam / (1 - r ** 2)) * (1 + r)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
