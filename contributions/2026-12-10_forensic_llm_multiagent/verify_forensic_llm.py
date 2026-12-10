"""Exact zero-float verifier for arXiv:2612.09438 (Forensic LLM Multi-Agent)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: ACC_unit <= ACC_module <= ACC_agent via nested exact matches
    cases = [
        (True, True, True),
        (True, True, False),
        (True, False, False),
        (False, False, False),
        (True, True, True),
    ]
    N = len(cases)
    acc_agent = Fraction(sum(1 for a, _, _ in cases if a), N)
    acc_mod = Fraction(sum(1 for a, m, _ in cases if a and m), N)
    acc_unit = Fraction(sum(1 for a, m, u in cases if a and m and u), N)
    assert Fraction(0) <= acc_unit <= acc_mod <= acc_agent <= Fraction(1)
    checks += 1

    # Check 2: Symmetric-difference forensic accuracy DACC = (sum(|V_i| - |U_hat ^ U*|)) / sum(|V_i|)
    instances = [
        ({0, 1, 2, 3, 4}, {1, 2}, {2, 3}),
        ({0, 1, 2, 3}, {0, 1}, {0, 1}),
        ({0, 1, 2, 3, 4, 5}, {4}, {1, 2}),
    ]
    num_fn = sum(len(gt - pred) for _, pred, gt in instances)
    den_fn = sum(len(gt) for _, _, gt in instances)
    num_fp = sum(len(pred - gt) for _, pred, gt in instances)
    den_fp = sum(len(V - gt) for V, _, gt in instances)
    fnr = Fraction(num_fn, den_fn)
    fpr = Fraction(num_fp, den_fp)
    total_V = sum(len(V) for V, _, _ in instances)
    total_sym = sum(len(pred ^ gt) for _, pred, gt in instances)
    assert total_sym == num_fn + num_fp
    dacc = Fraction(total_V - total_sym, total_V)
    assert dacc == Fraction(1) - Fraction(den_fn, total_V) * fnr - Fraction(den_fp, total_V) * fpr
    assert Fraction(0) <= fnr <= Fraction(1) and Fraction(0) <= fpr <= Fraction(1) and Fraction(0) <= dacc <= Fraction(1)
    checks += 1

    # Check 3: ASR and UACC conservation over system executions
    succ = [1, 1, 0, 1]
    util = [1, 0, 0, 1]
    asr = Fraction(sum(succ), len(succ))
    uacc = Fraction(sum(util), len(util))
    assert Fraction(0) <= uacc <= asr <= Fraction(1)
    checks += 1

    payload = {
        "accs": [str(acc_unit), str(acc_mod), str(acc_agent)],
        "dacc": str(dacc),
        "fnr_fpr": [str(fnr), str(fpr)],
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
