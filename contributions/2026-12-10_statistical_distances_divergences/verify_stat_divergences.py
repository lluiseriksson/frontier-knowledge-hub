"""Exact zero-float verifier for arXiv:2612.09398 (Statistical Distances & Divergences)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: thm:tv-equivalent-formulas on discrete probability distributions P, Q
    # TV(P, Q) = 1/2 sum |p_i - q_i| == sum max(p_i - q_i, 0) == 1 - sum min(p_i, q_i)
    P = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 6), Fraction(1, 12)]
    Q = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 6), Fraction(1, 6)]
    R = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)]
    assert sum(P) == 1 and sum(Q) == 1 and sum(R) == 1
    tv_l1 = Fraction(1, 2) * sum(abs(p - q) for p, q in zip(P, Q))
    tv_pos = sum(max(p - q, Fraction(0)) for p, q in zip(P, Q))
    tv_min = Fraction(1) - sum(min(p, q) for p, q in zip(P, Q))
    assert tv_l1 == tv_pos == tv_min and Fraction(0) <= tv_l1 <= Fraction(1)
    # Triangle inequality TV(P, R) <= TV(P, Q) + TV(Q, R)
    tv_PR = Fraction(1, 2) * sum(abs(p - r) for p, r in zip(P, R))
    tv_QR = Fraction(1, 2) * sum(abs(q - r) for q, r in zip(Q, R))
    assert tv_PR <= tv_l1 + tv_QR
    checks += 1

    # Check 2: Pearson chi-square f-divergence D_f(P || Q) >= 0 with f(t) = (t - 1)^2 (strictly convex, f(1)=0)
    # D_{chi^2}(P || Q) = sum Q_i * (P_i / Q_i - 1)^2 = sum P_i^2 / Q_i - 1 >= 0
    chi2_sum = sum(q * ((p / q - 1) ** 2) for p, q in zip(P, Q))
    chi2_alt = sum((p * p) / q for p, q in zip(P, Q)) - Fraction(1)
    assert chi2_sum == chi2_alt and chi2_sum >= 0
    checks += 1

    # Check 3: IPM triangle inequality over finite witness class H
    H = [
        [Fraction(1), Fraction(0), Fraction(-1), Fraction(1, 2)],
        [Fraction(-1, 2), Fraction(1, 2), Fraction(1, 4), Fraction(1)],
    ]
    def ipm(A, B):
        return max(abs(sum(h[i] * (A[i] - B[i]) for i in range(4))) for h in H)
    assert ipm(P, R) <= ipm(P, Q) + ipm(Q, R)
    checks += 1

    payload = {
        "tv_PQ": str(tv_l1),
        "chi2_PQ": str(chi2_sum),
        "ipm_PR": str(ipm(P, R)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
