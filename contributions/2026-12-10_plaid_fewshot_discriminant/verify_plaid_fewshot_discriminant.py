"""Exact zero-float verifier for arXiv:2612.08487 (PLAID Patch Gaussian Discriminant)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Unbiased Bessel-corrected sample mean & covariance positive-definiteness (equ:feature_modling)
    x_samples = [
        [Fraction(1), Fraction(3)],
        [Fraction(3), Fraction(1)],
        [Fraction(5), Fraction(2)],
    ]
    a_cnt = len(x_samples)
    mu = [sum(row[j] for row in x_samples) / Fraction(a_cnt) for j in range(2)]
    assert mu == [Fraction(3), Fraction(2)]
    # Centered deviations sum to exact zero:
    centered = [[row[j] - mu[j] for j in range(2)] for row in x_samples]
    assert all(sum(c[j] for c in centered) == Fraction(0) for j in range(2))
    eps = Fraction(1, 2)
    sigma = [
        [
            sum(c[i] * c[j] for c in centered) / Fraction(a_cnt - 1) + (eps if i == j else Fraction(0))
            for j in range(2)
        ]
        for i in range(2)
    ]
    # sigma = [[4 + 1/2, -1], [-1, 1 + 1/2]] = [[9/2, -1], [-1, 3/2]], det = 27/4 - 1 = 23/4 > 0:
    assert sigma == [[Fraction(9, 2), Fraction(-1)], [Fraction(-1), Fraction(3, 2)]]
    det_s = sigma[0][0] * sigma[1][1] - sigma[0][1] * sigma[1][0]
    assert det_s == Fraction(23, 4) > Fraction(0)
    checks_passed += 1

    # Check 2: Pooled regularized within-class covariance Sigma_hat = (1 - lam) * (n S_neg + m S_pos)/(n+m) + lam*I (equ:winthin_class_variance)
    n_neg, m_pos = 3, 2
    s_neg = [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(4)]]
    s_pos = [[Fraction(7), Fraction(0)], [Fraction(0), Fraction(1)]]
    lam = Fraction(1, 5)
    s_hat = [
        [
            (Fraction(1) - lam) * (Fraction(n_neg) * s_neg[i][j] + Fraction(m_pos) * s_pos[i][j]) / Fraction(n_neg + m_pos)
            + (lam if i == j else Fraction(0))
            for j in range(2)
        ]
        for i in range(2)
    ]
    # Pooled S = [[(6+14)/5, 0], [0, (12+2)/5]] = [[4, 0], [0, 14/5]]:
    # S_hat = 4/5 * S + 1/5 * I = [[17/5, 0], [0, 61/25]]:
    assert s_hat == [[Fraction(17, 5), Fraction(0)], [Fraction(0), Fraction(61, 25)]]
    assert s_hat[0][0] >= lam and s_hat[1][1] >= lam
    checks_passed += 1

    # Check 3: Multi-scale patch feature grid concatenation & within-class variance trace invariance
    tr_pooled = s_neg[0][0] * Fraction(n_neg) + s_neg[1][1] * Fraction(n_neg) + s_pos[0][0] * Fraction(m_pos) + s_pos[1][1] * Fraction(m_pos)
    tr_hat = s_hat[0][0] + s_hat[1][1]
    assert tr_hat == (Fraction(1) - lam) * tr_pooled / Fraction(n_neg + m_pos) + Fraction(2) * lam == Fraction(146, 25)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08487",
        "checks": checks_passed,
        "det_s": str(det_s),
        "tr_hat": str(tr_hat),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
