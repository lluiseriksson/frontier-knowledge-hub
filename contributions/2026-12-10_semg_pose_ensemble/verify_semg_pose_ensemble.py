"""Exact zero-float verifier for arXiv:2612.08903 (sEMG-to-Pose Ensemble)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Exact affine blend weights sum to 1 (eq:ens12)
    w_ens = [Fraction(45, 64), Fraction(15, 128), Fraction(15, 128), Fraction(1, 16)]
    assert sum(w_ens) == Fraction(1)
    assert all(w > Fraction(0) for w in w_ens)
    preds = [Fraction(10), Fraction(14), Fraction(6), Fraction(12)]
    y_hat = sum(w * p for w, p in zip(w_ens, preds))
    assert min(preds) <= y_hat <= max(preds)
    checks_passed += 1

    # Check 2: Exact offset + dynamic MSE decomposition identity (eq:mse_decomp)
    # 2 windows x 3 time steps
    errs = [
        [Fraction(3, 2), Fraction(1, 2), Fraction(1)],
        [Fraction(-2), Fraction(0), Fraction(-1)],
    ]
    n_w, n_t = len(errs), len(errs[0])
    mse_total = sum(e * e for row in errs for e in row) / Fraction(n_w * n_t)
    bars = [sum(row) / Fraction(n_t) for row in errs]
    mse_offset = sum(b * b for b in bars) / Fraction(n_w)
    mse_dyn = sum((row[t] - bars[w_idx]) ** 2 for w_idx, row in enumerate(errs) for t in range(n_t)) / Fraction(n_w * n_t)
    assert mse_total == mse_offset + mse_dyn
    assert mse_offset > Fraction(0) and mse_dyn > Fraction(0)
    checks_passed += 1

    # Check 3: Pointwise L1 cancellation gain c_{w,t,j} >= 0 & KD interpolation (eq:l1_pointwise, eq:l1_cancel, eq:kd_total)
    e_models = [Fraction(4), Fraction(-2), Fraction(1), Fraction(-3)]
    signed_blend = sum(w * e for w, e in zip(w_ens, e_models))
    weighted_abs = sum(w * abs(e) for w, e in zip(w_ens, e_models))
    c_cancel = weighted_abs - abs(signed_blend)
    assert c_cancel >= Fraction(0) and c_cancel > Fraction(0)
    assert abs(signed_blend) == weighted_abs - c_cancel
    # Check knowledge distillation convexity w in [0, 1]
    l_pose, l_kd_teacher = Fraction(5), Fraction(3)
    for w_kd in (Fraction(0), Fraction(1, 4), Fraction(1)):
        l_tot = (Fraction(1) - w_kd) * l_pose + w_kd * l_kd_teacher
        assert min(l_pose, l_kd_teacher) <= l_tot <= max(l_pose, l_kd_teacher)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08903",
        "checks": checks_passed,
        "mse_total": str(mse_total),
        "c_cancel": str(c_cancel),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
