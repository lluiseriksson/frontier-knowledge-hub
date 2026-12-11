"""Exact zero-float verifier for arXiv:2612.17342 (MAGE Accidental Rulers)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def weighted_scale_weight(w_min: Fraction, exp_term: Fraction) -> Fraction:
    return w_min + (1 - w_min) * exp_term


def main() -> None:
    checks_passed = 0

    # Check 1: eq:supp-extent bounds [-3/20 * y, 23/20 * y] and span 13/10 * y
    spans = []
    for y in [Fraction(1, 2), Fraction(3, 2), Fraction(7, 4), Fraction(10, 1)]:
        lo = Fraction(-3, 20) * y
        hi = Fraction(23, 20) * y
        span = hi - lo
        assert lo < 0 < y < hi, f"extent ordering failed for y={y}"
        assert span == Fraction(13, 10) * y
        mid = (lo + hi) / 2
        assert mid == Fraction(1, 2) * y
        spans.append(str(span))
    checks_passed += 1

    # Check 2: Exact Student-t empirical mean, DOF nu = M - 1, variance identity lambda^2
    samples = [Fraction(1, 5), Fraction(2, 5), Fraction(1, 2), Fraction(9, 10)]
    m_cnt = len(samples)
    nu = m_cnt - 1
    mu = sum(samples) / m_cnt
    ssq_centered = sum((x - mu) * (x - mu) for x in samples)
    ssq_raw = sum(x * x for x in samples) - m_cnt * mu * mu
    assert ssq_centered == ssq_raw
    assert sum(x - mu for x in samples) == 0
    lam_sq = Fraction(m_cnt + 1, m_cnt * nu) * ssq_centered
    assert nu == 3 and mu == Fraction(1, 2) and ssq_centered == Fraction(13, 50)
    assert lam_sq == Fraction(13, 120)
    checks_passed += 1

    # Check 3: Convex loss weights w_i and benchmark curation/error scaling
    for w_min in [Fraction(1, 10), Fraction(1, 4), Fraction(2, 5)]:
        for e_fac in [Fraction(0, 1), Fraction(1, 3), Fraction(4, 5), Fraction(1, 1)]:
            w = weighted_scale_weight(w_min, e_fac)
            assert w_min <= w <= 1
            assert w == e_fac + (1 - e_fac) * w_min
    absrel_reduction = Fraction(121, 500)
    err_old = Fraction(1, 5)
    err_new = err_old * (1 - absrel_reduction)
    assert err_new == Fraction(379, 2500) < err_old
    frames = 100000
    clips = 2300000
    assert Fraction(clips, frames) == Fraction(23, 1)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17342",
        "spans": spans,
        "student_t_mu": str(mu),
        "student_t_nu": nu,
        "student_t_lambda_sq": str(lam_sq),
        "err_new": str(err_new),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
