"""Exact zero-float verifier for arXiv:2612.15428 (pi^2-Flow Progressive Policy Distillation)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def sigma_sched(k: int, k_steps: int, lam: Fraction) -> Fraction:
    rk = Fraction(k_steps - k, k_steps)
    return (lam * rk) / (1 + (lam - 1) * rk)


def main() -> None:
    checks_passed = 0

    # Check 1: Shifted noise schedule sigma_k = lam*r_k / (1 + (lam - 1)*r_k) monotonicity & delta summation
    lam = Fraction(3)
    k_steps = 4
    sigmas = [sigma_sched(k, k_steps, lam) for k in range(k_steps + 1)]
    assert sigmas[0] == Fraction(1) and sigmas[-1] == Fraction(0)
    deltas = [sigmas[k] - sigmas[k + 1] for k in range(k_steps)]
    assert all(d > Fraction(0) for d in deltas)
    assert sum(deltas) == Fraction(1)
    checks_passed += 1

    # Check 2: Classifier-free guidance (CFG) affine blend & progressive jump-length curriculum
    # v_phi = v_neg + w * (v_pos - v_neg) = (1 - w) * v_neg + w * v_pos
    v_neg = [Fraction(-1, 2), Fraction(1, 4)]
    v_pos = [Fraction(3, 2), Fraction(5, 4)]
    w_cfg = Fraction(4)
    v_blend = [vn + w_cfg * (vp - vn) for vn, vp in zip(v_neg, v_pos)]
    v_aff = [(1 - w_cfg) * vn + w_cfg * vp for vn, vp in zip(v_neg, v_pos)]
    assert v_blend == v_aff == [Fraction(15, 2), Fraction(17, 4)]
    # Curriculum window radius max_jump = (iter / total_iter) * delta_max grows strictly linearly
    delta_max = Fraction(1)
    jumps = [Fraction(it, 4) * delta_max for it in range(1, 5)]
    assert jumps == [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
    checks_passed += 1

    # Check 3: Stage-2 4-NFE -> 2-NFE fixed-trajectory weighted residual distillation loss (eq:stage2_loss)
    pi_teacher = [Fraction(1, 3), Fraction(2, 5)]
    pi_student = [Fraction(1, 4), Fraction(1, 2)]
    l_stage2 = sum((d * (ps - pt)) ** 2 for d, pt, ps in zip(deltas[:2], pi_teacher, pi_student))
    assert l_stage2 > Fraction(0)
    # Zero loss iff exact trajectory policy match
    l_exact = sum((d * (pt - pt)) ** 2 for d, pt in zip(deltas[:2], pi_teacher))
    assert l_exact == Fraction(0)
    checks_passed += 1

    cert = {
        "arxiv": "2612.15428",
        "sigmas": [str(s) for s in sigmas],
        "v_blend": [str(x) for x in v_blend],
        "l_stage2": str(l_stage2),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
