"""Exact zero-float verifier for arXiv:2612.08668 (Causilo 1.5 Tabular Pinball & Trimmed Inference)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def rho_tau(tau: Fraction, u: Fraction) -> Fraction:
    return max(tau * u, (tau - Fraction(1)) * u)


def main() -> None:
    checks_passed = 0

    # Check 1: Pinball quantile loss rho_tau(u) = max(tau*u, (tau - 1)*u) >= 0 and L1 boundary limit (eq:pretraining-reg)
    # Over 999 uniform quantile levels tau_k = k/1000 (k=1..999), average tau_k == 1/2 exact!
    taus = [Fraction(k, 1000) for k in range(1, 1000)]
    avg_tau = sum(taus) / Fraction(len(taus))
    assert avg_tau == Fraction(1, 2)
    for u in (Fraction(-3, 2), Fraction(0), Fraction(5, 4)):
        vals = [rho_tau(t, u) for t in taus]
        assert all(v >= Fraction(0) for v in vals)
        avg_loss = sum(vals) / Fraction(len(taus))
        assert avg_loss == Fraction(1, 2) * abs(u)
    checks_passed += 1

    # Check 2: Trimmed quantile ensemble regression estimator bounded by retained extrema (eq:inference-regression)
    ensemble_preds = [Fraction(10), Fraction(12), Fraction(13), Fraction(15), Fraction(19), Fraction(40)]
    t_trim = 1
    e_len = len(ensemble_preds)
    kept = sorted(ensemble_preds)[t_trim : e_len - t_trim]
    q_trimmed = sum(kept) / Fraction(e_len - 2 * t_trim)
    assert kept == [Fraction(12), Fraction(13), Fraction(15), Fraction(19)]
    assert q_trimmed == Fraction(59, 4)
    assert kept[0] <= q_trimmed <= kept[-1]
    assert q_trimmed < sum(ensemble_preds) / Fraction(e_len)
    checks_passed += 1

    # Check 3: Exact column permutation equivariance / invariance on feature projection & robust outlier view (eq:column-invariance, eq:robust-view)
    row = [Fraction(3), Fraction(-1), Fraction(7), Fraction(2)]
    perm = [2, 0, 3, 1]
    weights = [Fraction(1, 2), Fraction(1), Fraction(3, 4), Fraction(2)]
    permuted_row = [row[i] for i in perm]
    permuted_w = [weights[i] for i in perm]
    assert sum(r * w for r, w in zip(row, weights)) == sum(r * w for r, w in zip(permuted_row, permuted_w))
    # Robust view compression s(r) = r / sqrt(1 + (r/3)^2) satisfies s(r)^2 * (9 + r^2) = 9 * r^2 < 9 * (9 + r^2) => |s(r)| < 3:
    for r_num in (-6, -3, 0, 3, 6):
        r = Fraction(r_num)
        s_sq = (Fraction(9) * r * r) / (Fraction(9) + r * r)
        assert Fraction(0) <= s_sq < Fraction(9)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08668",
        "checks": checks_passed,
        "q_trimmed": str(q_trimmed),
        "avg_tau": str(avg_tau),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
