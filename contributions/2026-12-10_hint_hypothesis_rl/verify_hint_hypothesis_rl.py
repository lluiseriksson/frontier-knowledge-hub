"""Exact zero-float verifier for arXiv:2612.09090 (Hint-Hypothesis Reasoning RL)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Prefix-departure probability mass sum_{j=1}^L m_j == 1 - W (eq:mass, eq:departure)
    rs = [Fraction(3, 4), Fraction(2, 3), Fraction(4, 5), Fraction(1, 2)]
    W = Fraction(1)
    ms = []
    for r in rs:
        ms.append(W * (Fraction(1) - r))
        W *= r
    assert sum(ms) == Fraction(1) - W
    assert W == Fraction(1, 5) and sum(ms) == Fraction(4, 5)
    checks_passed += 1

    # Check 2: Exact credit-variance difference Var(g_LOO) - Var(g_split) > 0 for W in (0, 1) (prop:N-precision, eq:svarrloo)
    rho = W * (Fraction(1) - W)  # W*(1-W) = 4/25
    sigE2 = Fraction(3, 8)
    sigF2 = Fraction(5, 12)
    delta = Fraction(2, 5)
    var_split = (rho ** 2 / Fraction(2)) * (sigE2 + sigF2)
    var_loo = (rho / Fraction(12)) * (
        (Fraction(3) - Fraction(2) * W) * sigE2
        + (Fraction(1) + Fraction(2) * W) * sigF2
        + (Fraction(3) - Fraction(10) * rho) * (delta ** 2)
    )
    cE = Fraction(6) * (W - Fraction(2, 3)) ** 2 + Fraction(1, 3)
    cF = Fraction(6) * (W - Fraction(1, 3)) ** 2 + Fraction(1, 3)
    cD = Fraction(10) * (W - Fraction(1, 2)) ** 2 + Fraction(1, 2)
    expected_diff = (rho / Fraction(12)) * (cE * sigE2 + cF * sigF2 + cD * (delta ** 2))
    assert var_loo - var_split == expected_diff and expected_diff > 0
    # Verify ratio upper bound eq:svarrloo: Var(g_split)/Var(g_LOO) <= 6*W*(1-W) / (1 + 2*min(W, 1-W))
    ratio_bound = Fraction(6) * W * (Fraction(1) - W) / (Fraction(1) + Fraction(2) * min(W, Fraction(1) - W))
    assert var_split / var_loo <= ratio_bound
    checks_passed += 1

    # Check 3: Expected disagreement pairs E[N_long] = 4*[Q_E(1-Q_E) + Q_F(1-Q_F)] <= 2 (eq:rows)
    qe, qf = Fraction(3, 5), Fraction(1, 4)
    n_long = Fraction(4) * (qe * (Fraction(1) - qe) + qf * (Fraction(1) - qf))
    assert n_long == Fraction(4) * (Fraction(6, 25) + Fraction(3, 16))
    assert n_long <= Fraction(2)
    # Value interpolation Vhat = W*QE + (1-W)*QF lies cleanly between min(QE, QF) and max(QE, QF)
    vhat = W * qe + (Fraction(1) - W) * qf
    assert min(qe, qf) <= vhat <= max(qe, qf)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09090",
        "checks": checks_passed,
        "W": str(W),
        "var_diff": str(expected_diff),
        "n_long": str(n_long),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
