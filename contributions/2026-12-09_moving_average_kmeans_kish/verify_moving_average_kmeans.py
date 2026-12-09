#!/usr/bin/env python3
"""Exact rational verifier for Dead-Cluster Averaging Bias & Kish Window (arXiv:2612.10064)."""
from fractions import Fraction
import hashlib
import json


def ema_step(N: Fraction, Q: Fraction, n_batch: Fraction, alpha: Fraction):
    one_m = Fraction(1) - alpha
    N_next = one_m * N + alpha * n_batch
    Q_next = (one_m ** 2) * Q + (alpha ** 2) * n_batch
    return N_next, Q_next


def check_stationary_kish_window():
    # Verify exact stationary identity: at N* = B, Q* = alpha*B / (2 - alpha),
    # EMA step preserves (N*, Q*) AND m* = N*^2 / Q* = (2 - alpha)*B / alpha = W!
    rows = []
    for alpha in [Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(3, 5)]:
        for B in [Fraction(16), Fraction(64), Fraction(256)]:
            N_star = B
            Q_star = (alpha * B) / (Fraction(2) - alpha)
            N_next, Q_next = ema_step(N_star, Q_star, B, alpha)
            assert N_next == N_star
            assert Q_next == Q_star
            m_kish = (N_star ** 2) / Q_star
            W = ((Fraction(2) - alpha) * B) / alpha
            assert m_kish == W
            rows.append((str(alpha), str(B), str(W)))
    return rows


def check_hartigan_swap_cleared():
    # Exact cleared-denominator Hartigan criterion:
    # n_b/(n_b+1) * d_b^2 < n_a/(n_a-1) * d_a^2  <=>  n_b*(n_a-1)*d_b^2 < n_a*(n_b+1)*d_a^2
    rows = []
    for na in [2, 5, 10, 20]:
        for nb in [1, 4, 9]:
            for da2 in [Fraction(4), Fraction(9, 2), Fraction(12)]:
                for db2 in [Fraction(2), Fraction(7, 2), Fraction(9)]:
                    lhs = Fraction(nb, nb + 1) * db2
                    rhs = Fraction(na, na - 1) * da2
                    lhs_clr = nb * (na - 1) * db2
                    rhs_clr = na * (nb + 1) * da2
                    assert (lhs < rhs) == (lhs_clr < rhs_clr)
                    rows.append((na, nb))
    return rows


def check_participation_dimension_bounds():
    # Participation ratio D = (tr Sigma)^2 / tr(Sigma^2) in [1, d] by Cauchy-Schwarz
    spectra = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(1), Fraction(1)],
        [Fraction(3), Fraction(2), Fraction(1), Fraction(1, 2)],
        [Fraction(5, 2), Fraction(5, 2), Fraction(1, 2), Fraction(1, 2)],
    ]
    rows = []
    for eigs in spectra:
        d = len(eigs)
        tr1 = sum(eigs)
        tr2 = sum(lam * lam for lam in eigs)
        D = (tr1 * tr1) / tr2
        assert Fraction(1) <= D <= Fraction(d)
        # Verify exact Lagrange discrepancy d * tr2 - tr1^2 = sum_{i < j} (lam_i - lam_j)^2 >= 0
        lagrange = sum((eigs[i] - eigs[j]) ** 2 for i in range(d) for j in range(i + 1, d))
        assert d * tr2 - tr1 * tr1 == lagrange
        rows.append((d, str(D), str(lagrange)))
    return rows


def main():
    r1 = check_stationary_kish_window()
    r2 = check_hartigan_swap_cleared()
    r3 = check_participation_dimension_bounds()
    cert = {
        "paper": "2612.10064",
        "title": "Why centroids starve: averaging bias in moving-average k-means",
        "checks": 3,
        "kish_samples": len(r1),
        "hartigan_samples": len(r2),
        "dim_samples": len(r3),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 KISH_OK={len(r1)} HARTIGAN_OK={len(r2)} DIM_OK={len(r3)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
