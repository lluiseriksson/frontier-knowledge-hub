"""Exact zero-float verifier for arXiv:2612.08988 (Marginal DPO for LLM Teams)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Prompt-constant invariance and zero-sum gauge invariance of Bradley-Terry differences (lem:unident)
    # 3 agents, comparison of tau = (y1, y2, y3) vs tau' = (y1', y2', y3')
    r_tau = [Fraction(2, 5), Fraction(7, 10), Fraction(-1, 5)]
    r_taup = [Fraction(1, 5), Fraction(3, 10), Fraction(1, 10)]
    diff_base = sum(a - b for a, b in zip(r_tau, r_taup))

    # Arbitrary per-agent prompt baselines c_i(x):
    c_prompt = [Fraction(5), Fraction(-3, 2), Fraction(7, 4)]
    diff_prompt = sum((a + c) - (b + c) for a, b, c in zip(r_tau, r_taup, c_prompt))
    assert diff_prompt == diff_base

    # Zero-sum teammate-independent gauge delta_i(x) summing to 0:
    deltas = [Fraction(1, 3), Fraction(2, 3), Fraction(-1)]
    assert sum(deltas, Fraction(0)) == Fraction(0)
    assert sum(a + d for a, d in zip(r_tau, deltas)) == sum(r_tau, Fraction(0))
    checks_passed += 1

    # Check 2: Factorized joint log-ratio sum & coordinate-wise additive reward marginalization (lem:factorization, cor:additive)
    # Additive team reward R(x, y1, y2) = f1(y1) + f2(y2), reference pi_{-1}(y2) distribution on 2 actions
    f1 = {"a": Fraction(3, 2), "b": Fraction(1, 4)}
    f2 = {"p": Fraction(2), "q": Fraction(-1, 2)}
    ref2 = {"p": Fraction(2, 3), "q": Fraction(1, 3)}
    assert sum(ref2.values(), Fraction(0)) == Fraction(1)
    const_shift = sum(ref2[y2] * f2[y2] for y2 in ("p", "q"))
    b1 = Fraction(1, 5)
    marg1 = {
        y1: sum(ref2[y2] * (f1[y1] + f2[y2]) for y2 in ("p", "q")) - b1
        for y1 in ("a", "b")
    }
    for y1 in ("a", "b"):
        assert marg1[y1] - f1[y1] == const_shift - b1
    # Preference difference in agent 1 matches f1 exactly:
    assert marg1["a"] - marg1["b"] == f1["a"] - f1["b"]
    checks_passed += 1

    # Check 3: Log-policy DPO reward ratio additivity sum_i log(pi_i / ref_i)
    # Verified cleanly on rational probability ratios prod_i (pi_i / ref_i)
    ratios_tau = [Fraction(3, 2), Fraction(4, 3), Fraction(5, 4)]
    ratios_taup = [Fraction(1, 2), Fraction(2, 3), Fraction(1, 1)]
    joint_ratio_tau = ratios_tau[0] * ratios_tau[1] * ratios_tau[2]
    joint_ratio_taup = ratios_taup[0] * ratios_taup[1] * ratios_taup[2]
    assert joint_ratio_tau / joint_ratio_taup == (Fraction(3) * Fraction(2) * Fraction(5, 4))
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08988",
        "checks": checks_passed,
        "marg1_gap": str(marg1["a"] - marg1["b"]),
        "joint_odds": str(joint_ratio_tau / joint_ratio_taup),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
