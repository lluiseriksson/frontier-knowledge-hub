"""Exact zero-float verifier for arXiv:2612.08489 (Robot Data Replay Consistency)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Normalized 8-DOF squared replay discrepancy d_real(p_tilde, p_hat) = (1/8) sum ((p_tilde - p_hat)/sigma)^2 (eq:d_real)
    p_tilde = [Fraction(1), Fraction(1, 2), Fraction(-1, 2), Fraction(2), Fraction(0), Fraction(1, 4), Fraction(-1, 4), Fraction(1)]
    p_hat = [Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(1), Fraction(0), Fraction(1, 4), Fraction(-1, 4), Fraction(1)]
    sigmas = [Fraction(1), Fraction(1), Fraction(1), Fraction(2), Fraction(1), Fraction(1), Fraction(1), Fraction(1)]
    d_real = sum(((a - b) / s) ** 2 for a, b, s in zip(p_tilde, p_hat, sigmas)) / Fraction(8)
    # Differences at idx 0 (diff 1, sig 1 => 1), idx 2 (diff -1, sig 1 => 1), idx 3 (diff 1, sig 2 => 1/4) => sum = 9/4 => /8 = 9/32!
    assert d_real == Fraction(9, 32) >= Fraction(0)
    assert sum(((a - a) / s) ** 2 for a, s in zip(p_hat, sigmas)) == Fraction(0)
    checks_passed += 1

    # Check 2: Horizon replay error e(tau) = (1/H) sum d_t & curated top-M selection threshold (eq:cycle, D_curated)
    step_errs = [Fraction(1, 8), Fraction(1, 4), Fraction(3, 8), Fraction(1, 4)]
    e_tau = sum(step_errs) / Fraction(len(step_errs))
    assert e_tau == Fraction(1, 4)
    assert min(step_errs) <= e_tau <= max(step_errs)
    # Rank filtering top-3 of 5 synthetic rollouts preserves ordering strictness:
    rollout_scores = [Fraction(1, 10), Fraction(1, 4), Fraction(3, 10), Fraction(3, 5), Fraction(4, 5)]
    curated = sorted(rollout_scores)[:3]
    assert max(curated) == Fraction(3, 10) < min(rollout_scores[3:])
    checks_passed += 1

    # Check 3: SO(3) trace chordal cosine clipping (tr(R_tilde^T R_hat) - 1)/2 in [-1, 1] (eq:theta)
    # Orthogonal rotations R1 = I_3, R2 = diag(1, -1, -1) (180-deg flip around x): tr(R1^T R2) = 1 - 1 - 1 = -1 => (tr - 1)/2 = -1!
    r1 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    r2 = [[1, 0, 0], [0, -1, 0], [0, 0, -1]]
    tr_q = sum(r1[i][k] * r2[i][k] for i in range(3) for k in range(3))
    cos_theta = Fraction(tr_q - 1, 2)
    assert cos_theta == Fraction(-1) and Fraction(-1) <= cos_theta <= Fraction(1)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08489",
        "checks": checks_passed,
        "d_real": str(d_real),
        "e_tau": str(e_tau),
        "cos_theta": str(cos_theta),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
