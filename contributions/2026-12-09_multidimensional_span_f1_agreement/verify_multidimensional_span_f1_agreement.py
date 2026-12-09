#!/usr/bin/env python3
"""
Exact zero-float verification harness for arXiv:2612.10210 (Towards
Multidimensional Span-Level Summarization Evaluation).
"""

import hashlib
import json
from fractions import Fraction


def sema_scores(A_lam: Fraction, h_norm: Fraction, g_norm: Fraction, eps: Fraction):
    assert A_lam >= 0 and eps >= 0 and h_norm >= A_lam and g_norm >= A_lam
    assert h_norm + eps > 0 and g_norm + eps > 0
    P = (A_lam + eps) / (h_norm + eps)
    R = (A_lam + eps) / (g_norm + eps)
    sema = (2 * P * R) / (P + R)
    closed = (2 * (A_lam + eps)) / (h_norm + g_norm + 2 * eps)
    assert sema == closed
    return P, R, sema


def main() -> None:
    # 1. Exact eq:agreement soft overlap & boundedness a_lam(p) <= min(w, w') <= ||H||, ||G||
    pairs = [
        (Fraction(4, 5), Fraction(3, 5)),
        (Fraction(1, 2), Fraction(7, 10)),
        (Fraction(9, 10), Fraction(2, 5)),
    ]
    a_terms = [min(w, wp) for w, wp in pairs]
    h_extra = Fraction(3, 4)
    g_extra = Fraction(1, 2)
    h_norm = sum(w for w, _ in pairs) + h_extra
    g_norm = sum(wp for _, wp in pairs) + g_extra
    A_lam = sum(a_terms)
    assert 0 <= A_lam <= min(h_norm, g_norm)

    # 2. Exact Precision, Recall, Harmonic SEMA_lambda closed form:
    #    SEMA_lambda = 2*P*R/(P+R) == 2*(A + eps)/(||H|| + ||G|| + 2*eps) in [0, 1]
    eps = Fraction(1, 10)
    P, R, sema = sema_scores(A_lam, h_norm, g_norm, eps)
    assert 0 < P <= 1 and 0 < R <= 1 and 0 < sema <= 1
    assert min(P, R) <= sema <= max(P, R)
    # Also exact full agreement P = R = SEMA = 1 when ||H|| = ||G|| = A_lam
    P1, R1, sema1 = sema_scores(A_lam, A_lam, A_lam, eps)
    assert P1 == 1 and R1 == 1 and sema1 == 1

    # 3. Exact additive severity decomposition & Minimum Bayes Risk (MBR) convex expectation identity
    #    eq:score_all / eq:score_faith: score(H) <= score_faith(H) <= 0 (nonnegative error weights!)
    errors = [("faith", Fraction(3, 2)), ("omit", Fraction(1, 2)), ("faith", Fraction(1)), ("style", Fraction(1, 4))]
    score_all = -sum(rho for _, rho in errors)
    score_faith = -sum(rho for cat, rho in errors if cat == "faith")
    assert score_all <= score_faith <= 0
    # Uniform discrete MBR expectation over N = 4 candidate references:
    utilities = [Fraction(3, 4), Fraction(4, 5), Fraction(5, 6), Fraction(11, 12)]
    mbr = sum(utilities) / len(utilities)
    assert min(utilities) <= mbr <= max(utilities)

    cert = {
        "arxiv": "2612.10210",
        "A_lam": str(A_lam),
        "P": str(P),
        "R": str(R),
        "sema": str(sema),
        "mbr": str(mbr),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
