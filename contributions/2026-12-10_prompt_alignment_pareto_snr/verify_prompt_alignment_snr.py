"""Exact rational verifier for prompt alignment F1 variance & Pareto SNR (arXiv:2612.09800)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def f1_from_p_q(p_recall: Fraction, q_fp: Fraction) -> Fraction:
    """Exact F1 = 2 * p / (1 + p + q) from Recall = p and Precision = p / (p + q)."""
    return Fraction(2) * p_recall / (Fraction(1) + p_recall + q_fp)


def sigma_eff_sq(p_recall: Fraction, q_fp: Fraction) -> Fraction:
    """Delta-method effective F1 variance sigma^2_eff (eq:sigma_eff)."""
    num = Fraction(4) * (
        p_recall * (Fraction(1) - p_recall) * (Fraction(1) + q_fp) ** 2
        + q_fp * (Fraction(1) - q_fp) * p_recall ** 2
    )
    den = (Fraction(1) + p_recall + q_fp) ** 4
    return num / den


def sigma_eff_zero_fp(mu: Fraction) -> Fraction:
    """Zero-FP ceiling formula mu*(1 - mu)*(2 - mu)^2 / 2 (eq:sigma_max)."""
    return mu * (Fraction(1) - mu) * (Fraction(2) - mu) ** 2 / Fraction(2)


def main() -> None:
    checks = 0

    # Check 1: Exact algebraic equivalence of eq:sigma_eff (q = 0) and eq:sigma_max in terms of mu = F1
    for r in (Fraction(1, 5), Fraction(1, 2), Fraction(2, 3), Fraction(4, 5), Fraction(9, 10)):
        mu = f1_from_p_q(r, Fraction(0))
        prec_inv = Fraction(1)
        f1_harm = Fraction(2) * r / (Fraction(1) + r)
        assert mu == f1_harm and Fraction(2) / mu == Fraction(1) / prec_inv + Fraction(1) / r
        assert sigma_eff_sq(r, Fraction(0)) == sigma_eff_zero_fp(mu)
    checks += 1

    # Check 2: Bernoulli variance cap mu*(1 - mu) <= 1/4 and high-F1 regime (2 - mu)^2 / 2 <= 1
    for k in range(0, 11):
        mu = Fraction(k, 10)
        v = mu * (Fraction(1) - mu)
        assert Fraction(1, 4) - v == (mu - Fraction(1, 2)) ** 2
        assert v <= Fraction(1, 4)
    # Threshold condition (2 - mu)^2 <= 2 iff mu >= 2 - sqrt(2) (~ 0.5858); test clean rational bounds:
    assert (Fraction(2) - Fraction(3, 5)) ** 2 < Fraction(2)  # 0.60 passes (1.4^2 = 1.96 < 2)
    assert (Fraction(2) - Fraction(11, 20)) ** 2 > Fraction(2)  # 0.55 fails (1.45^2 = 2.1025 > 2)
    checks += 1

    # Check 3: Prompt alignment SNR margin & Pareto false-selection variance reduction (eq:eps, eq:slepian)
    # Balanced sample allocation n_pass = n_fail = N/2 => sigma_diff^2 = 4*sigma^2 / N
    sigma2_pass = Fraction(1, 20)  # 0.05 from eq:slepian-ex
    sigma2_fail = Fraction(11, 50)  # 0.22 from eq:slepian-ex
    n_tot = 120
    eps = Fraction(1, 50)  # 0.02
    snr_pass_sq = (eps ** 2 * Fraction(n_tot)) / (Fraction(4) * sigma2_pass)
    snr_fail_sq = (eps ** 2 * Fraction(n_tot)) / (Fraction(4) * sigma2_fail)
    assert snr_pass_sq == Fraction(6, 25) and snr_fail_sq == Fraction(6, 110) == Fraction(3, 55)
    assert snr_pass_sq > snr_fail_sq
    checks += 1

    payload = {
        "paper": "arXiv:2612.09800",
        "checks": checks,
        "sigma_eff_r_2_3": str(sigma_eff_sq(Fraction(2, 3), Fraction(0))),
        "snr_pass_sq": str(snr_pass_sq),
        "snr_fail_sq": str(snr_fail_sq),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
